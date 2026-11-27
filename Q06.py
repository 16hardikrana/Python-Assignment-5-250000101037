from pathlib import Path

file_path = Path(__file__).with_name("a5_q06_sample.txt")
file_path.write_text("Python\nFile handling\n", encoding="utf-8")
with file_path.open("r", encoding="utf-8") as file:
    content = file.read()
print("Total characters:", len(content))
