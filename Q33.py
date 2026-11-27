from pathlib import Path

file_path = Path(__file__).with_name("a5_q33_chars.txt")
file_path.write_text("Python 2026! #Assignment\n", encoding="utf-8")
text = file_path.read_text(encoding="utf-8")
digits = 0
special = 0
for character in text:
    if character.isdigit():
        digits += 1
    elif not character.isalnum() and not character.isspace():
        special += 1
print("Digits:", digits)
print("Special characters:", special)
