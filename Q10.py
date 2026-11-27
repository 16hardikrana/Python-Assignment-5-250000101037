from pathlib import Path

file_path = Path(__file__).with_name("a5_q10_sample.txt")
file_path.write_text("First\nSecond\nThird\nFourth\n", encoding="utf-8")
with file_path.open("r", encoding="utf-8") as file:
    lines = file.readlines()
for line in reversed(lines):
    print(line.strip())
