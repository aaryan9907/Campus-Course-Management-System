[README.md](https://github.com/user-attachments/files/23295476/README.md)
# 🎓 Campus Course Management System  
**Author:** Aaryan  
**Enrollment No.:** 2502140002  

---

## 📘 Project Overview
The **Campus Course Management System** is a Python-based console application that simulates how universities manage student enrollments, prerequisites, and waitlists for courses.

The program allows students to **add or drop courses**, checks if they meet **prerequisite requirements**, handles **course capacities**, and automatically manages the **waitlist** when seats open up. It also provides detailed **reports** on course enrollment status.

---

## 🔐 Password Protection
Before using the system, the user must enter a valid password to access the application.  
```text
Password: Aaryan9907
```
If the password is incorrect, the program will prompt again until the correct password is entered.

---

## ⚙️ Features
✅ Password-protected system  
✅ Add student to a course (checks prerequisites & capacity)  
✅ Drop student from a course  
✅ Automatic waitlist management  
✅ Generate reports of enrolled and waitlisted students  
✅ Interactive command-line interface  

---

## 🧠 Core Logic

### Data Structures Used
- **Dictionary (`dict`)** for storing course and student data  
- **Set (`set`)** for enrolled students and completed prerequisites  
- **List (`list`)** for waitlists (to preserve order)  

---

### Example Data

```python
courses = {
    'CS101': {'cap': 2, 'prereq': set(), 'enrolled': set(), 'wait': []},
    'CS102': {'cap': 2, 'prereq': {'CS101'}, 'enrolled': set(), 'wait': []}
}

students = {
    'S1': {'done': set()},
    'S2': {'done': {'CS101'}},
    'S3': {'done': {'CS101'}}
}
```

---

## 🧩 Functions

### `add_course(student_id, course_id)`
- Checks if prerequisites are completed.
- Enrolls the student if capacity is available.
- Adds the student to the waitlist if the course is full.

### `drop_course(student_id, course_id)`
- Removes a student from a course.
- Automatically enrolls the next waitlisted student (if any).

### `generate_report()`
- Displays enrolled and waitlisted students for each course.

---

## 🧾 Sample Run

```
Enter the password: Aaryan9907
✅ Access Granted.

------- Campus Course Registration System --------
Commands: ADD <student> <course> | DROP <student> <course> | REPORT | EXIT

Enter command: ADD S1 CS101
✅ Enroll S1 -> CS101 OK (cap left 1)

Enter command: ADD S2 CS102
✅ Enroll S2 -> CS102 OK (cap left 1)

Enter command: ADD S3 CS102
✅ Enroll S3 -> CS102 OK (cap left 0)

Enter command: REPORT
📊 REPORT
CS101: Enrolled={'S1'} | Waitlist=[].
CS102: Enrolled={'S2', 'S3'} | Waitlist=[].

Enter command: EXIT
👋🏻 Goodbye!
```

---

## 📊 Example Output

| Command         | Result                                          |
|-----------------|------------------------------------------------|
| `ADD S1 CS101`  | ✅ Enroll S1 → CS101 OK (cap left 1)           |
| `ADD S2 CS102`  | ✅ Enroll S2 → CS102 OK (cap left 1)           |
| `ADD S3 CS102`  | ✅ Enroll S3 → CS102 OK (cap left 0)           |
| `DROP S2 CS102` | ❎ S2 dropped CS102 → S3 moved from waitlist   |
| `REPORT`        | Shows enrolled & waitlisted students per course |

---

## 🧰 Technologies Used
- **Python 3.x**
- **Data Structures:** Dictionary, Set, List

---

## 🚀 How to Run
1. Save the Python file as `course_management.py`
2. Run the script:
   ```bash
   python course_management.py
   ```
3. Enter the password: `Aaryan9907`
4. Use commands like:
   ```
   ADD S1 CS101
   DROP S1 CS101
   REPORT
   EXIT
   ```

---

## 💡 Future Enhancements
- Save data to a file (persistent storage)
- Add student timetable reports
- Add minimum enrollment checks
- GUI-based interface using Tkinter or PyQt
- Admin & student role separation

---

## 🏁 Conclusion
This project effectively demonstrates the use of **Python data structures and control flow** to build a real-world style course registration system with **prerequisite validation, capacity management, and waitlist logic** — all inside a simple, secure console interface.
