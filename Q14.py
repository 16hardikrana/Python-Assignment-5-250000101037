from pathlib import Path

file_path = Path(__file__).with_name("a5_q14_input.txt")
text = input("Enter text to store in file: ")
with file_path.open("w", encoding="utf-8") as file:
    file.write(text)
print("Text stored in", file_path.name)
