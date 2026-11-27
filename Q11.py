from pathlib import Path

file_path = Path(__file__).with_name("a5_q11_welcome.txt")
with file_path.open("w", encoding="utf-8") as file:
    file.write("Welcome to Python Programming!")
print("File created:", file_path.name)
