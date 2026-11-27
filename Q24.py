from pathlib import Path

file_path = Path(__file__).with_name("a5_q24_r_plus.txt")
file_path.write_text("Hello ", encoding="utf-8")
with file_path.open("r+", encoding="utf-8") as file:
    print("Before writing:", file.read())
    file.seek(0, 2)
    file.write("Python!")
print("After r+ writing:", file_path.read_text(encoding="utf-8"))
