# main.py

import re
from analyzer import load_skills, extract_skills, analyze


def read_file(filename):
    try:
        with open(filename, "r") as file:
            return file.read().lower()
    except FileNotFoundError:
        print("Error: File not found -", filename)
        return ""


def clean_text(text):
    return re.sub(r'[^a-zA-Z0-9\s]', '', text)


def analyze_resume(resume_file, job_file, skills_file):

    skills_dict = load_skills(skills_file)

    resume_text = clean_text(read_file(resume_file))
    job_text = clean_text(read_file(job_file))

    resume_skills = extract_skills(resume_text, skills_dict)
    job_skills = extract_skills(job_text, skills_dict)

    percentage, matched, missing = analyze(
        resume_skills, job_skills, skills_dict
    )

    print("\n===== ANALYSIS REPORT =====")
    print("Match Percentage:", percentage, "%")
    print("Matched Skills:", matched)
    print("Missing Skills:", missing)

    if percentage >= 75:
        print("Feedback: Excellent match! Strong candidate.")
    elif percentage >= 50:
        print("Feedback: Good match. Improve missing skills.")
    else:
        print("Feedback: Low match. Focus on required skills.")

    # Save report
    with open("analysis_report.txt", "w") as file:
        file.write("===== SMART RESUME ANALYSIS REPORT =====\n")
        file.write("Match Percentage: " + str(percentage) + "%\n")
        file.write("Matched Skills: " + str(matched) + "\n")
        file.write("Missing Skills: " + str(missing) + "\n")

    print("Report saved as analysis_report.txt")


def main():

    resume_file = "resume.txt"
    job_file = "job_description.txt"
    skills_file = "skills.txt"

    while True:

        print("\n===== SMART RESUME ANALYZER =====")
        print("1. Analyze Resume")
        print("2. Change Resume File")
        print("3. Change Job Description File")
        print("4. Change Skills File")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            analyze_resume(resume_file, job_file, skills_file)

        elif choice == "2":
            resume_file = input("Enter new resume file name: ")

        elif choice == "3":
            job_file = input("Enter new job description file name: ")

        elif choice == "4":
            skills_file = input("Enter new skills file name: ")

        elif choice == "5":
            print("Exiting... Thank you!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
