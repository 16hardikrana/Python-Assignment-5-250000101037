from pathlib import Path

file_path = Path(__file__).with_name("a5_q15_append.txt")
file_path.write_text("Original text.\n", encoding="utf-8")
with file_path.open("a", encoding="utf-8") as file:
    file.write("Additional text appended.\n")
print(file_path.read_text(encoding="utf-8"))
