# Student–Mentor Ratings (OOP Practice)

Small, readable OOP playground that models a learning platform: students study courses, reviewers grade homework, and students rate lecturers. The focus is clean class design, inheritance, and simple rating logic.

**What This Shows**
- Clear class roles: `Student`, `Mentor`, `Lecturer`, `Reviewer`
- Inheritance with role specialization
- Safe rating logic (course checks)
- Human-readable `__str__` output
- Demo script you can run immediately

**Project Structure**
```
StudentMentor Ratings (OOP Practice)/
|- file.py
|- models.py
|- utils.py
|- README.md
```

**Quick Start**
```bash
python file.py
```

**What The Demo Does**
- Creates 2 students, 2 lecturers, 2 reviewers
- Assigns courses and grades
- Prints objects and course averages

**Sample Output (short)**
```text
Name: Spongebob
Surname: Squarepants
Average homework grade: 8.0
Courses in progress: Python
Finished courses: 
----------
Name: Sandy
Surname: Cheeks
Average lecture grade: 10.0
```

**Class Diagram (compact)**
```mermaid
classDiagram
    direction LR
    Mentor <|-- Lecturer
    Mentor <|-- Reviewer
    Student --> Lecturer : rates
    Reviewer --> Student : grades
```

**Notes**
- Learning exercise: clean, readable OOP with minimal boilerplate.
- Keep it simple: modify `models.py`, `utils.py`, or `file.py` as needed.
