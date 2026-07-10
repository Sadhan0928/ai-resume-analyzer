import re

# =====================================================
# Technical Skills Database
# =====================================================

TECHNICAL_SKILLS = [

    # Programming Languages
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",
    "TypeScript",
    "SQL",

    # Web Development
    "HTML",
    "CSS",
    "Bootstrap",
    "React",
    "Angular",
    "Vue",
    "Node.js",
    "Express.js",
    "Flask",
    "Django",

    # Databases
    "MySQL",
    "PostgreSQL",
    "MongoDB",
    "SQLite",

    # Cloud
    "AWS",
    "Azure",
    "Google Cloud",

    # Data Science
    "Pandas",
    "NumPy",
    "Matplotlib",
    "TensorFlow",
    "Scikit-learn",

    # Tools
    "Git",
    "GitHub",
    "Docker",
    "Linux",
    "VS Code",

    # Others
    "REST API",
    "Machine Learning",
    "Artificial Intelligence",
    "Data Analysis",
    "Power BI",
    "Excel"
]

# =====================================================
# Extract Skills
# =====================================================

def extract_skills(text):

    detected_skills = []

    resume_text = text.lower()

    for skill in TECHNICAL_SKILLS:

        pattern = r"\b" + re.escape(skill.lower()) + r"\b"

        if re.search(pattern, resume_text):

            detected_skills.append(skill)

    detected_skills = sorted(list(set(detected_skills)))

    return detected_skills