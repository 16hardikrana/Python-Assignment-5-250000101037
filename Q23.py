from pathlib import Path

file_path = Path(__file__).with_name("a5_q23_append_mode.txt")
file_path.write_text("Existing text.\n", encoding="utf-8")
with file_path.open("a", encoding="utf-8") as file:
    file.write("Text added in append mode.\n")
print("Append mode content:")
print(file_path.read_text(encoding="utf-8"))
