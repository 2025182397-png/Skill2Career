
import os
import sys
from pathlib import Path

from flask import Flask, render_template, request, session, redirect, url_for

# Connect backend folder
BASE_DIR = Path(__file__).resolve().parent
BACKEND_DIR = BASE_DIR / "backend"

sys.path.insert(0, str(BACKEND_DIR))

# Import backend modules
from questions import QUESTIONS
from assessment_service import process_assessment
from database_operations import get_saved_results
from inference_engine import generate_recommendation
from explanation_facility import generate_career_explanation
from chaining import forward_chain, backward_chain
from inference_engine import get_rules_by_field

app = Flask(__name__)
import secrets

app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/field", methods=["GET", "POST"])
def choose_field():

    if request.method == "POST":

        selected_field = request.form.get("field")

        valid_fields = [
            "Engineering",
            "Law",
            "Business",
            "Computer Science",
            "Architecture"
        ]

        if selected_field not in valid_fields:
            return "Invalid academic field", 400

        
        if session.get("academic_field") != selected_field:

            session.pop("student_info", None)
            session.pop("answers", None)
            session.pop("assessment_id", None)
            session.pop("goal_facts", None)

        session["academic_field"] = selected_field


        return redirect(url_for("profile"))

    return render_template("field.html")

@app.route("/profile", methods=["GET", "POST"])
def profile():

    academic_field = session.get("academic_field")

    if not academic_field:
        return redirect(url_for("choose_field"))

    if request.method == "POST":

        full_name = request.form.get("full_name", "").strip()
        study_level = request.form.get("study_level")
        current_year = request.form.get("current_year", type=int)
        graduation_year = request.form.get(
            "expected_graduation_year", type=int
        )

        if not full_name:
            return "Please enter your full name", 400

        if study_level not in ["Diploma", "Degree", "Master", "PhD"]:
            return "Invalid study level", 400

        if current_year not in range(1, 7):
            return "Invalid year of study", 400

        if graduation_year not in range(2026, 2041):
            return "Invalid graduation year", 400

        
        new_student_info = {
            "full_name": full_name,
            "study_level": study_level,
            "current_year": current_year,
            "expected_graduation_year": graduation_year
        }

        if session.get("student_info") != new_student_info:

            session.pop("answers", None)
            session.pop("assessment_id", None)

        session["student_info"] = new_student_info


        return redirect(url_for("assessment"))

    return render_template(
        "profile.html",
        academic_field=academic_field
    )

@app.route("/assessment")
def assessment():

    if not session.get("academic_field"):
        return redirect(url_for("choose_field"))

    if not session.get("student_info"):
        return redirect(url_for("profile"))

    return render_template("assessment.html")


@app.route("/assessment/start")
def start_assessment():

    if not session.get("academic_field"):
        return redirect(url_for("choose_field"))

    if not session.get("student_info"):
        return redirect(url_for("profile"))

    if "answers" not in session:
        session["answers"] = {}

    for index, question in enumerate(QUESTIONS):

        if question["attribute"] not in session["answers"]:

            return redirect(url_for(
                "assessment_question",
                question_number=index + 1
            ))

    return redirect(url_for("assessment_completed"))



@app.route("/assessment/question/<int:question_number>",
           methods=["GET", "POST"])
def assessment_question(question_number):

    if not session.get("academic_field"):
        return redirect(url_for("choose_field"))

    if not session.get("student_info"):
        return redirect(url_for("profile"))

    if "answers" not in session:
        return redirect(url_for("assessment"))

    total_questions = len(QUESTIONS)

    if question_number < 1 or question_number > total_questions:
        return redirect(url_for(
            "assessment_question",
            question_number=1
        ))

    question = QUESTIONS[question_number - 1]

    answers = session.get("answers", {})

    attribute = question["attribute"]

    # Prevent skipping unanswered questions
    for index in range(question_number - 1):

        if QUESTIONS[index]["attribute"] not in answers:
            return redirect(url_for(
                "assessment_question",
                question_number=index + 1
            ))

    if request.method == "POST":

        action = request.form.get("action")
        selected_answer = request.form.get("answer")

        valid_options = [
            value for value, label in question["options"]
        ]

        # Save selected answer

        if selected_answer in valid_options:

            if answers.get(attribute) != selected_answer:

                session.pop("assessment_id", None)

            answers[attribute] = selected_answer
            session["answers"] = answers


        # Previous button
        if action == "previous":

            return redirect(url_for(
                "assessment_question",
                question_number=max(1, question_number - 1)
            ))

        # Validate answer
        if selected_answer not in valid_options:
            return "Please select a valid answer.", 400

        # Next button
        if question_number < total_questions:

            return redirect(url_for(
                "assessment_question",
                question_number=question_number + 1
            ))

        # Check all questions are answered
        for index, item in enumerate(QUESTIONS):

            if answers.get(item["attribute"]) not in [
                value for value, label in item["options"]
            ]:
                return redirect(url_for(
                    "assessment_question",
                    question_number=index + 1
                ))

        return redirect(url_for("assessment_completed"))

    progress = round(
        (question_number / total_questions) * 100
    )

    return render_template(
        "question.html",
        why=sorted(r["rule_id"] for r in get_rules_by_field(session["academic_field"])
                   if attribute in r["conditions"]),
        question=question,
        question_number=question_number,
        total_questions=total_questions,
        progress=progress,
        selected_answer=answers.get(attribute)
    )


@app.route("/assessment/completed")
def assessment_completed():

    if not session.get("academic_field"):
        return redirect(url_for("choose_field"))

    if not session.get("student_info"):
        return redirect(url_for("profile"))

    answers = session.get("answers", {})

    total_questions = len(QUESTIONS)

    # Ensure all questions have valid answers
    for index, question in enumerate(QUESTIONS):

        valid_options = [
            value for value, label in question["options"]
        ]

        if answers.get(question["attribute"]) not in valid_options:

            return redirect(url_for(
                "assessment_question",
                question_number=index + 1
            ))

    # Calculate assessment progress
    answered_questions = sum(
        1 for question in QUESTIONS
        if question["attribute"] in answers
    )

    progress = round(
        (answered_questions / total_questions) * 100
    )

    # Category icons
    category_icons = {
        "Academic Background": "🎓",
        "Experience": "💼",
        "Involvement": "👥",
        "Skills": "🧠",
        "Qualification": "🏅"
    }

    # Calculate category summary
    category_summary = {}

    for question in QUESTIONS:

        category = question["category"]

        if category not in category_summary:

            category_summary[category] = {
                "name": category,
                "icon": category_icons.get(category, "✓"),
                "total": 0,
                "answered": 0
            }

        category_summary[category]["total"] += 1

        if question["attribute"] in answers:

            category_summary[category]["answered"] += 1

    categories = list(category_summary.values())

    return render_template(
        "completed.html",
        answered_questions=answered_questions,
        total_questions=total_questions,
        progress=progress,
        categories=categories
    )



@app.route("/results", methods=["GET", "POST"])
def results():

    academic_field = session.get("academic_field")
    student_info = session.get("student_info")
    answers = session.get("answers", {})

    if not academic_field:
        return redirect(url_for("choose_field"))

    if not student_info:
        return redirect(url_for("profile"))

    if not answers:
        return redirect(url_for("assessment"))

    # Validate assessment answers
    for index, question in enumerate(QUESTIONS):

        valid_options = [
            value for value, label in question["options"]
        ]

        if answers.get(question["attribute"]) not in valid_options:

            return redirect(url_for(
                "assessment_question",
                question_number=index + 1
            ))

    student_profile = {
        "Field": academic_field,
        **answers
    }

    # Check existing assessment
    assessment_id = session.get("assessment_id")

    # Save only if assessment has not been saved
    if request.method == "POST":

        if not assessment_id:

            result = process_assessment(
                student_info,
                student_profile
            )

            if result["status"] != "success":
                return "Unable to process assessment.", 500

            session["assessment_id"] = result["assessment_id"]

        return redirect(url_for("results"))

    # Redirect if no saved assessment
    if not assessment_id:
        return redirect(url_for("assessment_completed"))

    
    # Retrieve saved results from SQLite
    saved_results = get_saved_results(assessment_id)

    # Handle old assessments without saved explanations
    if saved_results["has_legacy_results"]:

        session.pop("assessment_id", None)

        return redirect(url_for("assessment_completed"))

    return render_template(
        "results.html",
        student_info=student_info,
        academic_field=academic_field,
        result=saved_results,
        trace=forward_chain(student_profile)[1]
    )



@app.route("/goal", methods=["GET", "POST"])
def goal_check():
    field = session.get("academic_field")
    if not field:
        return redirect(url_for("choose_field"))
    careers = sorted({r["career"] for r in get_rules_by_field(field)})
    goal = request.args.get("career")
    if goal not in careers:
        goal = None
    if request.args.get("reset"):
        session["goal_facts"] = {}
        return redirect(url_for("goal_check", career=goal))
    facts = session.get("goal_facts", {})
    result = backward_chain(goal, field, facts) if goal else None
    questions = {q["attribute"]: q for q in QUESTIONS}
    if request.method == "POST" and result and result["status"] == "ask":
        answer = request.form.get("answer")
        if answer not in [v for v, _ in questions[result["attribute"]]["options"]]:
            return "Please select a valid answer.", 400
        session["goal_facts"] = {**facts, result["attribute"]: answer}
        return redirect(url_for("goal_check", career=goal))
    question = questions.get(result["attribute"]) if result and result["status"] == "ask" else None
    return render_template("goal.html", field=field, careers=careers, goal=goal,
                           result=result, question=question)


@app.route("/assessment/retake", methods=["POST"])
def retake_assessment():

    if not session.get("academic_field"):
        return redirect(url_for("choose_field"))

    if not session.get("student_info"):
        return redirect(url_for("profile"))

    # Clear previous assessment session
    session.pop("answers", None)
    session.pop("assessment_id", None)

    # Start a new assessment
    return redirect(url_for("assessment"))


if __name__ == "__main__":
    app.run(debug=False, port=5000)