def generate_interview_questions(skills):

    questions_database = {

        "Python": [
            "Explain list vs tuple.",
            "What are decorators in Python?",
            "Explain multithreading and multiprocessing."
        ],

        "Flask": [
            "What is Flask Blueprint?",
            "Explain Flask request lifecycle.",
            "What is Jinja2 template engine?"
        ],

        "SQL": [
            "Difference between INNER JOIN and LEFT JOIN.",
            "What is indexing in SQL?",
            "Explain normalization."
        ],

        "Java": [
            "Explain OOP principles.",
            "Difference between interface and abstract class.",
            "Explain JVM architecture."
        ],

        "JavaScript": [
            "Difference between var, let and const.",
            "Explain closures.",
            "Explain event bubbling."
        ],

        "React": [
            "What are hooks?",
            "Explain useEffect.",
            "Difference between state and props."
        ],

        "Docker": [
            "What is containerization?",
            "Difference between Docker image and container.",
            "Explain Docker Compose."
        ],

        "AWS": [
            "What is EC2?",
            "Difference between S3 and EBS.",
            "Explain IAM roles."
        ]
    }

    generated_questions = {}

    for skill in skills:

        if skill in questions_database:
            generated_questions[skill] = questions_database[skill]

    return generated_questions