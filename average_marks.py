import csv
from pathlib import Path


CSV_PATH = Path(__file__).with_name("marks.csv")


def main():
    with CSV_PATH.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        if not reader.fieldnames or "Student" not in reader.fieldnames:
            raise ValueError("marks.csv must have a 'Student' column.")

        subjects = [column for column in reader.fieldnames if column != "Student"]
        if not subjects:
            raise ValueError("marks.csv must include at least one subject column.")

        rows = list(reader)

    if not rows:
        raise ValueError("marks.csv does not contain any student records.")

    print("Average marks by student:")
    for row_number, row in enumerate(rows, start=2):
        student = (row.get("Student") or "").strip()
        if not student:
            raise ValueError(f"Missing student name on CSV row {row_number}.")

        try:
            marks = [float(row[subject]) for subject in subjects]
        except (TypeError, ValueError, KeyError) as error:
            raise ValueError(
                f"Invalid or missing mark on CSV row {row_number}."
            ) from error

        average = sum(marks) / len(marks)
        print(f"{student}: {average:.2f}")


if __name__ == "__main__":
    main()
