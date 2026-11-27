from pathlib import Path

file_path = Path(__file__).with_name("a5_q34_word_count.txt")
file_path.write_text("Python is easy. Python is popular.\n", encoding="utf-8")
word = input("Enter word to count: ")
text = file_path.read_text(encoding="utf-8")
print("Occurrences:", text.count(word))
