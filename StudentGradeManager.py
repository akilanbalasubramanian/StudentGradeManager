def student_grade(mark: float) -> str:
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

def student_name() -> str:
    """Prompt for a non-empty student name."""
    while True:
        name = input("Student Name: ").strip()
        if name:
            return name
        print("Invalid input: name cannot be empty. Please try again.")

def student_mark() -> float:
    """Prompt for a numeric mark in the range 0 to 100."""
    while True:
        raw = input("Enter Mark (0-100): ").strip()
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

def add_studentDetails(students: list[dict]) -> None:
    """Collect and store a validated student record."""
    name = student_name()
    mark = student_mark()
    students.append({"name": name, "mark": mark})
    print(f"Added {name} with mark {format_number(mark)} (Grade {student_grade(mark)}).")
    
def show_results(students: list[dict]) -> None:
    """Display the aligned grade table and class statistics."""
    if not students:
        print("\nNo students recorded yet. Choose 'add' first.\n")
        return

    rows = []
    marks = []
    for entry in students:
        mark = entry["mark"]
        grade = student_grade(mark)
        rows.append((entry["name"], format_number(mark), grade))
        marks.append(mark)

    name_width = max(len("Name"), *(len(r[0]) for r in rows))
    mark_width = max(len("Mark"), *(len(r[1]) for r in rows))
    grade_width = max(len("Grade"), *(len(r[2]) for r in rows))

    print()
    print(f"{'Name':<{name_width}}  {'Mark':>{mark_width}}  {'Grade':^{grade_width}}")
    print("-" * (name_width + mark_width + grade_width + 4))
    for name, mark_str, grade in rows:
        print(f"{name:<{name_width}}  {mark_str:>{mark_width}}  {grade:^{grade_width}}")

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
            add_studentDetails(students)
        elif choice in ("show", "s"):
            show_results(students)
        elif choice in ("quit", "q", "exit"):
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter 'add', 'show', or 'quit'.")


if __name__ == "__main__":
    main()