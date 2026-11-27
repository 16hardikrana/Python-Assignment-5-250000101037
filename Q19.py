from pathlib import Path

file_path = Path(__file__).with_name("a5_q19_table.txt")
number = int(input("Enter number for multiplication table: "))
with file_path.open("w", encoding="utf-8") as file:
    for i in range(1, 11):
        file.write(f"{number} x {i} = {number * i}\n")
print(file_path.read_text(encoding="utf-8"))
