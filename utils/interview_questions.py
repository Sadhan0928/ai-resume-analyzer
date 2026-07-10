# =====================================================
# AI Interview Question Generator
# =====================================================

INTERVIEW_DATABASE = {

    "Python": [

        "Explain the difference between List and Tuple.",
        "What are Python decorators?",
        "What is the difference between *args and **kwargs?"

    ],

    "Java": [

        "Explain JVM, JRE and JDK.",
        "What is method overloading?",
        "Explain OOP concepts in Java."

    ],

    "SQL": [

        "Difference between WHERE and HAVING?",
        "What are Joins?",
        "Explain Primary Key and Foreign Key."

    ],

    "HTML": [

        "What are semantic HTML tags?",
        "Difference between div and span?"

    ],

    "CSS": [

        "Explain Flexbox.",
        "Difference between Grid and Flexbox."

    ],

    "JavaScript": [

        "Difference between var, let and const?",
        "Explain closures in JavaScript."

    ],

    "React": [

        "What are React Hooks?",
        "Difference between Props and State?"

    ],

    "Flask": [

        "Why is Flask called a micro framework?",
        "Explain routing in Flask."

    ],

    "Git": [

        "Difference between Git Fetch and Git Pull?",
        "Explain Git Merge."

    ]

}


# =====================================================
# Generate Interview Questions
# =====================================================

def generate_interview_questions(skills):

    questions = {}

    for skill in skills:

        if skill in INTERVIEW_DATABASE:

            questions[skill] = INTERVIEW_DATABASE[skill]

    return questions