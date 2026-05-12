from functools import total_ordering

@total_ordering
class Student:
    def __init__(self, name, surname, gender):
        self.name, self.surname, self.gender = name, surname, gender
        self.finished_courses, self.courses_in_progress, self.grades  = [], [], {}

    def __lt__(self, other):
        if not isinstance(other, Student): return NotImplemented
        return self.average_rating() < other.average_rating()

    def __eq__(self, other):
        if not isinstance(other, Student): return NotImplemented
        return self.average_rating() == other.average_rating()

    def __str__(self):
        try: avg = self.average_rating()
        except ValueError: avg = 'Student has no grades'
        courses_in_progress = ", ".join(self.courses_in_progress)
        if not courses_in_progress:
            courses_in_progress = "Student has no courses in progress"
        finished_courses = ", ".join(self.finished_courses)
        if not finished_courses:
            finished_courses = "Student has no finished courses"
        return f'Name: {self.name}\
        \nSurname: {self.surname} \
        \nAverage homework grade: {avg}\
        \nCourses in progress: {courses_in_progress}\
        \nFinished courses: {finished_courses}'

    def enroll(self, course_name):
        self.courses_in_progress.append(course_name)

    def finish(self, course_name):
        if course_name not in self.courses_in_progress:
            raise ValueError(f"Course '{course_name}' is not in progress")
        self.finished_courses.append(course_name)
        self.courses_in_progress.remove(course_name)

    def average_rating(self):
        if not self.grades: raise ValueError('Student has no grades')
        list_grades = [grade for course in self.grades.values() for grade in course]
        return sum(list_grades) / len(list_grades)

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            raise ValueError("Error: Cannot rate lecturer")
        if course not in lecturer.courses_attached or course not in self.courses_in_progress:
            raise ValueError("Error: Cannot rate lecturer")
        if not (1 <= grade <= 10):
            raise ValueError("Grade must be between 1 and 10")
        lecturer.grades.setdefault(course, []).append(grade)
        return "Grade added"


class Mentor:
    def __init__(self, name, surname):
        self.name, self.surname = name, surname
        self.courses_attached = []

    def attach(self, course):
        self.courses_attached.append(course)

@total_ordering
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
  
    def __lt__(self, other):
        if not isinstance(other, Lecturer): return NotImplemented
        return self.average_rating() < other.average_rating()

    def __eq__(self, other):
        if not isinstance(other, Lecturer): return NotImplemented
        return self.average_rating() == other.average_rating()

    def __str__(self):
        try: avg = self.average_rating()
        except ValueError: avg = 'Lecturer has no grades'
        return f'Name: {self.name}\nSurname: {self.surname}\
        \nAverage lecture grade: {avg}'

    def average_rating(self):
        if not self.grades: raise ValueError('Lecturer has no grades')
        list_grades = [grade for course in self.grades.values() for grade in course]
        return sum(list_grades) / len(list_grades)

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):
        return f'Name: {self.name}\nSurname: {self.surname}'
    
    def rate_student(self, student, course, grade):
        if not isinstance(student, Student):
            raise ValueError("Error: Cannot rate student")
        if course not in self.courses_attached or course not in student.courses_in_progress:
            raise ValueError("Error: Cannot rate student")
        if not (1 <= grade <= 10):
            raise ValueError("Grade must be between 1 and 10")
        student.grades.setdefault(course, []).append(grade)
        return "Grade added"

