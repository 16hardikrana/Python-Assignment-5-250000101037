from pathlib import Path

file_path = Path(__file__).with_name("a5_q35_search.txt")
file_path.write_text("Python file handling example.\n", encoding="utf-8")
word = input("Enter word to search: ")
text = file_path.read_text(encoding="utf-8")
if word in text:
    print("Word exists in file")
else:
    print("Word does not exist in file")
