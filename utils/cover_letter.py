def generate_cover_letter(
    skills,
    job_description,
    user_name="Candidate"
):

    top_skills = ", ".join(skills[:5])

    cover_letter = f"""
Dear Hiring Manager,

I am excited to apply for the position advertised in your job posting.

My experience with {top_skills} aligns closely with the technical requirements of this role.

Through academic projects and practical development experience, I have developed strong problem-solving abilities and hands-on technical expertise.

I am particularly excited about the opportunity to contribute to innovative projects while continuing to grow professionally within your organization.

Thank you for considering my application. I look forward to discussing how my background and skills can contribute to your team.

Sincerely,

{user_name}
"""

    return cover_letter