from django.shortcuts import render, redirect
from .models import Resume

import pdfplumber

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .skill_extractor import extract_skills

from .error_checker import check_resume_errors


def home(request):

    # =========================
    # DEFAULT VALUES
    # =========================

    ats_score = None

    resume_skills = []

    missing_skills = []

    errors = []

    suggestions = []

    # =========================
    # FORM SUBMIT
    # =========================

    if request.method == "POST":

        # Get uploaded resume
        resume_file = request.FILES.get('resume')

        # Get job description
        job_description = request.POST.get(
            'job_description'
        )

        # Save resume temporarily
        resume = Resume.objects.create(
            resume=resume_file,
            job_description=job_description
        )

        # =========================
        # EXTRACT TEXT FROM PDF
        # =========================

        extracted_text = ""

        with pdfplumber.open(
            resume.resume.path
        ) as pdf:

            for page in pdf.pages:

                text = page.extract_text()

                if text:

                    extracted_text += text

        # =========================
        # ATS SCORE CALCULATION
        # =========================

        documents = [
            extracted_text,
            job_description
        ]

        tfidf = TfidfVectorizer()

        matrix = tfidf.fit_transform(
            documents
        )

        similarity = cosine_similarity(
            matrix[0:1],
            matrix[1:2]
        )

        ats_score = round(
            similarity[0][0] * 100,
            2
        )

        # =========================
        # NLP SKILL EXTRACTION
        # =========================

        resume_skills = extract_skills(
            extracted_text
        )

        jd_skills = extract_skills(
            job_description
        )

        # =========================
        # MISSING SKILLS
        # =========================

        missing_skills = []

        for skill in jd_skills:

            if skill not in resume_skills:

                missing_skills.append(skill)

        # Remove duplicates
        missing_skills = list(
            set(missing_skills)
        )

        # =========================
        # RESUME ERROR CHECKING
        # =========================

        errors, suggestions = check_resume_errors(
            extracted_text,
            ats_score
        )

        # =========================
        # DELETE FILE AFTER ANALYSIS
        # =========================

        # Delete uploaded PDF
        resume.resume.delete(save=False)

        # Delete database object
        resume.delete()

        # =========================
        # STORE RESULTS IN SESSION
        # =========================

        request.session[
            'ats_score'
        ] = ats_score

        request.session[
            'resume_skills'
        ] = resume_skills

        request.session[
            'missing_skills'
        ] = missing_skills

        request.session[
            'errors'
        ] = errors

        request.session[
            'suggestions'
        ] = suggestions

        # Redirect to clear form
        return redirect('home')

    # =========================
    # GET REQUEST
    # =========================

    ats_score = request.session.pop(
        'ats_score',
        None
    )

    resume_skills = request.session.pop(
        'resume_skills',
        []
    )

    missing_skills = request.session.pop(
        'missing_skills',
        []
    )

    errors = request.session.pop(
        'errors',
        []
    )

    suggestions = request.session.pop(
        'suggestions',
        []
    )

    # =========================
    # RENDER TEMPLATE
    # =========================

    return render(request, 'home.html', {

        'ats_score': ats_score,

        'resume_skills': resume_skills,

        'missing_skills': missing_skills,

        'errors': errors,

        'suggestions': suggestions,

    })