
import sqlite3
from pathlib import Path

# Locate the project database
BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "database" / "skill2career.db"
print("Database path:", DB_PATH)
print("Database exists:", DB_PATH.exists())

# Connect to SQLite database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Get original selected dataset
cursor.execute("SELECT * FROM selected_dataset")
rows = cursor.fetchall()

if not rows:
    raise ValueError("selected_dataset is empty!")

# Mapping for categorical variables

def categorize_gpa(value):
    return "High GPA" if value >= 3.50 else "Moderate GPA"


def categorize_extracurricular(value):
    if value == 0:
        return "No Activities"
    elif value <= 3:
        return "Low Participation"
    elif value <= 6:
        return "Moderate Participation"
    else:
        return "High Participation"


def categorize_courses(value):
    if value == 0:
        return "No Courses"
    elif value <= 3:
        return "Few Courses"
    elif value <= 6:
        return "Moderate Courses"
    else:
        return "Many Courses"


internship_mapping = {
    0: "No Internship",
    1: "One Internship",
    2: "Two Internships"
}

project_mapping = {
    0: "No Projects",
    1: "One Project",
    2: "Two Projects",
    3: "Three Projects",
    4: "Four Projects"
}

yes_no_mapping = {
    0: "No",
    1: "Yes"
}

skill_mapping = {
    0: "No Skill",
    1: "Beginner",
    2: "Intermediate",
    3: "Advanced",
    4: "Excellent"
}

# Process each record
processed_rows = []

for row in rows:
    (
        career_id, field, career, gpa,
        extracurricular, internships, projects,
        leadership, courses, research,
        coding, communication, problem_solving,
        teamwork, analytical, presentation,
        networking, certifications
    ) = row

    processed_rows.append((
        career_id,
        field,
        career,
        categorize_gpa(gpa),
        categorize_extracurricular(extracurricular),
        internship_mapping[internships],
        project_mapping[projects],
        yes_no_mapping[leadership],
        categorize_courses(courses),
        yes_no_mapping[research],
        skill_mapping[coding],
        skill_mapping[communication],
        skill_mapping[problem_solving],
        skill_mapping[teamwork],
        skill_mapping[analytical],
        skill_mapping[presentation],
        skill_mapping[networking],
        yes_no_mapping[certifications]
    ))

# Create a new processed table
cursor.execute("DROP TABLE IF EXISTS processed_dataset")

cursor.execute("""
CREATE TABLE processed_dataset (
    career_id INTEGER,
    Field TEXT,
    Career TEXT,
    GPA TEXT,
    Extracurricular_Activities TEXT,
    Internships TEXT,
    Projects TEXT,
    Leadership_Positions TEXT,
    Field_Specific_Courses TEXT,
    Research_Experience TEXT,
    Coding_Skills TEXT,
    Communication_Skills TEXT,
    Problem_Solving_Skills TEXT,
    Teamwork_Skills TEXT,
    Analytical_Skills TEXT,
    Presentation_Skills TEXT,
    Networking_Skills TEXT,
    Industry_Certifications TEXT
)
""")

# Insert processed records
cursor.executemany("""
INSERT INTO processed_dataset VALUES (
    ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
    ?, ?, ?, ?, ?, ?, ?, ?
)
""", processed_rows)

conn.commit()

# Verify processed records
cursor.execute("SELECT COUNT(*) FROM processed_dataset")
total = cursor.fetchone()[0]

print("Data preprocessing completed successfully!")
print("Total processed records:", total)
print("New table: processed_dataset")

conn.close()
