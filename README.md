# StudyMate – Student Personal Diary and Academic Task Management System

**Course:** Computational Thinking and Programming (`2026CSAE100`)  
**Institution:** Bennett University – School of Computer Science Engineering and Technology  
**Academic Session:** 2026–27 | **Batch / Section:** B79 / B80 / S40  

---

## 📌 Project Overview
**StudyMate** is a command-line personal diary and academic task management system built in Python. It helps college students record daily study reflections, organize assignments and projects with deadlines and priorities, receive automated urgency reminders, and track their overall academic completion rate—all stored offline in lightweight plain-text files.

---

## ✨ Key Features
1. **Personal Diary Module**
   - Add multi-line daily diary entries with automatic date stamping (`DD-MM-YYYY`).
   - View all saved entries in a clean, formatted layout.
   - Search diary entries by keyword (case-insensitive across titles and bodies).
2. **Academic Task & Deadline Manager**
   - Add assignments, projects, practicals, quizzes, and exams with subjects, categories, priorities (`Low`, `Medium`, `High`), and validated deadlines.
   - Automatically calculate remaining days and classify urgency (`Overdue`, `Due today`, `Due soon`, `Upcoming`, `Completed`).
   - View tasks sorted chronologically by deadline and filter urgent reminders ($\le 3$ days).
   - Mark pending tasks as completed with duplicate-completion protection.
3. **Activity Summary & Analytics**
   - Displays total, completed, pending, and overdue tasks, completion percentage, unique subjects tracked, and total diary entries.
4. **Input Validation & Persistent Storage**
   - Validates non-empty strings, calendar dates (`DD-MM-YYYY`), and bounded menu selections (`1–9`).
   - Automatically initializes and updates `diary.txt` and `tasks.txt` using `|`-delimited records and newline escaping.

---

## 📂 Repository Structure
```text
StudyMate/
├── studymate.py                                           # Main Python source code (19 modular functions)
├── diary.txt                                              # Persistent plain-text storage for diary entries
├── tasks.txt                                              # Persistent plain-text storage for academic tasks
├── StudyMate_Milestone2_Project_Report_with_Screenshots.docx  # Complete Milestone 2 report (EL Activities 3–7 & outputs)
├── .gitignore                                             # Excludes Python cache and temporary OS files
└── README.md                                              # Project documentation and setup guide
```

---

## 🚀 How to Run the Project
1. **Prerequisites:** Ensure **Python 3.x** is installed on your system (uses only Python standard libraries: `os` and `datetime`).
2. **Clone or Download:** Download the repository files into a single folder on your computer.
3. **Run the Application:** Open a terminal/command prompt inside that folder and run:
   ```bash
   python studymate.py
   ```
4. **Navigate the Menu:** Enter a number from `1` to `9` to use the Diary, Task Manager, Reminders, or Summary modules.

---

## 👥 Team Members & Contributions

| Student Name | Enrollment No. | Assigned Module & Key Contributions |
| :--- | :--- | :--- |
| **Karan Gupta** (Team Leader) | `S26CSEU2888` | **Diary Module** (`add_diary_entry`, `view_diary_entries`, `search_diary_entries`), Milestone 2 report compilation, EL Activities 3–7 integration, and test cases. |
| **Manavkumar Mayurbhai Vachhani** | `S26CSEU2877` | **Summary Module & Main Menu** (`activity_summary`, `display_menu`, `main`), program flowcharts, and Activity 5 decision trees. |
| **Aditya Kushwaha** | `S26CSEU2884` | **Input Validation Module** (`non_empty`, `read_date`, `read_choice`, `select_option`) and Activity 3 problem decomposition mapping. |
| **Abhay Dhariwal** | `S26CSEU2872` | **File Handling Module** (`create_file_if_missing`, `load_rows`, `save_rows`, `clean_field`, `next_id`), initial project concept, and Activity 4 card sorting. |
| **Anumula Charantej** | `S26CSEU2886` | **Task Module** (`add_task`, `days_remaining`, `deadline_status`, `view_tasks`, `show_reminders`, `mark_completed`), Activity 6 CRC cards, and Activity 7 analytics. |

---

## 📄 License & Academic Declaration
Submitted as part of the **2026CSAE100 (Computational Thinking and Programming)** Milestone 2 evaluation at Bennett University.
