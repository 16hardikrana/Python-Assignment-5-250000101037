from pathlib import Path

file_path = Path(__file__).with_name("a5_q18_student.txt")
name = input("Enter student name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")
with file_path.open("w", encoding="utf-8") as file:
    file.write(f"Name: {name}\nRoll Number: {roll}\nMarks: {marks}\n")
print(file_path.read_text(encoding="utf-8"))
