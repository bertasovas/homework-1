def average_students_grade(students, course_title):
    grades = [g for s in students for g in s.grades.get(course_title, [])]
    return sum(grades) / len(grades) if grades else 0

def average_lecturers_grade(lecturers, course_title):
    grades = [g for l in lecturers for g in l.grades.get(course_title, [])]
    return sum(grades) / len(grades) if grades else 0