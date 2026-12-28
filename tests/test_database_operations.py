from backend.database_operations import create_student, create_assessment

student_id = create_student(
    "Test Student 2",
    "Computer Science",
    "Degree",
    2,
    2028
)

print("Student ID:", student_id)

assessment_id = create_assessment(student_id)

print("Assessment ID:", assessment_id)