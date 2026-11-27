from pathlib import Path

file_path = Path(__file__).with_name("a5_q26_a_plus.txt")
file_path.write_text("Original text.\n", encoding="utf-8")
with file_path.open("a+", encoding="utf-8") as file:
    file.write("Appended with a+ mode.\n")
    file.seek(0)
    print("Content read from a+ mode:")
    print(file.read())
