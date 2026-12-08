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


def main() -> None:
    """Run the interactive Student Grade Manager menu."""
    students: list[dict] = []

    while True:
        choice = input("Menu [add / show / quit]: ").strip().lower()
        if choice in ("add", "a"):
            add_StudentDetails(students)
        elif choice in ("show", "s"):
            show_results(students)
        elif choice in ("quit", "q", "exit"):
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter 'add', 'show', or 'quit'.")


if __name__ == "__main__":
    main()
