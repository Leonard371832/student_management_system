Scenario: 
Your university's registrar office is moving away from messy spreadsheets and needs a lightweight, command-line Student Management System built in Python. Your task is to design and implement this system using Object-Oriented Programming (OOP) principles so that student records, course enrollments, and grade calculations are clean, modular, and protected against invalid data.
Core Requirements
You must design and implement three interacting classes:
Student Class
Store a unique student_id (string), name (string), and a private dictionary _grades mapping course codes to numeric scores.
Implement add_grade(course_code, score) with validation so scores below 0 or above 100 raise a ValueError.
Implement get_average() to return the student's mean score across all courses (return 0.0 if no grades exist).
Implement __repr__() to return a formatted summary (e.g., "ID: S101 | Alice Kimani | GPA Avg: 84.5%").
Course Class
Store course_code (string), title (string), and a list of enrolled_students (storing Student objects, not just names).
Implement enroll_student(student) to add a Student instance to the course, preventing duplicate enrollments.
Implement get_class_average() to compute the average grade of all enrolled students for that specific course.
StudentManager Class
Manage collections of Student and Course objects (using dictionaries keyed by ID/code for fast lookup).
Implement methods to add a new student, create a new course, enroll a student in a course, record a grade, and retrieve the highest-performing student overall.
Interactive CLI Interface
Provide a text-based menu loop allowing a user to interact with StudentManager to perform all operations above and exit cleanly.

