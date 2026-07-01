skills_database = [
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
    "Power BI",
    "Excel",
    "Tableau",
    "C++"
]


def extract_skills(text):

    found_skills = []

    text_lower = text.lower()

    for skill in skills_database:

        if skill.lower() in text_lower:
            found_skills.append(skill)

    return sorted(list(set(found_skills)))