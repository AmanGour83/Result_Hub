# student_tracker.py
import sqlite3
from typing import Dict, List, Optional, Tuple

DB_FILE = "students.db"

class Student:
    def __init__(self, roll: int, name: str):
        self.roll = int(roll)
        self.name = name
        self.grades: Dict[str, int] = {}

    def add_grade(self, subject: str, grade: int):
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100.")
        self.grades[subject] = int(grade)

    def average(self) -> float:
        if not self.grades:
            return 0.0
        return sum(self.grades.values()) / len(self.grades)

    def to_dict(self):
        return {"roll": self.roll, "name": self.name, "grades": self.grades, "average": self.average()}


class StudentTracker:
    def __init__(self, db_file: str = DB_FILE):
        self.db_file = db_file
        self._init_db()

    def _connect(self):
        return sqlite3.connect(self.db_file)

    def _init_db(self):
        con = self._connect()
        cur = con.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            roll INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        );
        """)
        cur.execute("""
        CREATE TABLE IF NOT EXISTS grades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll INTEGER,
            subject TEXT,
            grade INTEGER,
            FOREIGN KEY(roll) REFERENCES students(roll)
        );
        """)
        con.commit()
        con.close()

    # Student operations
    def add_student(self, roll: int, name: str) -> Tuple[bool, str]:
        con = self._connect()
        cur = con.cursor()
        try:
            cur.execute("INSERT INTO students (roll, name) VALUES (?, ?)", (int(roll), name))
            con.commit()
            return True, "Student added successfully."
        except sqlite3.IntegrityError:
            return False, "Roll number already exists."
        finally:
            con.close()

    def get_all_students(self) -> List[Dict]:
        con = self._connect()
        cur = con.cursor()
        cur.execute("SELECT roll, name FROM students ORDER BY roll")
        rows = cur.fetchall()
        students = [{"roll": r[0], "name": r[1]} for r in rows]
        con.close()
        return students

    def get_student(self, roll: int) -> Optional[Student]:
        con = self._connect()
        cur = con.cursor()
        cur.execute("SELECT name FROM students WHERE roll=?", (int(roll),))
        row = cur.fetchone()
        if not row:
            con.close()
            return None
        student = Student(roll=int(roll), name=row[0])
        cur.execute("SELECT subject, grade FROM grades WHERE roll=?", (int(roll),))
        for subj, grd in cur.fetchall():
            student.grades[subj] = int(grd)
        con.close()
        return student

    def add_grade(self, roll: int, subject: str, grade: int) -> Tuple[bool, str]:
        if grade < 0 or grade > 100:
            return False, "Grade must be between 0 and 100."
        con = self._connect()
        cur = con.cursor()
        cur.execute("SELECT 1 FROM students WHERE roll=?", (int(roll),))
        if cur.fetchone() is None:
            con.close()
            return False, "Student not found."

        # If subject for roll already exists, update; else insert
        cur.execute("SELECT id FROM grades WHERE roll=? AND subject=?", (int(roll), subject))
        row = cur.fetchone()
        if row:
            cur.execute("UPDATE grades SET grade=? WHERE id=?", (int(grade), row[0]))
        else:
            cur.execute("INSERT INTO grades (roll, subject, grade) VALUES (?, ?, ?)", (int(roll), subject, int(grade)))
        con.commit()
        con.close()
        return True, "Grade recorded."

    # Reports
    def student_average(self, roll: int) -> Optional[float]:
        s = self.get_student(roll)
        return None if s is None else s.average()

    def class_report(self) -> List[Dict]:
        """Return list of students with grades and average"""
        students = self.get_all_students()
        report = []
        for s in students:
            st = self.get_student(s["roll"])
            report.append(st.to_dict() if st else {"roll": s["roll"], "name": s["name"], "grades": {}, "average": 0.0})
        return report

    def subject_topper(self, subject: str) -> Optional[Dict]:
        con = self._connect()
        cur = con.cursor()
        cur.execute("""
            SELECT s.roll, s.name, g.grade
            FROM grades g JOIN students s ON s.roll = g.roll
            WHERE g.subject = ?
            ORDER BY g.grade DESC LIMIT 1
        """, (subject,))
        row = cur.fetchone()
        con.close()
        if row:
            return {"roll": row[0], "name": row[1], "grade": row[2]}
        return None

    def subject_average(self, subject: str) -> float:
        con = self._connect()
        cur = con.cursor()
        cur.execute("SELECT AVG(grade) FROM grades WHERE subject=?", (subject,))
        row = cur.fetchone()
        con.close()
        return float(row[0]) if row and row[0] is not None else 0.0

    def available_subjects(self) -> List[str]:
        con = self._connect()
        cur = con.cursor()
        cur.execute("SELECT DISTINCT subject FROM grades")
        rows = cur.fetchall()
        con.close()
        return [r[0] for r in rows]
