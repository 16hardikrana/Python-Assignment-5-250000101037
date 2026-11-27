from pathlib import Path

file_path = Path(__file__).with_name("a5_q29_position_read.txt")
file_path.write_text("Python Programming Assignment", encoding="utf-8")
position = int(input("Enter file pointer position: "))
with file_path.open("r", encoding="utf-8") as file:
    file.seek(position)
    print("Content from position", position, ":", file.read())
