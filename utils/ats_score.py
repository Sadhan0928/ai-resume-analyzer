required_skills = [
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
    "MongoDB",
    "MySQL",
    "AWS",
    "Docker",
    "Git",
    "GitHub",
    "Machine Learning",
    "Data Analysis",
    "Pandas",
    "NumPy",
    "TensorFlow",
    "Scikit-learn",
    "REST API",
    "Bootstrap",
    "Power BI"
]


def calculate_ats_score(skills):

    score = int(
        (len(skills) / len(required_skills)) * 100
    )

    if score > 100:
        score = 100

    return score


def get_missing_skills(skills):

    missing_skills = []

    for skill in required_skills:

        if skill not in skills:
            missing_skills.append(skill)

    return missing_skills
def calculate_job_match(resume_skills, job_description):

    matched_skills = []

    missing_skills = []

    job_description = job_description.lower()

    for skill in required_skills:

        if skill.lower() in job_description:

            if skill in resume_skills:
                matched_skills.append(skill)

            else:
                missing_skills.append(skill)

    total_required = len(matched_skills) + len(missing_skills)

    if total_required == 0:
        score = 0
    else:
        score = int(
            (len(matched_skills) / total_required) * 100
        )

    return score, matched_skills, missing_skills