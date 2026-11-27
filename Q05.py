from pathlib import Path

file_path = Path(__file__).with_name("a5_q05_sample.txt")
file_path.write_text("Alpha\nBeta\nGamma\n", encoding="utf-8")
with file_path.open("r", encoding="utf-8") as file:
    lines = file.readlines()
for index, line in enumerate(lines, start=1):
    print(index, line.strip())
