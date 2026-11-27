from pathlib import Path

file_path = Path(__file__).with_name("a5_q09_sample.txt")
file_path.write_text("Python is easy\nJava is verbose\nPython is popular\n", encoding="utf-8")
word = input("Enter word to search in lines: ")
with file_path.open("r", encoding="utf-8") as file:
    for line in file:
        if word in line:
            print(line.strip())
