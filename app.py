from flask import (
    Flask,
    render_template,
    request,
    send_file,
    redirect,
    session
)

import os

from utils.parser import (
    extract_text_from_pdf,
    extract_text_from_docx
)

from utils.skill_extractor import extract_skills

from utils.ats_score import (
    calculate_ats_score,
    get_missing_skills,
    calculate_job_match
)

from utils.suggestions import generate_suggestions

from utils.report_generator import generate_report

from utils.database import (
    initialize_database,
    save_analysis,
    get_analysis_history
)

from utils.auth import (
    initialize_users_table,
    register_user,
    login_user
)

from utils.interview_questions import (
    generate_interview_questions
)

from utils.cover_letter import (
    generate_cover_letter
)

# =====================================================
# Flask Application
# =====================================================

app = Flask(__name__)

app.secret_key = "resume_analyzer_secret_key"

# =====================================================
# Upload Folder Configuration
# =====================================================

UPLOAD_FOLDER = "static/uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# =====================================================
# Initialize Database
# =====================================================

initialize_database()
initialize_users_table()

# =====================================================
# Home Page
# =====================================================

@app.route("/")
def home():

    if "user_id" not in session:
        return redirect("/login")

    return render_template(
        "index.html",
        user_name=session["user_name"]
    )

# =====================================================
# Upload Resume
# =====================================================

@app.route("/upload", methods=["POST"])
def upload():

    if "user_id" not in session:
        return redirect("/login")

    uploaded_file = request.files.get("resume")

    if uploaded_file is None:
        return "Please upload a resume."

    if uploaded_file.filename == "":
        return "Please select a resume."

    job_description = request.form.get(
        "job_description",
        ""
    )

    filename = uploaded_file.filename

    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )

    uploaded_file.save(file_path)

    extracted_text = ""

    if filename.lower().endswith(".pdf"):

        extracted_text = extract_text_from_pdf(
            file_path
        )

    elif filename.lower().endswith(".docx"):

        extracted_text = extract_text_from_docx(
            file_path
        )

    else:

        return "Only PDF and DOCX files are supported."

    skills = extract_skills(
        extracted_text
    )

    ats_score = calculate_ats_score(
        skills
    )

    missing_skills = get_missing_skills(
        skills
    )

    (
        match_score,
        matched_skills,
        jd_missing_skills
    ) = calculate_job_match(
        skills,
        job_description
    )

    suggestions, rewritten_sentences = generate_suggestions(
        extracted_text
    )

    interview_questions = generate_interview_questions(
        skills
    )

    cover_letter = generate_cover_letter(
        skills,
        job_description,
        session.get(
            "user_name",
            "Candidate"
        )
    )

    report_path = (
        f"report_{session['user_id']}.pdf"
    )

    generate_report(
        report_path,
        ats_score,
        match_score,
        skills,
        matched_skills,
        jd_missing_skills,
        suggestions,
        interview_questions,
        cover_letter
    )

    save_analysis(
        session["user_id"],
        filename,
        ats_score,
        match_score
    )

    return render_template(
        "results.html",
        ats_score=ats_score,
        match_score=match_score,
        skills=skills,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        jd_missing_skills=jd_missing_skills,
        extracted_text=extracted_text,
        suggestions=suggestions,
        rewritten_sentences=rewritten_sentences,
        interview_questions=interview_questions,
        cover_letter=cover_letter,
        report_ready=True
    )

# =====================================================
# Download Report
# =====================================================

@app.route("/download-report")
def download_report():

    if "user_id" not in session:
        return redirect("/login")

    report_path = (
        f"report_{session['user_id']}.pdf"
    )

    if not os.path.exists(report_path):
        return "Report not found."

    return send_file(
        report_path,
        as_attachment=True
    )

# =====================================================
# Analysis History
# =====================================================

@app.route("/history")
def history():

    if "user_id" not in session:
        return redirect("/login")

    history_data = get_analysis_history(
        session["user_id"]
    )

    return render_template(
        "history.html",
        history=history_data
    )

# =====================================================
# Register
# =====================================================

@app.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        success = register_user(
            request.form["name"],
            request.form["email"],
            request.form["password"]
        )

        if success:
            return redirect("/login")

    return render_template(
        "register.html"
    )

# =====================================================
# Login
# =====================================================

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        user = login_user(
            request.form["email"],
            request.form["password"]
        )

        if user:

            session["user_id"] = user[0]
            session["user_name"] = user[1]

            return redirect("/")

        return render_template(
            "login.html",
            error="Invalid email or password."
        )

    return render_template(
        "login.html"
    )

# =====================================================
# Logout
# =====================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")

# =====================================================
# Run Application
# =====================================================

if __name__ == "__main__":
    app.run(debug=True)