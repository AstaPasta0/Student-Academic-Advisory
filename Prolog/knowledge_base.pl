% ============================================================
%  MUST Faculty of IT — Student Expert Guide System
%  Knowledge Base (Prolog)
%  AI 303 – Knowledge Representation – Spring 2026
% ============================================================

% ── PROGRAM FACTS ────────────────────────────────────────────

program(ai, 'Artificial Intelligence').
program(cs, 'Computer Science').
program(is, 'Information Systems').

% ── CAREER FACTS ─────────────────────────────────────────────

career(ai, 'AI Engineer').
career(ai, 'Data Scientist').
career(ai, 'Machine Learning Researcher').
career(ai, 'NLP Specialist').
career(ai, 'Computer Vision Engineer').
career(ai, 'Robotics Engineer').

career(cs, 'Software Engineer').
career(cs, 'Backend Developer').
career(cs, 'Network Engineer').
career(cs, 'Cybersecurity Analyst').
career(cs, 'DevOps Engineer').
career(cs, 'Systems Architect').

career(is, 'Systems Analyst').
career(is, 'Business Intelligence Developer').
career(is, 'ERP Consultant').
career(is, 'IT Manager').
career(is, 'Data Analyst').
career(is, 'Digital Transformation Lead').

% ── COURSE FACTS (year, program, course_name, credits) ───────

course(1, ai, 'Mathematics I',              3).
course(1, ai, 'Programming Fundamentals',   3).
course(1, ai, 'Introduction to AI',         3).
course(1, ai, 'Statistics & Probability',   3).
course(1, ai, 'Physics',                    2).

course(2, ai, 'Data Structures',            3).
course(2, ai, 'Algorithms',                 3).
course(2, ai, 'Discrete Mathematics',       3).
course(2, ai, 'Database Systems',           3).
course(2, ai, 'Object-Oriented Programming',3).
course(2, ai, 'Logic & Reasoning',          3).

course(3, ai, 'Machine Learning',           3).
course(3, ai, 'Neural Networks',            3).
course(3, ai, 'Computer Vision',            3).
course(3, ai, 'Natural Language Processing',3).
course(3, ai, 'Knowledge Representation',   3).
course(3, ai, 'Expert Systems',             3).

course(4, ai, 'Deep Learning',              3).
course(4, ai, 'Robotics',                   3).
course(4, ai, 'AI Ethics',                  2).
course(4, ai, 'Graduation Project I',       3).
course(4, ai, 'Graduation Project II',      3).

course(1, cs, 'Mathematics',                3).
course(1, cs, 'Programming I & II',         3).
course(1, cs, 'Computer Architecture',      3).
course(1, cs, 'Digital Logic',              3).

course(2, cs, 'Data Structures',            3).
course(2, cs, 'Object-Oriented Programming',3).
course(2, cs, 'Operating Systems',          3).
course(2, cs, 'Database Systems',           3).
course(2, cs, 'Web Development',            3).

course(3, cs, 'Software Engineering',       3).
course(3, cs, 'Computer Networks',          3).
course(3, cs, 'Algorithms',                 3).
course(3, cs, 'Cybersecurity',              3).
course(3, cs, 'Mobile Development',         3).

course(4, cs, 'Cloud Computing',            3).
course(4, cs, 'Distributed Systems',        3).
course(4, cs, 'Software Testing',           3).
course(4, cs, 'Graduation Project I',       3).
course(4, cs, 'Graduation Project II',      3).

course(1, is, 'Mathematics',                3).
course(1, is, 'Introduction to IS',         3).
course(1, is, 'Management Principles',      3).
course(1, is, 'Programming Fundamentals',   3).

course(2, is, 'Database Systems',           3).
course(2, is, 'Systems Analysis & Design',  3).
course(2, is, 'Accounting Fundamentals',    3).
course(2, is, 'Statistics',                 3).
course(2, is, 'Web Design',                 3).

course(3, is, 'ERP Systems',                3).
course(3, is, 'Business Intelligence',      3).
course(3, is, 'E-Commerce',                 3).
course(3, is, 'Project Management',         3).
course(3, is, 'Data Warehousing',           3).

course(4, is, 'Digital Transformation',     3).
course(4, is, 'Decision Support Systems',   3).
course(4, is, 'IT Governance',              3).
course(4, is, 'Graduation Project I',       3).
course(4, is, 'Graduation Project II',      3).

% ── SCORING RULES (IF-THEN Production Rules) ─────────────────
% score(Attribute, Value, Program, Points)

score(interest, mathematics_logic,      ai, 3).
score(interest, systems_hardware,       cs, 3).
score(interest, business_management,    is, 3).
score(interest, all_equal,              ai, 1).
score(interest, all_equal,              cs, 1).
score(interest, all_equal,              is, 1).

score(activity, training_ai_model,      ai, 3).
score(activity, building_app,           cs, 3).
score(activity, designing_biz_system,   is, 3).
score(activity, not_sure,               ai, 0).

score(math_feeling, love_math,          ai, 3).
score(math_feeling, its_fine,           cs, 2).
score(math_feeling, applied_math,       is, 2).
score(math_feeling, not_a_fan,          is, 1).

score(career_goal, ai_researcher,       ai, 3).
score(career_goal, software_engineer,   cs, 3).
score(career_goal, it_manager,          is, 3).
score(career_goal, still_figuring,      ai, 0).

score(project, chatbot_ai,              ai, 3).
score(project, social_media_platform,   cs, 3).
score(project, erp_system,              is, 3).
score(project, simple_website,          cs, 1).

score(coding_feeling, love_algorithms,  ai, 3).
score(coding_feeling, love_building,    cs, 3).
score(coding_feeling, prefer_tools,     is, 2).
score(coding_feeling, just_starting,    ai, 0).

score(skill_develop, pattern_reasoning, ai, 3).
score(skill_develop, system_design,     cs, 3).
score(skill_develop, data_analysis,     is, 3).
score(skill_develop, all_skills,        ai, 1).
score(skill_develop, all_skills,        cs, 1).
score(skill_develop, all_skills,        is, 1).

score(industry, healthcare_ai,          ai, 3).
score(industry, gaming_cybersecurity,   cs, 3).
score(industry, finance_retail,         is, 3).
score(industry, no_preference,          ai, 0).

% ── INFERENCE RULES ──────────────────────────────────────────

% Compute total score for a program given list of answers
% answers = list of (Attribute, Value) pairs

compute_score([], _Program, 0).
compute_score([(Attr, Val) | Rest], Program, Total) :-
    ( score(Attr, Val, Program, Pts) -> Points = Pts ; Points = 0 ),
    compute_score(Rest, Program, SubTotal),
    Total is SubTotal + Points.

% Find best program given answers
recommend(Answers, BestProgram, BestScore, ScoreAI, ScoreCS, ScoreIS) :-
    compute_score(Answers, ai, ScoreAI),
    compute_score(Answers, cs, ScoreCS),
    compute_score(Answers, is, ScoreIS),
    max_program(ScoreAI, ScoreCS, ScoreIS, BestProgram, BestScore).

max_program(AI, CS, IS, BestProg, BestScore) :-
    (   AI >= CS, AI >= IS
    ->  BestProg = ai, BestScore = AI
    ;   CS >= AI, CS >= IS
    ->  BestProg = cs, BestScore = CS
    ;   BestProg = is, BestScore = IS
    ).

% ── QUERY HELPERS ─────────────────────────────────────────────

% Get all courses for a program in a given year
courses_for(Program, Year, Courses) :-
    findall(C, course(Year, Program, C, _), Courses).

% Get all careers for a program
careers_for(Program, Careers) :-
    findall(C, career(Program, C), Careers).

% Get program full name
program_name(Code, Name) :-
    program(Code, Name).
