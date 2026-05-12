from models import Lecturer, Reviewer, Student
from utils import average_lecturers_grade, average_students_grade

def main():
    # Create some instances
    student = Student("Spongebob", "Squarepants", "male")
    student2 = Student("Patrick", "Star", "male")
    student3 = Student("Rick", "Sanchez", "male")
    student4 = Student("Mr", "Krabs", "male")

    lecturer = Lecturer("Sandy", "Cheeks")
    lecturer2 = Lecturer("Squidward", "Tentacles")

    reviewer = Reviewer("Morty", "Smith")
    reviewer2 = Reviewer("Summer", "Smith")

    # Enroll and attach
    student.enroll("Python"), student2.enroll("Git")
    student3.enroll("Python"), student4.enroll("Git")

    reviewer.attach("Python"), reviewer2.attach("Git")
    lecturer.attach("Python"), lecturer2.attach("Git")

    # Rate
    student.rate_lecture(lecturer, "Python", 10)
    student2.rate_lecture(lecturer2, "Git", 9)
    student3.rate_lecture(lecturer, "Python", 7)
    student4.rate_lecture(lecturer2, "Git", 6)

    reviewer.rate_student(student, "Python", 8)
    reviewer2.rate_student(student2, "Git", 7)
    reviewer.rate_student(student3, "Python", 6)
    reviewer2.rate_student(student4, "Git", 5)

    # Finish
    student.finish("Python"), student2.finish("Git")
    student3.finish("Python"), student4.finish("Git")

    # __str__
    print(student, student2, student3, student4, sep=f"\n{'-' * 30}\n")
    print(lecturer, lecturer2, sep=f"\n{'-' * 30}\n")
    print(reviewer, reviewer2, sep=f"\n{'-' * 30}\n", end=f"\n{'-' * 30}\n")

    # Calculate average grades
    print(f"Average homework grade for Python:"
          f"{average_students_grade([student, student2, student3, student4], 'Python')}")
    print(f"Average lecture grade for Python:"
          f"{average_lecturers_grade([lecturer, lecturer2], 'Python')}")
    print(f"Average lecture grade for Git:"
          f"{average_lecturers_grade([lecturer, lecturer2], 'Git')}")
    print(f"Average homework grade for Git:"
          f"{average_students_grade([student, student2, student3, student4], 'Git')}", end=f"\n{'-' * 30}\n")

    # Compare
    print(f"Compare students:"
          f"{student > student2, student3 == student4, student4 != student2, student <= student3}")
    print(f"Compare lecturers:"
          f"{lecturer > lecturer2, lecturer == lecturer2, lecturer != lecturer2, lecturer <= lecturer2}")
    
    try: print(student > lecturer)
    except TypeError as e: print("Error compare:", e)

if __name__ == "__main__":
    main()