from assessment_service import process_assessment

student_info = {
    "full_name": "Test Student 3",
    "study_level": "Degree",
    "current_year": 3,
    "expected_graduation_year": 2027
}

student_profile = {
    "Field": "Engineering",
    "GPA": "High GPA",
    "Extracurricular_Activities": "Moderate Participation",
    "Internships": "No Internship",
    "Projects": "Two Projects",
    "Leadership_Positions": "Yes",
    "Field_Specific_Courses": "Many Courses",
    "Research_Experience": "No",
    "Coding_Skills": "Beginner",
    "Communication_Skills": "Advanced",
    "Problem_Solving_Skills": "Advanced",
    "Teamwork_Skills": "Advanced",
    "Analytical_Skills": "Advanced",
    "Presentation_Skills": "Intermediate",
    "Networking_Skills": "Intermediate",
    "Industry_Certifications": "No"
}

result = process_assessment(student_info, student_profile)

print("\nASSESSMENT RESULT")
print("====================")

if result["status"] == "success":

    print("Student ID:", result["student_id"])
    print("Assessment ID:", result["assessment_id"])

    print("\nCAREER RECOMMENDATIONS")

    for rank, career in enumerate(result["careers"], start=1):
        print(f"{rank}. {career['career']}")

    print("\nDEVELOPMENT ADVICE")

    for advice in result["development_advice"]:
        print("-", advice["title"])
        print(" ", advice["advice"])

    print("\nCAREER EXPLANATIONS")

    for explanation in result["explanations"]:

        print("\nCareer:", explanation["career"])
        print("Rule ID:", explanation["rule_id"])

        print("Matched Conditions:")

        for condition in explanation["matched_conditions"]:
            print("-", condition)

        print("Explanation:", explanation["explanation"])

else:
    print("Error:", result["message"])