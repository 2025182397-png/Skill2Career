import sqlite3
import os
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(
    BASE_DIR,
    "database",
    "skill2career.db"
)


def get_connection():
    connection = sqlite3.connect(DB_PATH, timeout=10)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def save_assessment_profile(assessment_id, student_profile, connection=None):

    own_connection = connection is None

    if own_connection:
        connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO assessment_profiles (
            assessment_id,
            field,
            gpa,
            extracurricular_activities,
            internships,
            projects,
            leadership_positions,
            field_specific_courses,
            research_experience,
            coding_skills,
            communication_skills,
            problem_solving_skills,
            teamwork_skills,
            analytical_skills,
            presentation_skills,
            networking_skills,
            industry_certifications
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        assessment_id,
        student_profile["Field"],
        student_profile["GPA"],
        student_profile["Extracurricular_Activities"],
        student_profile["Internships"],
        student_profile["Projects"],
        student_profile["Leadership_Positions"],
        student_profile["Field_Specific_Courses"],
        student_profile["Research_Experience"],
        student_profile["Coding_Skills"],
        student_profile["Communication_Skills"],
        student_profile["Problem_Solving_Skills"],
        student_profile["Teamwork_Skills"],
        student_profile["Analytical_Skills"],
        student_profile["Presentation_Skills"],
        student_profile["Networking_Skills"],
        student_profile["Industry_Certifications"]
    ))

    if own_connection:
        connection.commit()
        connection.close()

    print("Assessment profile saved successfully!")



def save_recommendation_results(
    assessment_id, careers,
    connection=None, explanations=None
):

    own_connection = connection is None

    if own_connection:
        connection = get_connection()

    try:

        cursor = connection.cursor()

        explanation_map = {
            item["rule_id"]: item
            for item in (explanations or [])
        }

        for rank, career in enumerate(careers, 1):

            explanation = explanation_map.get(
                career["rule_id"]
            )

            cursor.execute("""
                INSERT INTO recommendation_results (
                    assessment_id,
                    career,
                    match_percentage,
                    recommendation_rank,
                    rule_id,
                    match_type,
                    explanation_json
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                assessment_id,
                career["career"],
                career["match_percentage"],
                rank,
                career["rule_id"],
                career["match_type"],
                json.dumps(explanation)
                if explanation is not None else None
            ))

        if own_connection:
            connection.commit()

    except Exception:

        if own_connection:
            connection.rollback()

        raise

    finally:

        if own_connection:
            connection.close()


def save_development_advice(assessment_id, development_advice, connection=None):

    own_connection = connection is None

    if own_connection:
        connection = get_connection()

    cursor = connection.cursor()

    for advice in development_advice:

        cursor.execute("""
            INSERT INTO development_advice (
                assessment_id,
                rule_id,
                advice_title,
                advice_description
            )
            VALUES (?, ?, ?, ?)
        """, (
            assessment_id,
            advice["rule_id"],
            advice["title"],
            advice["advice"]
        ))

    if own_connection:
        connection.commit()
        connection.close()
        print("Development advice saved successfully!")

def create_student(full_name, academic_field, study_level,
                   current_year, expected_graduation_year,
                   connection=None):

    own_connection = connection is None

    if own_connection:
        connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO students (
            full_name,
            academic_field,
            study_level,
            current_year,
            expected_graduation_year
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        full_name,
        academic_field,
        study_level,
        current_year,
        expected_graduation_year
    ))

    student_id = cursor.lastrowid

    if own_connection:
        connection.commit()
        connection.close()

    return student_id

def create_assessment(student_id, connection=None):

    own_connection = connection is None

    if own_connection:
        connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO assessments (
            student_id,
            assessment_date
        )
        VALUES (?, DATE('now', 'localtime'))
    """, (student_id,))

    assessment_id = cursor.lastrowid

    if own_connection:
        connection.commit()
        connection.close()

    return assessment_id



def get_saved_results(assessment_id):

    connection = get_connection()
    connection.row_factory = sqlite3.Row

    try:

        careers = connection.execute("""
            SELECT
                career,
                match_percentage,
                recommendation_rank,
                rule_id,
                match_type,
                explanation_json
            FROM recommendation_results
            WHERE assessment_id = ?
            ORDER BY recommendation_rank
        """, (assessment_id,)).fetchall()

        advice = connection.execute("""
            SELECT
                rule_id,
                advice_title AS title,
                advice_description AS advice
            FROM development_advice
            WHERE assessment_id = ?
            ORDER BY advice_id
        """, (assessment_id,)).fetchall()

        career_results = []
        explanations = []

        for row in careers:

            career = dict(row)

            explanation_json = career.pop(
                "explanation_json", None
            )

            career_results.append(career)

            if explanation_json:

                explanation = json.loads(
                    explanation_json
                )

                explanations.append(explanation)

        return {
            "careers": career_results,
            "explanations": explanations,
            "development_advice": [
                dict(row) for row in advice
            ],
            "has_legacy_results": (
                len(explanations) != len(career_results)
            )
        }

    finally:

        connection.close()
