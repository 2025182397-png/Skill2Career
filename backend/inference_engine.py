# Inference Engine
# Expert System for Personalized Career Guidance

from knowledge_base import (
    ENGINEERING_RULES,
    LAW_RULES,
    COMPUTER_SCIENCE_RULES,
    BUSINESS_RULES,
    ARCHITECTURE_RULES,
    STUDENT_DEVELOPMENT_RULES
    
)

REQUIRED_FIELDS = [
    "Field",
    "GPA",
    "Extracurricular_Activities",
    "Internships",
    "Projects",
    "Leadership_Positions",
    "Field_Specific_Courses",
    "Research_Experience",
    "Coding_Skills",
    "Communication_Skills",
    "Problem_Solving_Skills",
    "Teamwork_Skills",
    "Analytical_Skills",
    "Presentation_Skills",
    "Networking_Skills",
    "Industry_Certifications"
]

VALID_VALUES = {
    "Field": [
        "Engineering",
        "Law",
        "Computer Science",
        "Business",
        "Architecture"
    ],
    "GPA": [
        "Moderate GPA",
        "High GPA"
    ],
    "Extracurricular_Activities": [
        "No Activities",
        "Low Participation",
        "Moderate Participation",
        "High Participation"
    ],
    "Internships": [
        "No Internship",
        "One Internship",
        "Two Internships"
    ],
    "Projects": [
        "No Projects",
        "One Project",
        "Two Projects",
        "Three Projects",
        "Four Projects"
    ],
    "Leadership_Positions": ["Yes", "No"],
    "Field_Specific_Courses": [
        "No Courses",
        "Few Courses",
        "Moderate Courses",
        "Many Courses"
    ],
    "Research_Experience": ["Yes", "No"],
    "Coding_Skills": [
        "No Skill", "Beginner", "Intermediate",
        "Advanced", "Excellent"
    ],
    "Communication_Skills": [
        "No Skill", "Beginner", "Intermediate",
        "Advanced", "Excellent"
    ],
    "Problem_Solving_Skills": [
        "No Skill", "Beginner", "Intermediate",
        "Advanced", "Excellent"
    ],
    "Teamwork_Skills": [
        "No Skill", "Beginner", "Intermediate",
        "Advanced", "Excellent"
    ],
    "Analytical_Skills": [
        "No Skill", "Beginner", "Intermediate",
        "Advanced", "Excellent"
    ],
    "Presentation_Skills": [
        "No Skill", "Beginner", "Intermediate",
        "Advanced", "Excellent"
    ],
    "Networking_Skills": [
        "No Skill", "Beginner", "Intermediate",
        "Advanced", "Excellent"
    ],
    "Industry_Certifications": ["Yes", "No"]
}



def validate_student_profile(student_profile):
    """
    Validate required fields and accepted input values.
    """

    missing_fields = []
    invalid_fields = []

    # Check for missing fields
    for field in REQUIRED_FIELDS:
        value = student_profile.get(field)

        if value is None or value == "":
            missing_fields.append(field)

    # Check for invalid values
    for field in REQUIRED_FIELDS:
        value = student_profile.get(field)

        if value is not None and value != "":
            if value not in VALID_VALUES[field]:
                invalid_fields.append(field)

    # Return validation result
    if missing_fields or invalid_fields:
        return {
            "is_valid": False,
            "message": "Please check your student profile information.",
            "missing_fields": missing_fields,
            "invalid_fields": invalid_fields
        }

    return {
        "is_valid": True,
        "message": "Student profile is valid.",
        "missing_fields": [],
        "invalid_fields": []
    }


def get_rules_by_field(field):
    """
    Select career rules based on the student's field.
    """

    if field == "Engineering":
        return ENGINEERING_RULES

    elif field == "Law":
        return LAW_RULES

    elif field == "Computer Science":
        return COMPUTER_SCIENCE_RULES

    elif field == "Business":
        return BUSINESS_RULES

    elif field == "Architecture":
        return ARCHITECTURE_RULES

    else:
        return []
    
def match_rule(student_profile, rule):
    """
    Check whether the student's profile matches
    all conditions in a career rule.
    """

    conditions = rule["conditions"]

    for variable, accepted_values in conditions.items():

        student_value = student_profile.get(variable)

        if student_value not in accepted_values:
            return False

    return True    
def get_matched_careers(student_profile):
    """
    Find all careers that match the student's profile.
    """

    field = student_profile.get("Field")

    rules = get_rules_by_field(field)

    matched_careers = []

    for rule in rules:

        if match_rule(student_profile, rule):

            matched_careers.append({
                "career": rule["career"],
                "rule_id": rule["rule_id"],
                "conditions": rule["conditions"]
            })

    return matched_careers
def rank_careers(matched_careers):
    """
    Rank matched careers based on the number
    of conditions in each matched rule.
    """

    ranked_careers = sorted(
        matched_careers,
        key=lambda career: len(career["conditions"]),
        reverse=True
    )

    return ranked_careers[:3]
def get_development_advice(student_profile):
    """
    Generate development advice based on
    the student's skills and experience.
    """

    development_advice = []

    for rule in STUDENT_DEVELOPMENT_RULES:

        if match_rule(student_profile, rule):

            development_advice.append({
                "rule_id": rule["rule_id"],
                "title": rule["advice_title"],
                "advice": rule["advice"]
            })

    return development_advice


def generate_recommendation(student_profile):

    # Validate student profile
    validation = validate_student_profile(student_profile)

    if not validation["is_valid"]:

        return {
            "status": "error",
            "message": "Invalid student profile.",
            "missing_fields": validation["missing_fields"],
            "invalid_fields": validation["invalid_fields"],
            "careers": [],
            "development_advice": []
        }

    # Find exact career matches
    exact_matches = get_matched_careers(student_profile)

    if exact_matches:

        ranked_careers = rank_careers(exact_matches)

        careers = []

        for career in ranked_careers:

            result = calculate_rule_match(
                student_profile,
                career
            )

            result["match_type"] = "Exact Match"

            careers.append(result)

        matching_method = "Exact Matching"

    else:

        # Find partial matches if no exact match exists
        careers = get_partial_matches(student_profile)

        matching_method = (
            "Partial Matching"
            if careers
            else "No Match"
        )

    # Generate personal development advice
    development_advice = get_development_advice(
        student_profile
    )

    return {
        "status": "success",
        "field": student_profile["Field"],
        "matching_method": matching_method,
        "careers": careers,
        "development_advice": development_advice
    }


# Partial Rule Matching
def calculate_rule_match(student_profile, rule):

    matched_conditions = []
    unmatched_conditions = []

    for attribute, allowed_values in rule["conditions"].items():

        # Academic field is already used to filter rules
        if attribute == "Field":
            continue

        student_value = student_profile.get(attribute)

        if student_value in allowed_values:

            matched_conditions.append({
                "attribute": attribute,
                "student_value": student_value
            })

        else:

            unmatched_conditions.append({
                "attribute": attribute,
                "student_value": student_value,
                "required_values": allowed_values
            })

    total_conditions = (
        len(matched_conditions) +
        len(unmatched_conditions)
    )

    if total_conditions > 0:

        match_percentage = round(
            len(matched_conditions) /
            total_conditions * 100, 2
        )

    else:

        match_percentage = 0

    return {
        "rule_id": rule["rule_id"],
        "career": rule["career"],
        "conditions": rule["conditions"],
        "match_percentage": match_percentage,
        "matched_count": len(matched_conditions),
        "total_conditions": total_conditions,
        "matched_conditions": matched_conditions,
        "unmatched_conditions": unmatched_conditions
    }

# Find and Rank Partial Career Matches
def get_partial_matches(student_profile):

    academic_field = student_profile["Field"]

    rules = get_rules_by_field(academic_field)

    partial_matches = []

    for rule in rules:

        result = calculate_rule_match(
            student_profile,
            rule
        )

        # Minimum 50% of rule conditions must match
        if result["match_percentage"] >= 50:

            result["match_type"] = (
                "Exact Match"
                if not result["unmatched_conditions"]
                else "Partial Match"
            )

            partial_matches.append(result)

    # Rank by percentage, matched conditions and rule ID
    partial_matches.sort(
        key=lambda career: (
            -career["match_percentage"],
            -career["matched_count"],
            career["rule_id"]
        )
    )

    # Avoid repeated career recommendations
    unique_careers = []
    seen_careers = set()

    for career in partial_matches:

        career_name = career["career"]

        if career_name not in seen_careers:

            unique_careers.append(career)
            seen_careers.add(career_name)

    # Return maximum 3 recommendations
    return unique_careers[:3]
