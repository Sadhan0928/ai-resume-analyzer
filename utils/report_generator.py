from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet


# =====================================================
# Generate Resume Analysis Report
# =====================================================

def generate_report(
    filename,
    ats_score,
    match_score,
    skills,
    matched_skills,
    missing_skills,
    suggestions,
    interview_questions,
    cover_letter
):

    # ---------------------------------------------
    # Create PDF
    # ---------------------------------------------

    document = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []

    # ---------------------------------------------
    # Title
    # ---------------------------------------------

    content.append(
        Paragraph(
            "<b>AI Resume Analyzer Report</b>",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 20))

    # ---------------------------------------------
    # Score Table
    # ---------------------------------------------

    score_table = Table([

        ["ATS Score", f"{ats_score}%"],

        ["Job Match Score", f"{match_score}%"]

    ])

    score_table.setStyle(TableStyle([

        ("BACKGROUND", (0,0), (-1,0), colors.lightblue),

        ("GRID", (0,0), (-1,-1), 1, colors.grey),

        ("FONTNAME", (0,0), (-1,-1), "Helvetica-Bold"),

        ("BOTTOMPADDING", (0,0), (-1,-1), 10)

    ]))

    content.append(score_table)

    content.append(Spacer(1,20))

    # ---------------------------------------------
    # Skills
    # ---------------------------------------------

    content.append(
        Paragraph(
            "<b>Detected Skills</b>",
            styles["Heading2"]
        )
    )

    for skill in skills:

        content.append(
            Paragraph(
                f"• {skill}",
                styles["Normal"]
            )
        )

    content.append(Spacer(1,15))

    # ---------------------------------------------
    # Matched Skills
    # ---------------------------------------------

    content.append(
        Paragraph(
            "<b>Matched Skills</b>",
            styles["Heading2"]
        )
    )

    for skill in matched_skills:

        content.append(
            Paragraph(
                f"• {skill}",
                styles["Normal"]
            )
        )

    content.append(Spacer(1,15))

    # ---------------------------------------------
    # Missing Skills
    # ---------------------------------------------

    content.append(
        Paragraph(
            "<b>Missing Skills</b>",
            styles["Heading2"]
        )
    )

    if len(missing_skills) == 0:

        content.append(
            Paragraph(
                "No missing skills found.",
                styles["Normal"]
            )
        )

    else:

        for skill in missing_skills:

            content.append(
                Paragraph(
                    f"• {skill}",
                    styles["Normal"]
                )
            )

    content.append(Spacer(1,15))

    # ---------------------------------------------
    # AI Suggestions
    # ---------------------------------------------

    content.append(
        Paragraph(
            "<b>AI Suggestions</b>",
            styles["Heading2"]
        )
    )

    if len(suggestions) == 0:

        content.append(
            Paragraph(
                "Your resume already looks strong.",
                styles["Normal"]
            )
        )

    else:

        for suggestion in suggestions:

            content.append(
                Paragraph(
                    f"• {suggestion}",
                    styles["Normal"]
                )
            )

    content.append(Spacer(1,15))

    # ---------------------------------------------
    # Interview Questions
    # ---------------------------------------------

    content.append(
        Paragraph(
            "<b>Interview Questions</b>",
            styles["Heading2"]
        )
    )

    if len(interview_questions) == 0:

        content.append(
            Paragraph(
                "No interview questions generated.",
                styles["Normal"]
            )
        )

    else:

        for skill in interview_questions:

            content.append(
                Paragraph(
                    f"<b>{skill}</b>",
                    styles["Heading3"]
                )
            )

            for question in interview_questions[skill]:

                content.append(
                    Paragraph(
                        f"• {question}",
                        styles["Normal"]
                    )
                )

    content.append(Spacer(1,20))

    # ---------------------------------------------
    # Cover Letter
    # ---------------------------------------------

    content.append(
        Paragraph(
            "<b>Generated Cover Letter</b>",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph(
            cover_letter.replace("\n","<br/>"),
            styles["Normal"]
        )
    )

    content.append(Spacer(1,20))

    # ---------------------------------------------
    # Footer
    # ---------------------------------------------

    content.append(
        Paragraph(
            "<b>Generated by AI Resume Analyzer</b>",
            styles["Heading3"]
        )
    )

    # ---------------------------------------------
    # Build PDF
    # ---------------------------------------------

    document.build(content)