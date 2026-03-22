from django.shortcuts import render, redirect
from .models import *
from .forms import *
from .resume_parser import *
import os
from .skill_extractor import extract_skills
from .ats_score import calculate_job_match
from .score_breakdown import *

def upload_resume(request):

    extracted_text = None
    detected_skills = None
    job_results = None
    ats_score = None
    word_count = None
    suggestions = None
    score_breakdown = None

    if request.method == 'POST':

        form = ResumeForm(request.POST, request.FILES)

        if form.is_valid():

            resume = form.save()

            file_path = resume.resume_file.path

            extracted_text = extracted_resume_text(file_path)

            detected_skills = extract_skills(extracted_text)

            job_results = calculate_job_match(detected_skills)

            word_count = count_resume_words(extracted_text)
            
            if job_results:
                best_job = job_results[0]
                suggestions = best_job.get("missing_skills", [])[:5]

            score_breakdown = calculate_score_breakdown(extracted_text, detected_skills, job_results)

            if score_breakdown:
                ats_score = score_breakdown['total']


    else:
        form = ResumeForm()

    

    

    context = {
        'form': form,
        'text': extracted_text,
        'skills':detected_skills,
        'jobs': job_results,
        'ats': ats_score,
        'word_count': word_count,
        'skills_count': len(detected_skills) if detected_skills else 0,
        'suggestions': suggestions,
        'breakdown': score_breakdown,
    }

    return render(request, 'upload.html', context)