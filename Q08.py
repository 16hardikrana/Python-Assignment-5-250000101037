from pathlib import Path

file_path = Path(__file__).with_name("a5_q08_sample.txt")
file_path.write_text("Python is a useful programming language\n", encoding="utf-8")
with file_path.open("r", encoding="utf-8") as file:
    words = file.read().split()
print("Total words:", len(words))
