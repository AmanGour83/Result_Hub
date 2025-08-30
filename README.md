# Student Performance Tracker

A web application for tracking student performance, grades, and generating class reports. Built with Flask and SQLite, this app provides an easy-to-use interface for teachers and administrators.

## Features

- Add new students with roll numbers and names
- Record grades for students in various subjects
- View individual student details and grades
- Generate class-wide reports with averages
- Identify subject toppers
- Export all student and grade data as CSV for backup
- Modern glassmorphism UI

## Screenshots

*(Add screenshots of your app here if available)*

## Installation

1. **Clone the repository:**
   ```sh
   git clone https://github.com/yourusername/student_performance_tracker.git
   cd student_performance_tracker
   ```

2. **Create a virtual environment (optional but recommended):**
   ```sh
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```sh
   python app.py
   ```

5. **Open your browser and go to:**
   ```
   http://127.0.0.1:5000/
   ```

## Project Structure

```
student_performance_tracker/
│
├── app.py                # Main Flask application
├── student_tracker.py    # Database and logic for students/grades
├── requirements.txt      # Python dependencies
├── students.db           # SQLite database file (auto-created)
├── static/
│   └── styles.css        # Custom CSS styles
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── add_student.html
│   ├── add_grade.html
│   ├── view_student.html
│   └── class_report.html
└── README.md             # Project documentation
```

## Usage

- **Add Student:** Enter roll number and name to add a new student.
- **Add Grade:** Select a student, subject, and grade to record performance.
- **View Student:** See all grades and average for a student.
- **Class Report:** View all students, their grades, and averages.
- **Topper:** See the highest scorer in a subject.
- **Backup:** Download all data as a CSV file.

## Technologies Used

- Python 3
- Flask
- SQLite
- HTML/CSS (Bootstrap + custom styles)

## Note:
Futhure Update of project is on the way stay tuned
