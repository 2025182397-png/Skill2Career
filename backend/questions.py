
SKILL_OPTIONS = [
    ("No Skill", "No experience"),
    ("Beginner", "Beginner"),
    ("Intermediate", "Intermediate"),
    ("Advanced", "Advanced"),
    ("Excellent", "Excellent")
]

YES_NO_OPTIONS = [
    ("Yes", "Yes"),
    ("No", "No")
]

QUESTIONS = [

    # CATEGORY 1: ACADEMIC BACKGROUND

    {
        "attribute": "GPA",
        "category": "Academic Background",
        "question": "What is your current CGPA?",
        "options": [
            ("Moderate GPA", "Below 3.50"),
            ("High GPA", "3.50 and above")
        ]
    },

    {
        "attribute": "Field_Specific_Courses",
        "category": "Academic Background",
        "question": "How many field-specific courses have you completed?",
        "options": [
            ("No Courses", "None"),
            ("Few Courses", "1 - 3 courses"),
            ("Moderate Courses", "4 - 6 courses"),
            ("Many Courses", "7 or more courses")
        ]
    },

    # CATEGORY 2: EXPERIENCE

    {
        "attribute": "Internships",
        "category": "Experience",
        "question": "How many internships have you completed?",
        "options": [
            ("No Internship", "None"),
            ("One Internship", "One internship"),
            ("Two Internships", "Two or more internships")
        ]
    },

    {
        "attribute": "Projects",
        "category": "Experience",
        "question": "How many academic or personal projects have you completed?",
        "options": [
            ("No Projects", "None"),
            ("One Project", "One project"),
            ("Two Projects", "Two projects"),
            ("Three Projects", "Three projects"),
            ("Four Projects", "Four or more projects")
        ]
    },

    {
        "attribute": "Research_Experience",
        "category": "Experience",
        "question": "Do you have any research experience?",
        "options": YES_NO_OPTIONS
    },

    # CATEGORY 3: INVOLVEMENT

    {
        "attribute": "Extracurricular_Activities",
        "category": "Involvement",
        "question": "How many extracurricular activities have you participated in?",
        "options": [
            ("No Activities", "None"),
            ("Low Participation", "1 - 3 activities"),
            ("Moderate Participation", "4 - 6 activities"),
            ("High Participation", "7 or more activities")
        ]
    },

    {
        "attribute": "Leadership_Positions",
        "category": "Involvement",
        "question": "Have you ever held a leadership position?",
        "options": YES_NO_OPTIONS
    },

    # CATEGORY 4: SKILLS

    {
        "attribute": "Coding_Skills",
        "category": "Skills",
        "question": "How would you rate your coding and programming skills?",
        "options": SKILL_OPTIONS
    },

    {
        "attribute": "Communication_Skills",
        "category": "Skills",
        "question": "How would you rate your communication skills?",
        "options": SKILL_OPTIONS
    },

    {
        "attribute": "Problem_Solving_Skills",
        "category": "Skills",
        "question": "How would you rate your problem-solving skills?",
        "options": SKILL_OPTIONS
    },

    {
        "attribute": "Teamwork_Skills",
        "category": "Skills",
        "question": "How would you rate your ability to work in a team?",
        "options": SKILL_OPTIONS
    },

    {
        "attribute": "Analytical_Skills",
        "category": "Skills",
        "question": "How would you rate your analytical skills?",
        "options": SKILL_OPTIONS
    },

    {
        "attribute": "Presentation_Skills",
        "category": "Skills",
        "question": "How would you rate your presentation skills?",
        "options": SKILL_OPTIONS
    },

    {
        "attribute": "Networking_Skills",
        "category": "Skills",
        "question": "How would you rate your professional networking skills?",
        "options": SKILL_OPTIONS
    },

    # CATEGORY 5: QUALIFICATION

    {
        "attribute": "Industry_Certifications",
        "category": "Qualification",
        "question": "Do you have any industry-related or professional certifications?",
        "options": YES_NO_OPTIONS
    }
]
