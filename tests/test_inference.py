
from inference_engine import generate_recommendation

# Sample student profile for testing
student_profile = {
    "Field": "Engineering",
    "GPA": "High GPA",
    "Extracurricular_Activities": "Moderate Participation",
    "Internships": "No Internship",
    "Projects": "Two Projects",
    "Leadership_Positions": "Yes",
    "Field_Specific_Courses": "Many Courses",
    "Research_Experience": "No",
    "Coding_Skills": "Expert",
    "Communication_Skills": "Advanced",
    "Problem_Solving_Skills": "Advanced",
    "Teamwork_Skills": "Advanced",
    "Analytical_Skills": "Advanced",
    "Presentation_Skills": "Intermediate",
    "Networking_Skills": "Intermediate",
    "Industry_Certifications": "No"
}

result = generate_recommendation(student_profile)

print("\nCAREER RECOMMENDATION")
print("=====================")
print(result)
