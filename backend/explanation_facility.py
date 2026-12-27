
def generate_career_explanation(student_profile, career):

    matched_conditions = []
    unmatched_conditions = []

    for attribute, allowed_values in career["conditions"].items():

        # Academic field is already used for filtering
        if attribute == "Field":
            continue

        student_value = student_profile.get(attribute)

        attribute_name = attribute.replace("_", " ")

        if student_value in allowed_values:

            matched_conditions.append(
                f"{attribute_name}: {student_value}"
            )

        else:

            unmatched_conditions.append({
                "attribute": attribute_name,
                "current": student_value,
                "required": " or ".join(allowed_values)
            })

    match_percentage = career["match_percentage"]
    match_type = career["match_type"]

    if match_type == "Exact Match":

        explanation = (
            f"This career is recommended because your "
            f"assessment profile satisfies all the "
            f"conditions of Rule {career['rule_id']}."
        )

    else:

        explanation = (
            f"Your assessment profile matches "
            f"{match_percentage}% of the conditions "
            f"for this career in Rule {career['rule_id']}. "
            f"You may consider developing the areas "
            f"listed below to better align with this "
            f"career path."
        )

    return {
        "career": career["career"],
        "rule_id": career["rule_id"],
        "match_type": match_type,
        "match_percentage": match_percentage,
        "matched_conditions": matched_conditions,
        "unmatched_conditions": unmatched_conditions,
        "matched_count": career["matched_count"],
        "total_conditions": career["total_conditions"],
        "explanation": explanation
    }
