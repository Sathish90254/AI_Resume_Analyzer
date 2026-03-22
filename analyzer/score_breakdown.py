def calculate_score_breakdown(extracted_text, user_slills, job_results):

    # This is for final results 
    breakdown = {}

    # -------------------------
    # 1. Skills Match (50)
    # -------------------------
    if job_results:
        best_job = max(job_results, key=lambda x:x['score'])
        skills_score = (best_job['score'] / 100) * 50
    else:
        skills_score = 0
    
    breakdown['skills'] = round(skills_score, 2)
    
    # -------------------------
    # 2. Keyword Density (25)
    # -------------------------
    total_words = len(extracted_text.split())

    if total_words == 0:
        keyword_score = 0
    else:
        keyword_count = len(user_slills)
        keyword_score = (keyword_count / total_words) * 100
        keyword_score = min(keyword_score, 25)

    breakdown['keywords'] = round(keyword_score, 2)

    # -------------------------
    # 3. Experience Relevance (15)
    # -------------------------
    experience_keywords = ['experience', 'project', 'internship', 'work', 'organization', 'company', 'firm', 'client', 'team', 'department', 'environment']

    exp_count = 0
    text_lower = extracted_text.lower()

    for word in experience_keywords:
        if word in text_lower:
            exp_count += 1
    
    exp_score = (exp_count / len(experience_keywords)) * 15

    breakdown['experience'] = round(exp_score, 2)

    # -------------------------
    # 4. Formatting (10)
    # -------------------------
    formatting_score = 0

    if len(extracted_text) > 300:
        formatting_score += 5

    if '\n' in extracted_text:
        formatting_score += 5

    breakdown['formatting'] = round(formatting_score, 2)

    # -------------------------
    # TOTAL SCORE
    # -------------------------
    total_score = sum(breakdown.values())

    breakdown['total'] = round(total_score, 2)

    return breakdown 
