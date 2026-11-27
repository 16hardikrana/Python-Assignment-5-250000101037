from pathlib import Path

file_path = Path(__file__).with_name("a5_q31_vowels.txt")
file_path.write_text("Python programming is fun.\n", encoding="utf-8")
text = file_path.read_text(encoding="utf-8").lower()
count = 0
for character in text:
    if character in "aeiou":
        count += 1
print("Vowels in file:", count)
