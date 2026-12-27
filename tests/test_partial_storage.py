
from assessment_service import process_assessment
from database_operations import get_saved_results

student_info = {
    "full_name": "Partial Match Test Student",
    "study_level": "Degree",
    "current_year": 3,
    "expected_graduation_year": 2027
}

student_profile = {
    "Field": "Computer Science",
    "GPA": "Moderate GPA",
    "Extracurricular_Activities": "Moderate Participation",
    "Internships": "No Internship",
    "Projects": "One Project",
    "Leadership_Positions": "No",
    "Field_Specific_Courses": "Moderate Courses",
    "Research_Experience": "No",
    "Coding_Skills": "Beginner",
    "Communication_Skills": "Intermediate",
    "Problem_Solving_Skills": "Intermediate",
    "Teamwork_Skills": "Intermediate",
    "Analytical_Skills": "Intermediate",
    "Presentation_Skills": "Beginner",
    "Networking_Skills": "Beginner",
    "Industry_Certifications": "No"
}

print("=" * 55)
print("TEST: PARTIAL MATCH DATABASE STORAGE")
print("=" * 55)

result = process_assessment(
    student_info,
    student_profile
)

if result["status"] == "success":

    print("Assessment saved successfully!")
    print("Student ID:", result["student_id"])
    print("Assessment ID:", result["assessment_id"])
    print("Matching Method:", result["matching_method"])

    saved_results = get_saved_results(
        result["assessment_id"]
    )

    print("\nSaved Career Recommendations:")

    for career in saved_results["careers"]:

        print("\nCareer:", career["career"])
        print("Rank:", career["recommendation_rank"])
        print("Match Percentage:",
              career["match_percentage"], "%")

    expected = [
        (c["career"], c["match_percentage"], rank)
        for rank, c in enumerate(result["careers"], 1)
    ]

    actual = [
        (c["career"], c["match_percentage"],
         c["recommendation_rank"])
        for c in saved_results["careers"]
    ]

    assert expected == actual, "Saved results do not match!"

    print("\nDATABASE STORAGE TEST PASSED!")

    print("\n" + "=" * 55)
    print("TEST: SAVED CAREER EXPLANATIONS")
    print("=" * 55)

    for explanation in saved_results["explanations"]:

        print("\nCareer:", explanation["career"])
        print("Rule ID:", explanation["rule_id"])
        print("Match Type:", explanation["match_type"])
        print("Match Score:",
              explanation["match_percentage"], "%")

        print("\nWhy This Career?")
        print(explanation["explanation"])

        print("\nMatched Qualifications:")

        for condition in explanation["matched_conditions"]:
            print("-", condition)

        print("\nAreas for Improvement:")

        for condition in explanation["unmatched_conditions"]:

            print("-", condition["attribute"])
            print("  Current:", condition["current"])
            print("  Required:", condition["required"])

    assert result["explanations"] == saved_results["explanations"], (
        "Saved explanations do not match!"
    )

    assert not saved_results["has_legacy_results"]

    print("\nEXPLANATION STORAGE TEST PASSED!")

else:

    print("Error:", result)
