# =====================================================
# AI Cover Letter Generator
# =====================================================

def generate_cover_letter(

    skills,
    job_description,
    candidate_name="Candidate"

):

    # -------------------------------------------------
    # Convert Skills to Text
    # -------------------------------------------------

    if len(skills) > 0:

        skill_text = ", ".join(skills)

    else:

        skill_text = "technical skills"

    # -------------------------------------------------
    # Company Name (Optional)
    # -------------------------------------------------

    company_name = "your company"

    # Very basic company extraction

    words = job_description.split()

    if len(words) >= 3:

        company_name = words[0]

    # -------------------------------------------------
    # Generate Cover Letter
    # -------------------------------------------------

    cover_letter = f"""
Dear Hiring Manager,

I am excited to apply for the opportunity at {company_name}.

My background includes experience in {skill_text}. I enjoy solving real-world problems by developing reliable and user-friendly software solutions.

Recently, I developed an AI Resume Analyzer using Python, Flask, HTML, CSS, JavaScript, SQLite, and NLP techniques. This project strengthened my understanding of backend development, frontend design, database management, and application deployment.

Based on the job description, I believe my technical background and enthusiasm for continuous learning make me a strong candidate for this position.

I would appreciate the opportunity to discuss how my skills can contribute to your organization.

Thank you for your time and consideration.

Sincerely,

{candidate_name}
"""

    return cover_letter.strip()