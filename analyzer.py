# analyzer.py

def load_skills(filename="skills.txt"):
    skills = {}

    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    skill, weight = line.split(",")
                    skills[skill.lower()] = int(weight)

    except FileNotFoundError:
        print("Error: skills file not found.")

    return skills


def extract_skills(text, skills_dict):
    found_skills = []

    for skill in skills_dict.keys():
        if skill in text:
            found_skills.append(skill)

    return found_skills


def analyze(resume_skills, job_skills, skills_dict):

    resume_set = set(resume_skills)
    job_set = set(job_skills)

    matched = resume_set & job_set
    missing = job_set - resume_set

    total_job_weight = sum(skills_dict[skill] for skill in job_set)
    matched_weight = sum(skills_dict[skill] for skill in matched)

    if total_job_weight == 0:
        percentage = 0
    else:
        percentage = (matched_weight / total_job_weight) * 100

    return round(percentage, 2), matched, missing
