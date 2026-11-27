from pathlib import Path

file_path = Path(__file__).with_name("a5_q36_longest.txt")
file_path.write_text("Python is a powerful programming language\n", encoding="utf-8")
words = file_path.read_text(encoding="utf-8").split()
longest = ""
for word in words:
    if len(word) > len(longest):
        longest = word
print("Longest word:", longest)
