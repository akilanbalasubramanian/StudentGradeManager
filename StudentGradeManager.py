import csv

def get_StudentGrade(mark: float) -> str:
    """Return the letter grade for a valid mark between 0 and 100."""
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"

def StudentRollNumber(students: list[dict]) -> str:
    """Prompt for a non-empty, unique roll number."""
    existing_rolls = {entry["roll"].lower() for entry in students}
    while True:
        roll = input("Enter roll number: ").strip()
        if not roll:
            print("Invalid input: roll number cannot be empty. Please try again.")
            continue
        if roll.lower() in existing_rolls:
            print(f"Invalid input: roll number '{roll}' already exists. Please enter a unique roll number.")
            continue
        return roll


def StudentName() -> str:
    """Prompt for a non-empty student name."""
    while True:
        name = input("Enter student name: ").strip()
        if name:
            return name
        print("Invalid input: name cannot be empty. Please try again.")


def StudentMark() -> float:
    """Prompt for a numeric mark in the range 0 to 100."""
    while True:
        raw = input("Enter mark (0-100): ").strip()
        if not raw:
            print("Invalid input: mark cannot be empty. Please enter a number between 0 and 100.")
            continue
        try:
            mark = float(raw)
        except ValueError:
            print(f"Invalid input: '{raw}' is not a valid number. Please try again.")
            continue

        if mark < 0 or mark > 100:
            print(f"Invalid input: {mark:g} is out of range. Mark must be between 0 and 100.")
            continue

        return mark


def format_number(value: float) -> str:
    """Format whole numbers without decimals and fractional numbers cleanly."""
    return str(int(value)) if value.is_integer() else f"{value:.1f}"


def add_StudentDetails(students: list[dict]) -> None:
    """Collect and store a validated student record."""
    roll = StudentRollNumber(students)
    name = StudentName()
    mark = StudentMark()
    students.append({"roll": roll, "name": name, "mark": mark})
    print(f"Added [{roll}] {name} with mark {format_number(mark)} (Grade {get_StudentGrade(mark)}).")


def show_results(students: list[dict]) -> None:
    """Display the aligned grade table and class statistics."""
    if not students:
        print("\nNo students recorded yet. Choose 'add' first.\n")
        return

    rows = []
    marks = []
    for entry in students:
        mark = entry["mark"]
        grade = get_StudentGrade(mark)
        rows.append((entry["roll"], entry["name"], format_number(mark), grade))
        marks.append(mark)
        
    roll_width = max(len("Roll No"), *(len(r[0]) for r in rows))
    name_width = max(len("Name"), *(len(r[1]) for r in rows))
    mark_width = max(len("Mark"), *(len(r[2]) for r in rows))
    grade_width = max(len("Grade"), *(len(r[3]) for r in rows))

    separator = "-" * (roll_width + name_width + mark_width + grade_width + 6)
    print()
    print(f"{'Roll No':<{roll_width}}  {'Name':<{name_width}}  {'Mark':>{mark_width}}  {'Grade':^{grade_width}}")
    print(separator)
    for roll, name, mark_str, grade in rows:
        print(f"{roll:<{roll_width}}  {name:<{name_width}}  {mark_str:>{mark_width}}  {grade:^{grade_width}}")

    avg_mark = sum(marks) / len(marks)
    high_mark = max(marks)
    low_mark = min(marks)

    print()
    print(f"Average: {avg_mark:.1f}")
    print(f"Highest: {format_number(high_mark)} Lowest: {format_number(low_mark)}\n")
    
def export_to_notepad(students: list[dict], filename: str = "grades.txt") -> None:
    """Save the formatted grade table and summary stats to a text file."""
    if not students:
        print("\nNo students to export. Add students first.\n")
        return

    rows = []
    marks = []
    for entry in students:
        mark = entry["mark"]
        rows.append((entry["roll"], entry["name"], format_number(mark), get_StudentGrade(mark)))
        marks.append(mark)

    roll_w = max(len("Roll No"), *(len(r[0]) for r in rows))
    name_w = max(len("Name"), *(len(r[1]) for r in rows))
    mark_w = max(len("Mark"), *(len(r[2]) for r in rows))
    grade_w = max(len("Grade"), *(len(r[3]) for r in rows))

    lines = [
        f"{'Roll No':<{roll_w}}  {'Name':<{name_w}}  {'Mark':>{mark_w}}  {'Grade':^{grade_w}}",
        "-" * (roll_w + name_w + mark_w + grade_w + 6),
    ]
    for roll, name, mark_str, grade in rows:
        lines.append(f"{roll:<{roll_w}}  {name:<{name_w}}  {mark_str:>{mark_w}}  {grade:^{grade_w}}")

    lines.extend([
        "",
        f"Average: {sum(marks) / len(marks):.1f}",
        f"Highest: {format_number(max(marks))} Lowest: {format_number(min(marks))}",
    ])

    with open(filename, "w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")

    print(f"Saved Notepad file: {filename}")
    
def export_to_excel_csv(students: list[dict], filename: str = "grades.csv") -> None:
    """Save student records and summary stats to a CSV file for Excel."""
    if not students:
        print("\nNo students to export. Add students first.\n")
        return

    marks = [entry["mark"] for entry in students]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Roll No", "Name", "Mark", "Grade"])

        for entry in students:
            mark = entry["mark"]
            writer.writerow([
                entry["roll"],
                entry["name"],
                format_number(mark),
                get_StudentGrade(mark),
            ])

        writer.writerow([])
        writer.writerow(["Average", f"{sum(marks) / len(marks):.1f}"])
        writer.writerow(["Highest", format_number(max(marks))])
        writer.writerow(["Lowest", format_number(min(marks))])

    print(f"Saved Excel-compatible file: {filename}")
    
    
def main() -> None:
    """Run the interactive Student Grade Manager menu."""
    students: list[dict] = []

    while True:
        choice = input("Menu [add / show / export / quit]: ").strip().lower()
        if choice in ("add", "a"):
            add_StudentDetails(students)
        elif choice in ("show", "s"):
            show_results(students)
        elif choice in ("export", "e"):
            export_to_notepad(students)     # saves grades.txt for Notepad
            export_to_excel_csv(students)   # saves grades.csv for Excel
        elif choice in ("quit", "q", "exit"):
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter 'add', 'show', 'export', or 'quit'.")


if __name__ == "__main__":
    main()
