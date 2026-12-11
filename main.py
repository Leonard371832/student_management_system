
class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self._grades = {}

    # Add a grade for a course
    def add_grade(self, course_code, score):
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise ValueError("Grade must be a number.")

        if score < 0 or score > 100:
            raise ValueError("Grade must be between 0 and 100.")

        self._grades[course_code] = score 

    # Define a method to calculate this student's average grade.
    def get_average(self):

        if not self._grades:
            return 0.0

        return sum(self._grades.values()) / len(self._grades)

    # Define a method to retrieve a grade for a particular course
    def get_grade(self, course_code):

        return self._grades.get(course_code)

    # __repr__ is a special method that controls the object's developer friendly string represenation
    def __repr__(self):

        # Return a formatted string containing the student's details

        return (
            f"ID: {self.student_id} | "

            f"{self.name} | "

            f"GPA Avg: {self.get_average():.1f}%"

        )

    # Define a class called Course
    class Course:

        # Constructor runs automatically when a Course object is created
        # Object self receives course code and course title 

        def __init__(self, course_code, title):

            # Sav the course code in this object
            self.course_code = course_code

            self.title = title

            # Create an empty list to store enrolled Student objects
            self.enrolled_students = []

        # Define a method to enroll a student in this course
        # The student parameter will receive a Student  object 
        def enroll_student(self, student):

            # Check whether the supplied object was created from Student
            # If it is NOT a Student object, reject it. not reverses the result
            if not isinstance(student, Student):

                raise ValueError("Only Student Object can be enrolled.")

            # Check whether this student is already in the enrolled list
            if student in self.enrolled_students:

                raise ValueError("Student is already enrolled in this course.")

            self.enrolled_students.append(student)

        
        # Define a method to calculate the average grade for this course

        def get_class_average(self):

            # Start with an empty list to collect grades for this course
            grades = []

            for student in self.enrolled_students:

                # Ask the current student for their grade in this course
                # self.course_code identifies the current course
                grade = student.get_grade(self.course_code)


                # Checks whether grade has been recorded for this course. None means not.
                if grade is not None:

                    grades.append(grade)

            # If no grades were collected
            if not grades: 

                return 0.0

            # Claculate class average
            return sum(grades) / len(grades)

        # Special method that controls how a Course object is displayed
        def __repr__(self):

            return (

                f"Course: {self.course_code} | "

                f"{self.title} | "

                f"Enrolled Students: {len(self.enrolled_students)}"
                            
            )


# Define the StudentManager class

class StudentManager: 

    # Constructor runs when we create a StudentManager object

    def __init__(self):

        # Create an empty dictionary for storing Student objects
        # Student ID will be the key, and the actual Student object will be the value
        
        self.students = {}

        # Create an empty dictionary for storing Course objects
        # Course code is the key and Course object is the value

        self.courses = {}

    # Define a method to register a new student 

    def add_student(self, student_id, name):

        # If either value becomes empty, reject it
        if not student_id.strip() or not name.strip():

            raise ValueError("Student ID and name cannot be empty.")

        # Checking whether student ID already exists
        
        if student_id in self.students:

            raise ValueError("Student ID already exists.")

        # Create a Student object using the Student Class
        student = Student(student_id, name) 

        
        #Store that object in the students dictionary
        # The student ID is the dictionary key

        self.students[student_id] = student

        # Return the newly created Student object 

        return student  


# Define a method to create a new course 
   
def create_course(self, course_code, title):

     # Check whether the course code or title is empty
     if not course_code.strip() or not title.strip():

        raise ValueError("Course code and title cannot be empty.")

    # Check whether the course code already exists
      
     if course_code in self.courses: 

        raise ValueError("Course code already exists.")

    # Create a Course object using the Course class
        
     course = Course(course_code, title)

    # Store the  Course object in the courses dictionary
    # course code is the key, course the value 
     
     self.courses[course_code] = course

     # Return the newly creaated Course object
     return course

# Define a method to enroll a student in a course

def enroll_sttudent(self, student_id, course_code):

    if student_id not in self.students:

        raise ValueError("Student not found.")

    if course_code not in self.courses:
        raise ValueError("Course not found.")

    # Retrieve actual Student object from the dictionary
    student = self.students[student_id]

    # Retrieve the actual Course object from dictionary
    course = self.courses[course_code]


    # Call the Course object's enroll_student() method

    course.enroll_student(student)

# Define a method to record a student's grade

def record_grade(self, student_id, course_code, score):

    # Confirm that the student exists 
    
    if student_id not in self.students:

        raise ValueError("Student not found.")

    # Confirm the course exists 
    if course_code not in self.courses:

        raise ValueError("Course not found") 

    # Retrieve the Student object from the students dictionary

    student = self.students[student_id]

    # Retrieve the Course object from the courses dictionary

    course = self.courses[course_code]


    if student not in course.enrolled_students:

        raise ValueError("Student is not enrolled in this course.")


    # Call the Student object's add_grade() method
    
    student.add_grade(course_code, score)

# Define a method to find the student with the highest average

def get_highest_performing_student(self):

    # Check whether the students dictionary is empty

    if not self.students: 

        # Return None when  there are no students
        return None

    # max() finds the item with the highest value
    # self.students.values() retrieves all Student objects
     
    # key tells max() what value to use for comparison
    # For each student, calculate their average using get_average()

    # THe student with the highest average is returned

    return max(
        self.students.values(),
        key=lambda student: student.get_average()

    )

# The main() function - interactive CLI is where user interacts with the program
# main() function gives user a menu through which the can access a functionality

def main():  

    # Create one StudentManager object
    
    manager = StudentManager()

    # Create an infinite loop
    # The  menu will keep appearing until the loop is broken 
    while True:

        # \n adds a blank line
        print("\n=====================")

        print(" STUDENT MANAGEMENT SYSTEM")

        print("==========================")

        print("1. Add Student")

        print("2. Create Course")

         
        print("3. Enroll Student in Course")

        
        print("4. Record Student Grade")

        
        print("5. View All Students")

        
        print("6. View All Courses")

    
        print("7. View Course Class Average")

        
        print("8. View Highest-Performing Student")

    
        print("9. Exit")

        print("======================")

        
        choice = input("Enter your choice (1-9): ").strip()

        try:

            
            if choice == "1":

                
                student_id = input("Enter student ID: ").strip()

                name = input("Enter student name: ").strip()

                
                student = manager.add_student(student_id, name)

        
                print("Student added successfully!")

                # Print the Student object
                print(student)

            
            elif choice == "2":

                
                course_code = input("Enter course code: ").strip()

    
                title = input("Enter course title: ").strip()

                # Call create_course() to create and register the course.
                # Save the returned Course object in the course variable.
                course = manager.create_course(course_code, title)

        
                print("Course created successfully!")

                # Display the Course object using its __repr__().
                print(course)

            
            elif choice == "3":

                # Ask which student should be enrolled.
                student_id = input("Enter student ID: ").strip()

                # Ask which course the student should join.
                course_code = input("Enter course code: ").strip()

                # Call StudentManager's enroll_student() method.
                # It looks up both objects and enrolls the student.
                manager.enroll_student(student_id, course_code)

                print("Student enrolled successfully!")

            
            elif choice == "4":

                # Ask for the student's ID.
                student_id = input("Enter student ID: ").strip()

                # Ask for the course code.
                course_code = input("Enter course code: ").strip()

                # Ask for the student's grade.
                # First, save the input as a string.
                score_input = input("Enter student grade: ").strip()

                # Convert the string into a decimal number.                
                score = float(score_input)

                # Send the student ID, course code and score
                # to StudentManager's record_grade() method.
                manager.record_grade(student_id, course_code, score)

                # Display a success message if the grade was saved.
                print("Grade recorded successfully!")

            # Check whether the user selected option 5.
            elif choice == "5":

                # Check whether the students dictionary is empty.
                if not manager.students:

                    # Tell the user that there are no registered students.
                    print("No students have been registered.")

                else:

                    # Display a heading.
                    print("\n--- REGISTERED STUDENTS ---")

                    # .values() retrieves all Student objects
                    # stored in the students dictionary.
                    #
                    # The for loop visits each Student object one at a time.
                    for student in manager.students.values():

                        # Print the current Student object.
                        # Its __repr__() method formats the output.
                        print(student)

            # Check whether the user selected option 6.
            elif choice == "6":

                # Check whether the courses dictionary is empty.
                if not manager.courses:

                    # Tell the user that no courses exist.
                    print("No courses have been created.")

                else:

                    # Display a heading.
                    print("\n--- AVAILABLE COURSES ---")

                    # Retrieve all Course objects from the dictionary.
                    # Loop through them one by one.
                    for course in manager.courses.values():

                        # Print the current Course object.
                        print(course)

            # Check whether the user selected option 7.
            elif choice == "7":

                # Ask the user which course's average they want.
                course_code = input("Enter course code: ").strip()

                # Check whether the supplied course code exists.
                if course_code not in manager.courses:

                    # Display an error message if it doesn't exist.
                    print("Course not found.")

                else:

                    # Retrieve the Course object using its course code.
                    course = manager.courses[course_code]

                    # Display the course title.
                    print(f"\nCourse: {course.title}")

                    # Call the Course object's get_class_average() method.
                    # :.2f formats the average to two decimal places.
                    print(
                        f"Class Average: "
                        f"{course.get_class_average():.2f}%"
                    )

            # Check whether the user selected option 8.
            elif choice == "8":

                # Call the StudentManager method that finds
                # the student with the highest overall average.
                # Save the returned Student object in highest_student.
                highest_student = manager.get_highest_performing_student()

                # Check whether the method returned None.
                # None means there are no registered students.
                if highest_student is None:

                    # Inform the user that no students exist.
                    print("No students have been registered.")

                else:

                    # Display a heading.
                    print("\n--- HIGHEST-PERFORMING STUDENT ---")

                    # Print the highest-performing Student object.
                    print(highest_student)

            # Check whether the user selected option 9.
            elif choice == "9":

                # Display a goodbye message.
                print("Exiting Student Management System. Goodbye!")

                # break immediately terminates the while loop.
                # The program then finishes running main().
                break

            # If the user didn't enter any option from 1 to 9:
            else:

                # Inform the user that the selection is invalid.
                print("Invalid choice. Please select between 1 and 9.")

        
        except ValueError as error:

            # Print the actual error message.
            # str(error) is automatically used when formatting the f-string.
            print(f"Error: {error}")

        # Handle other unexpected exceptions.
        # This is a general fallback for errors not caught above.
        except Exception as error:

            
            print(f"An unexpected error occurred: {error}")


# This is a Python entry-point check.
#
# When this file is executed directly, __name__ equals "__main__".
# Therefore, main() is called and the application starts.
#
# If this file is imported into another Python file,
# main() will NOT automatically run.
if __name__ == "__main__":
    main()



    














    








            



    
         

        















