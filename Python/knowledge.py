"""Knowledge base for the MUST Expert Guide System.
All program data and scoring rules in plain Python dicts.
"""

PROGRAMS = {
    "ai": {
        "name": "Artificial Intelligence",
        "description": (
            "You think analytically and love solving complex problems with data and logic. "
            "The AI program will develop your skills in machine learning, neural networks, "
            "and intelligent system design."
        ),
        "careers": [
            "AI Engineer",
            "Data Scientist",
            "Machine Learning Researcher",
            "NLP Specialist",
            "Computer Vision Engineer",
            "Robotics Engineer",
        ],
        "courses": {
            1: ["Mathematics I", "Programming Fundamentals", "Introduction to AI",
                "Statistics & Probability", "Physics"],
            2: ["Data Structures", "Algorithms", "Discrete Mathematics",
                "Database Systems", "Object-Oriented Programming", "Logic & Reasoning"],
            3: ["Machine Learning", "Neural Networks", "Computer Vision",
                "Natural Language Processing", "Knowledge Representation", "Expert Systems"],
            4: ["Deep Learning", "Robotics", "AI Ethics",
                "Graduation Project I", "Graduation Project II"],
        },
    },
    "cs": {
        "name": "Computer Science",
        "description": (
            "You love building things and thinking systematically about software. "
            "The CS program will give you deep technical skills to become a top-tier engineer "
            "in software, networking, or cybersecurity."
        ),
        "careers": [
            "Software Engineer",
            "Backend Developer",
            "Network Engineer",
            "Cybersecurity Analyst",
            "DevOps Engineer",
            "Systems Architect",
        ],
        "courses": {
            1: ["Mathematics", "Programming I & II", "Computer Architecture", "Digital Logic"],
            2: ["Data Structures", "Object-Oriented Programming", "Operating Systems",
                "Database Systems", "Web Development"],
            3: ["Software Engineering", "Computer Networks", "Algorithms",
                "Cybersecurity", "Mobile Development"],
            4: ["Cloud Computing", "Distributed Systems", "Software Testing",
                "Graduation Project I", "Graduation Project II"],
        },
    },
    "is": {
        "name": "Information Systems",
        "description": (
            "You balance technical skills with business thinking. The IS program equips you "
            "to lead digital transformation and build impactful enterprise solutions like ERP, "
            "BI, and decision support systems."
        ),
        "careers": [
            "Systems Analyst",
            "Business Intelligence Developer",
            "ERP Consultant",
            "IT Manager",
            "Data Analyst",
            "Digital Transformation Lead",
        ],
        "courses": {
            1: ["Mathematics", "Introduction to IS", "Management Principles",
                "Programming Fundamentals"],
            2: ["Database Systems", "Systems Analysis & Design", "Accounting Fundamentals",
                "Statistics", "Web Design"],
            3: ["ERP Systems", "Business Intelligence", "E-Commerce",
                "Project Management", "Data Warehousing"],
            4: ["Digital Transformation", "Decision Support Systems", "IT Governance",
                "Graduation Project I", "Graduation Project II"],
        },
    },
}

# Scoring rules: RULES[question][answer] = {program: points}
RULES = {
    "interest": {
        "mathematics_logic": {"ai": 3},
        "systems_hardware": {"cs": 3},
        "business_management": {"is": 3},
        "all_equal": {"ai": 1, "cs": 1, "is": 1},
    },
    "activity": {
        "training_ai_model": {"ai": 3},
        "building_app": {"cs": 3},
        "designing_biz_system": {"is": 3},
        "not_sure": {},
    },
    "math_feeling": {
        "love_math": {"ai": 3},
        "its_fine": {"cs": 2},
        "applied_math": {"is": 2},
        "not_a_fan": {"is": 1},
    },
    "career_goal": {
        "ai_researcher": {"ai": 3},
        "software_engineer": {"cs": 3},
        "it_manager": {"is": 3},
        "still_figuring": {},
    },
    "project": {
        "ai_learning": {"ai": 3},
        "social_media_platform": {"cs": 3},
        "erp_system": {"is": 3},
        "simple_website": {"cs": 1},
    },
    "coding_feeling": {
        "love_algorithms": {"ai": 3},
        "love_building": {"cs": 3},
        "prefer_tools": {"is": 2},
        "just_starting": {},
    },
    "skill_develop": {
        "pattern_reasoning": {"ai": 3},
        "system_design": {"cs": 3},
        "data_analysis": {"is": 3},
        "all_skills": {"ai": 1, "cs": 1, "is": 1},
    },
    "industry": {
        "healthcare_ai": {"ai": 3},
        "gaming_cybersecurity": {"cs": 3},
        "finance_retail": {"is": 3},
        "no_preference": {},
    },
}
