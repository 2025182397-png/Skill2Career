from inference_engine import generate_recommendation
from explanation_facility import generate_career_explanation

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

result = generate_recommendation(student_profile)

if result["status"] == "success":

    for career in result["careers"]:

        explanation = generate_career_explanation(
            student_profile, career
        )

        print("\nCAREER:", explanation["career"])
        print("Rule ID:", explanation["rule_id"])

        print("\nMatched Conditions:")

        for condition in explanation["matched_conditions"]:
            print("-", condition)

        print("\nExplanation:")
        print(explanation["explanation"])
        print("=" * 50)

else:
    print(result["message"])