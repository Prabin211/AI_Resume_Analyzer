import re


def check_resume_errors(text, ats_score):

    errors = []

    suggestions = []

    text_lower = text.lower()

    # =========================
    # EMAIL CHECK
    # =========================

    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    if not re.search(email_pattern, text):

        errors.append("Email address not found")

    # =========================
    # PHONE NUMBER CHECK
    # =========================

    phone_pattern = r"\d{10}"

    if not re.search(phone_pattern, text):

        errors.append("Phone number not found")

    # =========================
    # SECTION CHECKS
    # =========================

    important_sections = [
        "skills",
        "projects",
        "education",
    ]

    for section in important_sections:

        if section not in text_lower:

            errors.append(
                f"{section.title()} section missing"
            )

    # =========================
    # RESUME LENGTH CHECK
    # =========================

    words = text.split()

    if len(words) < 150:

        errors.append(
            "Resume content is too short"
        )

    # =========================
    # ATS SCORE CHECK
    # =========================

    if ats_score < 60:

        suggestions.append(
            "Add more job-related keywords"
        )

    if ats_score < 75:

        suggestions.append(
            "Improve skill matching with the job description"
        )

    # =========================
    # GENERAL SUGGESTIONS
    # =========================

    suggestions.append(
        "Use more quantified achievements"
    )

    suggestions.append(
        "Add certifications to strengthen your resume"
    )

    suggestions.append(
        "Use strong action verbs in project descriptions"
    )

    return errors, suggestions