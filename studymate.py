import os
from datetime import date, datetime

DIARY_FILE = "diary.txt"
TASK_FILE = "tasks.txt"

CATEGORIES = ["Assignment", "Project", "Practical", "Quiz", "Exam", "Other"]
PRIORITIES = ["Low", "Medium", "High"]
DATE_FORMAT = "%d-%m-%Y"
SEP = "|"


# ---------- FILE HANDLING ----------


def create_file_if_missing(filename):
    if not os.path.exists(filename):
        try:
            with open(filename, "w", encoding="utf-8") as file:
                pass
        except OSError as error:
            print(f"Could not create {filename}: {error}")


def load_rows(filename, expected_fields):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            rows = []
            for raw_line in file:
                line = raw_line.rstrip("\r\n")
                if len(line.strip()) == 0:
                    continue
                parts = line.split(SEP)
                if len(parts) == expected_fields:
                    rows.append(parts)
            return rows
    except FileNotFoundError:
        return []
    except OSError as error:
        print(f"Could not read {filename}: {error}")
        return []


def save_rows(filename, rows):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for row in rows:
                file.write(SEP.join(row) + "\n")
    except OSError as error:
        print(f"Could not save {filename}: {error}")


def clean_field(text):
    return text.replace(SEP, "/").replace("\n", "\\n")


def next_id(rows):
    ids = [int(row[0]) for row in rows if len(row) > 0 and row[0].isdigit()]
    return max(ids, default=0) + 1


# ---------- INPUT VALIDATION ----------


def non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def read_date(prompt):
    while True:
        value = input(prompt).strip()
        try:
            parsed_date = datetime.strptime(value, DATE_FORMAT).date()
            return parsed_date.strftime(DATE_FORMAT)
        except ValueError:
            print("Invalid date. Use DD-MM-YYYY (example: 05-12-2026).")


def read_choice(prompt, minimum, maximum):
    while True:
        value = input(prompt).strip()
        if value.isdigit() and minimum <= int(value) <= maximum:
            return int(value)
        print(f"Enter a number from {minimum} to {maximum}.")


def select_option(heading, prompt, options):
    print(f"\n{heading}:")
    for index, option in enumerate(options, 1):
        print(f"{index}. {option}")
    choice = read_choice(prompt, 1, len(options))
    return options[choice - 1]


# ---------- DIARY MODULE ----------


def add_diary_entry():
    entries = load_rows(DIARY_FILE, 4)
    print("\n--- ADD DIARY ENTRY ---")
    title = clean_field(non_empty("Entry title: "))
    print("Write your entry. Press Enter on an empty line to finish:")

    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    content = "\n".join(lines)
    if not content.strip():
        print("Empty entry was not saved.")
        return

    entry_id = str(next_id(entries))
    entry_date = date.today().strftime(DATE_FORMAT)
    stored_content = clean_field(content)

    entries.append([entry_id, entry_date, title, stored_content])
    save_rows(DIARY_FILE, entries)
    print("Diary entry saved successfully.")


def view_diary_entries():
    entries = load_rows(DIARY_FILE, 4)
    print("\n--- DIARY ENTRIES ---")
    if not entries:
        print("No diary entries found.")
        return

    for entry in entries:
        entry_id, entry_date, title, stored_content = entry
        content = stored_content.replace("\\n", "\n")
        print(f"\nID: {entry_id} | Date: {entry_date}")
        print("Title:", title)
        print(content)
        print("-" * 40)


def search_diary_entries():
    entries = load_rows(DIARY_FILE, 4)
    if not entries:
        print("No diary entries available.")
        return

    keyword = non_empty("Enter a word or phrase to search: ").lower()
    found = []

    for entry in entries:
        entry_id, entry_date, title, stored_content = entry
        content = stored_content.replace("\\n", "\n")
        if keyword in title.lower() or keyword in content.lower():
            found.append([entry_id, entry_date, title, content])

    if not found:
        print("No matching entries found.")
        return

    for entry_id, entry_date, title, content in found:
        print(f"\nID: {entry_id} | {entry_date} | {title}")
        print(content)


# ---------- TASK MODULE ----------


def add_task():
    tasks = load_rows(TASK_FILE, 8)
    print("\n--- ADD ASSIGNMENT / PROJECT ---")
    title = clean_field(non_empty("Task name: "))
    subject = clean_field(non_empty("Subject: "))
    category = select_option(
        "Categories", "Choose category (1-6): ", CATEGORIES)
    deadline = read_date("Deadline (DD-MM-YYYY): ")
    priority = select_option(
        "Priorities", "Choose priority (1-3): ", PRIORITIES)

    task_id = str(next_id(tasks))
    created_on = date.today().strftime(DATE_FORMAT)

    tasks.append([
        task_id,
        title,
        category,
        subject,
        deadline,
        priority,
        "Pending",
        created_on,
    ])
    save_rows(TASK_FILE, tasks)
    print("Task added successfully.")


def days_remaining(deadline_str):
    due_date = datetime.strptime(deadline_str, DATE_FORMAT).date()
    return (due_date - date.today()).days


def deadline_status(status, deadline_str):
    if status == "Completed":
        return "Completed"

    days = days_remaining(deadline_str)
    if days < 0:
        return f"Overdue by {abs(days)} day(s)"
    if days == 0:
        return "Due today"
    if days <= 3:
        return f"Due soon ({days} day(s) left)"
    return f"Upcoming ({days} day(s) left)"


def view_tasks():
    tasks = load_rows(TASK_FILE, 8)
    print("\n--- ALL TASKS ---")
    if not tasks:
        print("No tasks found.")
        return

    tasks.sort(key=lambda task: datetime.strptime(task[4], DATE_FORMAT))
    for task in tasks:
        task_id, title, category, subject, deadline, priority, status, _ = task
        print(f"\nID: {task_id} | {title}")
        print(f"Category: {category} | Subject: {subject}")
        print(f"Deadline: {deadline} | Priority: {priority}")
        print(
            f"Status: {status} | Analysis: {deadline_status(status, deadline)}")
        print("-" * 40)


def show_reminders():
    tasks = load_rows(TASK_FILE, 8)
    urgent = [
        task
        for task in tasks
        if task[6] == "Pending" and days_remaining(task[4]) <= 3
    ]
    urgent.sort(key=lambda task: datetime.strptime(task[4], DATE_FORMAT))

    print("\n--- DEADLINE REMINDERS ---")
    if not urgent:
        print("No urgent reminders. You are up to date!")
        return

    for task in urgent:
        _, title, _, subject, deadline, priority, status, _ = task
        print(f"\n[{priority.upper()}] {title} ({subject})")
        print("Deadline:", deadline)
        print("Reminder:", deadline_status(status, deadline))


def mark_completed():
    tasks = load_rows(TASK_FILE, 8)
    if not tasks:
        print("No tasks available.")
        return

    print("\n--- MARK TASK COMPLETED ---")
    for task in tasks:
        print(f"{task[0]}. {task[1]} - {task[6]}")

    task_id = input("Enter task ID: ").strip()
    for task in tasks:
        if task[0] == task_id:
            if task[6] == "Completed":
                print("This task is already completed.")
            else:
                task[6] = "Completed"
                save_rows(TASK_FILE, tasks)
                print("Task marked as completed.")
            return
    print("Task ID not found.")


# ---------- SUMMARY MODULE ----------


def activity_summary():
    tasks = load_rows(TASK_FILE, 8)
    diary = load_rows(DIARY_FILE, 4)

    total = len(tasks)
    completed = 0
    pending = 0
    overdue = 0

    for task in tasks:
        deadline = task[4]
        status = task[6]
        if status == "Completed":
            completed += 1
        else:
            pending += 1
            if days_remaining(deadline) < 0:
                overdue += 1

    rate = completed / total * 100 if total else 0
    subjects = {task[3] for task in tasks}

    print("\n========== STUDYMATE SUMMARY ==========")
    print("Total tasks      :", total)
    print("Completed tasks  :", completed)
    print("Pending tasks    :", pending)
    print("Overdue tasks    :", overdue)
    print(f"Completion rate  : {rate:.1f}%")
    print("Subjects tracked :", len(subjects))
    print("Diary entries    :", len(diary))
    print("=======================================")


# ---------- MAIN MENU ----------


def display_menu():
    print("\n" + "=" * 45)
    print("       STUDYMATE - STUDENT ORGANIZER")
    print("=" * 45)
    print("1. Add Diary Entry")
    print("2. View Diary Entries")
    print("3. Search Diary Entries")
    print("4. Add Assignment / Project")
    print("5. View All Tasks")
    print("6. Check Deadline Reminders")
    print("7. Mark Task as Completed")
    print("8. View Activity Summary")
    print("9. Exit")
    print("=" * 45)


def main():
    create_file_if_missing(DIARY_FILE)
    create_file_if_missing(TASK_FILE)
    print("Welcome to StudyMate!")
    print("Your data will be saved automatically in text files.")

    while True:
        display_menu()
        choice = read_choice("Enter your choice: ", 1, 9)

        if choice == 1:
            add_diary_entry()
        elif choice == 2:
            view_diary_entries()
        elif choice == 3:
            search_diary_entries()
        elif choice == 4:
            add_task()
        elif choice == 5:
            view_tasks()
        elif choice == 6:
            show_reminders()
        elif choice == 7:
            mark_completed()
        elif choice == 8:
            activity_summary()
        elif choice == 9:
            print("Thank you for using StudyMate. Goodbye!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped. Previously saved data remains safe.")
