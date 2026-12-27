from explanation_facility import generate_career_explanation

from database_operations import (
    get_connection,
    create_student,
    create_assessment,
    save_assessment_profile,
    save_recommendation_results,
    save_development_advice
)

from inference_engine import generate_recommendation

def process_assessment(student_info, student_profile):

    result = generate_recommendation(student_profile)

    if result["status"] != "success":
        return result

    result["explanations"] = []

    for career in result["careers"]:

        explanation = generate_career_explanation(
            student_profile, career
        )

        result["explanations"].append(explanation)

    connection = get_connection()
    
    try:
        student_id = create_student(
            student_info["full_name"],
            student_profile["Field"],
            student_info["study_level"],
            student_info["current_year"],
            student_info["expected_graduation_year"],
            connection=connection
        )

        assessment_id = create_assessment(
            student_id,
            connection=connection
        )

        save_assessment_profile(
            assessment_id,
            student_profile,
            connection=connection
        )


        save_recommendation_results(
        assessment_id,
        result["careers"],
        connection=connection,
        explanations=result["explanations"]
        )


        save_development_advice(
            assessment_id,
            result["development_advice"],
            connection=connection
        )

        connection.commit()

        result["student_id"] = student_id
        result["assessment_id"] = assessment_id

        return result

    except Exception as error:
        connection.rollback()

        return {
            "status": "error",
            "message": str(error)
        }

    finally:
        connection.close()