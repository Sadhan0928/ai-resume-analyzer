import re

# =====================================================
# Generate AI Suggestions
# =====================================================

def generate_suggestions(text):

    suggestions = []

    rewritten_sentences = []

    # -------------------------------------------------
    # Weak Action Verbs
    # -------------------------------------------------

    weak_phrases = {

        "worked on": "Developed and implemented",
        "responsible for": "Led and managed",
        "helped with": "Collaborated on",
        "made": "Designed and developed",
        "did": "Executed successfully",
        "created": "Engineered and implemented"

    }

    # -------------------------------------------------
    # Resume Improvement Suggestions
    # -------------------------------------------------

    if "github" not in text.lower():

        suggestions.append(
            "Add your GitHub profile to showcase your technical projects."
        )

    if "linkedin" not in text.lower():

        suggestions.append(
            "Add your LinkedIn profile to improve recruiter visibility."
        )

    if "project" not in text.lower():

        suggestions.append(
            "Include academic or personal projects to strengthen your resume."
        )

    if len(text.split()) < 250:

        suggestions.append(
            "Your resume appears short. Consider adding more project details and measurable achievements."
        )

    # -------------------------------------------------
    # Resume Rewriter
    # -------------------------------------------------

    sentences = re.split(r"[.!?]", text)

    for sentence in sentences:

        original_sentence = sentence.strip()

        if original_sentence == "":
            continue

        improved_sentence = original_sentence

        for weak, strong in weak_phrases.items():

            if weak.lower() in improved_sentence.lower():

                improved_sentence = re.sub(
                    weak,
                    strong,
                    improved_sentence,
                    flags=re.IGNORECASE
                )

        if improved_sentence != original_sentence:

            rewritten_sentences.append({

                "original": original_sentence,

                "improved": improved_sentence

            })

    return suggestions, rewritten_sentences