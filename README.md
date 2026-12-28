# Student Marks Manager

## Project Description

Student Marks Manager is a Python-based application that helps manage student academic records. It allows users to add, view, search, update, and delete student information.

The application uses JSON file handling to store student records permanently, even after the program is closed.

## Features

- Add new student records.
- Display all student records.
- Search students using roll number.
- Update student marks.
- Delete student records.
- Calculate total marks and percentage.
- Automatically calculate grades.
- Display pass or fail status.
- Validate student names, roll numbers, and marks.
- Store records permanently using JSON.
- Handle file errors and corrupted JSON data.
- Create a backup of existing student records.

## Technologies Used

- Python
- JSON
- File Handling
- Exception Handling

## Subjects and Marks

- Five subjects per student.
- Each subject carries 100 marks.
- Maximum total: 500 marks.
- Passing percentage: 40%.

## Grade System

| Percentage | Grade |
| ---------- | ----- |
| 90–100     | S     |
| 80–89      | A     |
| 70–79      | B     |
| 60–69      | C     |
| 50–59      | D     |
| 40–49      | E     |
| Below 40   | Fail  |

## Project Structure

```text
Student-Marks-Manager/
│
├── main.py
├── students.json
├── students_backup.json
├── README.md
```

## How to Run the Project

1. Install Python on your computer.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python main.py
```

## Python Concepts Used

- Functions
- Lists and Dictionaries
- Conditional Statements
- Loops
- File Handling
- JSON
- Exception Handling
- Input Validation
- CRUD Operations

## Future Improvements

- Integrate MySQL database.
- Develop a graphical user interface.
- Add student login functionality.
- Generate student report cards.

## Author

**B.Tech CSE (AI & ML) Student**

## Project Type

Python  Project
