import re

# =====================================================
# Default Skills Used for ATS Evaluation
# =====================================================

DEFAULT_SKILLS = [

    "Python",
    "Java",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "Node.js",
    "Flask",
    "Django",
    "Git",
    "GitHub",
    "MySQL",
    "MongoDB",
    "REST API",
    "AWS",
    "Docker",
    "Linux"

]


# =====================================================
# Calculate ATS Score
# =====================================================

def calculate_ats_score(skills):

    if len(DEFAULT_SKILLS) == 0:
        return 0

    matched = 0

    for skill in skills:

        if skill in DEFAULT_SKILLS:
            matched += 1

    score = int(
        (matched / len(DEFAULT_SKILLS)) * 100
    )

    return min(score, 100)


# =====================================================
# Find Missing Skills
# =====================================================

def get_missing_skills(skills):

    missing = []

    for skill in DEFAULT_SKILLS:

        if skill not in skills:

            missing.append(skill)

    return missing


# =====================================================
# Calculate Job Match Score
# =====================================================

def calculate_job_match(
    resume_skills,
    job_description
):

    job_skills = []

    job_text = job_description.lower()

    for skill in DEFAULT_SKILLS:

        pattern = r"\b" + re.escape(skill.lower()) + r"\b"

        if re.search(pattern, job_text):

            job_skills.append(skill)

    matched_skills = []

    for skill in resume_skills:

        if skill in job_skills:

            matched_skills.append(skill)

    missing_skills = []

    for skill in job_skills:

        if skill not in resume_skills:

            missing_skills.append(skill)

    if len(job_skills) == 0:

        match_score = 0

    else:

        match_score = int(
            (len(matched_skills) / len(job_skills)) * 100
        )

    return (
        match_score,
        matched_skills,
        missing_skills
    )