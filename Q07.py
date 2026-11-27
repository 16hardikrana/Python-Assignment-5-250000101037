from pathlib import Path

file_path = Path(__file__).with_name("a5_q07_sample.txt")
file_path.write_text("Line one\nLine two\nLine three\n", encoding="utf-8")
with file_path.open("r", encoding="utf-8") as file:
    lines = file.readlines()
print("Total lines:", len(lines))
