from pathlib import Path

file_path = Path(__file__).with_name("a5_q32_case.txt")
file_path.write_text("Hello PYTHON World\n", encoding="utf-8")
text = file_path.read_text(encoding="utf-8")
upper = 0
lower = 0
for character in text:
    if character.isupper():
        upper += 1
    elif character.islower():
        lower += 1
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
