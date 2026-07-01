import re


def generate_suggestions(text):

    suggestions = []

    text_lower = text.lower()

    weak_phrases = {
        "worked on": "Developed and implemented",
        "responsible for": "Led and managed",
        "helped with": "Collaborated on",
        "made": "Designed and developed",
        "did": "Executed and delivered",
        "created": "Engineered and implemented"
    }

    rewritten_sentences = []

    sentences = re.split(r'[.!?]', text)

    for sentence in sentences:

        improved = sentence

        for weak, strong in weak_phrases.items():

            if weak in sentence.lower():

                improved = re.sub(
                    weak,
                    strong,
                    sentence,
                    flags=re.IGNORECASE
                )

        if improved != sentence:

            rewritten_sentences.append({
                "original": sentence.strip(),
                "improved": improved.strip()
            })

    # ---------- AI Suggestions ----------

    if "github" not in text_lower:
        suggestions.append(
            "Add your GitHub profile to improve technical credibility."
        )

    if "linkedin" not in text_lower:
        suggestions.append(
            "Add your LinkedIn profile to improve recruiter visibility."
        )

    if "%" not in text:
        suggestions.append(
            "Add measurable achievements using numbers or percentages."
        )

    if "aws" not in text_lower:
        suggestions.append(
            "Consider adding cloud technologies such as AWS or Azure."
        )

    if "docker" not in text_lower:
        suggestions.append(
            "Adding Docker or containerization experience can strengthen your profile."
        )

    if "deployment" not in text_lower:
        suggestions.append(
            "Mention deployment experience such as Render, Railway, or AWS."
        )

    if "api" not in text_lower:
        suggestions.append(
            "Include REST API development experience if applicable."
        )

    if len(rewritten_sentences) == 0:
        suggestions.append(
            "Your resume uses strong action verbs. Great job maintaining professional language."
        )

    return suggestions, rewritten_sentences