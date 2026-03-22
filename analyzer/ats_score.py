import os

# This code is reading a text file and converting it into a dictionary
def load_job_roles():

    # for file location
    file_path = os.path.join(os.path.dirname(__file__), 'job_roles.txt')

    #Store the roles
    roles = {}

    with open(file_path, 'r') as file:

        for line in file:

            if ":" in line:

                role, skills = line.split(":")

                skill_list = [skill.strip().lower() for skill in skills.split(',')]

                roles[role.strip()] = skill_list
    return roles

# 
def calculate_job_match(user_skills):

    job_roles = load_job_roles()
    results = []

    # normalize user skills
    user_skills = set([skill.strip().lower() for skill in user_skills])

    for role, skills in job_roles.items():

        role_skills = set([skill.strip().lower() for skill in skills])

        if len(role_skills) == 0:
            continue

        matched = user_skills.intersection(role_skills)

        # calculate score
        score = (len(matched) / len(role_skills)) * 100

        # reduce perfect scores slightly for realism
        if score == 100:
            score = 95

        if score > 0:
            results.append({
                "role": role,
                "score": round(score, 2),
                "matched_skills": list(matched),
                "missing_skills": list(role_skills - matched)
            })

    # sort by score
    results.sort(key=lambda x: x["score"], reverse=True)

    return results[:5]