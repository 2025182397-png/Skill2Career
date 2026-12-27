
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

db_folder = os.path.join(BASE_DIR, "database")
os.makedirs(db_folder, exist_ok=True)

db_path = os.path.join(db_folder, "skill2career.db")

connection = sqlite3.connect(db_path)
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    academic_field TEXT,
    study_level TEXT,
    current_year INTEGER,
    expected_graduation_year INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS assessments (
    assessment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    gpa REAL,
    extracurricular_activities INTEGER,
    internships INTEGER,
    projects INTEGER,
    assessment_date TEXT,
    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS assessment_profiles (
    profile_id INTEGER PRIMARY KEY AUTOINCREMENT,
    assessment_id INTEGER,
    field TEXT,
    gpa TEXT,
    extracurricular_activities TEXT,
    internships TEXT,
    projects TEXT,
    leadership_positions TEXT,
    field_specific_courses TEXT,
    research_experience TEXT,
    coding_skills TEXT,
    communication_skills TEXT,
    problem_solving_skills TEXT,
    teamwork_skills TEXT,
    analytical_skills TEXT,
    presentation_skills TEXT,
    networking_skills TEXT,
    industry_certifications TEXT,
    FOREIGN KEY (assessment_id)
        REFERENCES assessments(assessment_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS recommendation_results (
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    assessment_id INTEGER,
    career TEXT,
    match_percentage REAL,
    recommendation_rank INTEGER,
    FOREIGN KEY (assessment_id)
        REFERENCES assessments(assessment_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS development_advice (
    advice_id INTEGER PRIMARY KEY AUTOINCREMENT,
    assessment_id INTEGER,
    rule_id INTEGER,
    advice_title TEXT,
    advice_description TEXT,
    FOREIGN KEY (assessment_id)
        REFERENCES assessments(assessment_id)
)
""")


connection.commit()
connection.close()

print("Skill2Career database created successfully!")
