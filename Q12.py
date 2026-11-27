from pathlib import Path

file_path = Path(__file__).with_name("a5_q12_students.txt")
students = ["Hardik Rana", "Amit Sharma", "Priya Singh", "Rahul Verma", "Neha Kaur"]
with file_path.open("w", encoding="utf-8") as file:
    for student in students:
        file.write(student + "\n")
print("Student names written to", file_path.name)
