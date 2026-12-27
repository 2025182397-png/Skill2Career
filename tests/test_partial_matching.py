from inference_engine import generate_recommendation
from explanation_facility import generate_career_explanation

# Test 1: Exact Matching
exact_profile = {
    "Field": "Computer Science",
    "GPA": "High GPA",
    "Extracurricular_Activities": "Moderate Participation",
    "Internships": "No Internship",
    "Projects": "Three Projects",
    "Leadership_Positions": "Yes",
    "Field_Specific_Courses": "Moderate Courses",
    "Research_Experience": "Yes",
    "Coding_Skills": "Advanced",
    "Communication_Skills": "Advanced",
    "Problem_Solving_Skills": "Advanced",
    "Teamwork_Skills": "Excellent",
    "Analytical_Skills": "Advanced",
    "Presentation_Skills": "Advanced",
    "Networking_Skills": "Excellent",
    "Industry_Certifications": "Yes"
}


# Test 2: Partial Matching

partial_profile = exact_profile.copy()

partial_profile.update({
    "GPA": "Moderate GPA",
    "Coding_Skills": "Beginner",
    "Projects": "One Project",
    "Research_Experience": "No",
    "Problem_Solving_Skills": "Intermediate",
    "Analytical_Skills": "Intermediate",
    "Communication_Skills": "Intermediate",
    "Teamwork_Skills": "Intermediate",
    "Presentation_Skills": "Beginner",
    "Networking_Skills": "Beginner",
    "Industry_Certifications": "No",
    "Leadership_Positions": "No"
})



def display_results(test_name, profile):

    print("\n" + "=" * 55)
    print(test_name)
    print("=" * 55)

    result = generate_recommendation(profile)

    if result["status"] != "success":
        print(result)
        return

    print("Matching Method:", result["matching_method"])

    if not result["careers"]:
        print("No career match found.")

    for rank, career in enumerate(result["careers"], 1):

        print("\nRank:", rank)
        print("Career:", career["career"])
        print("Rule ID:", career["rule_id"])
        print("Match Type:", career["match_type"])
        print("Match Percentage:",
              career["match_percentage"], "%")

        print("Matched Conditions:",
              career["matched_count"],
              "/",
              career["total_conditions"])

        print("\nAreas for Improvement:")

        if not career["unmatched_conditions"]:
            print("All rule conditions matched.")

        for condition in career["unmatched_conditions"]:

            print("-", condition["attribute"])
            print("  Current:", condition["student_value"])
            print("  Required:", condition["required_values"])


display_results("TEST 1: EXACT MATCHING", exact_profile)

display_results("TEST 2: PARTIAL MATCHING", partial_profile)


def test_explanation(test_name, profile):

    print("\n" + "=" * 55)
    print(test_name)
    print("=" * 55)

    result = generate_recommendation(profile)

    if result["status"] != "success":
        print(result)
        return

    for career in result["careers"]:

        explanation = generate_career_explanation(
            profile, career
        )

        print("\nCareer:", explanation["career"])
        print("Match Type:", explanation["match_type"])
        print("Match Score:",
              explanation["match_percentage"], "%")

        print("\nWhy This Career?")
        print(explanation["explanation"])

        print("\nMatched Qualifications:")

        for condition in explanation["matched_conditions"]:
            print("-", condition)

        print("\nAreas for Improvement:")

        if not explanation["unmatched_conditions"]:
            print("All rule conditions matched.")

        for condition in explanation["unmatched_conditions"]:

            print("-", condition["attribute"])
            print("  Current:", condition["current"])
            print("  Required:", condition["required"])


test_explanation(
    "TEST 3: EXACT MATCH EXPLANATION",
    exact_profile
)

test_explanation(
    "TEST 4: PARTIAL MATCH EXPLANATION",
    partial_profile
)
