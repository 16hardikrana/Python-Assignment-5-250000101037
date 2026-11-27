from pathlib import Path

file_path = Path(__file__).with_name("a5_q04_sample.txt")
file_path.write_text("First line\nSecond line\nThird line\n", encoding="utf-8")
with file_path.open("r", encoding="utf-8") as file:
    while True:
        line = file.readline()
        if not line:
            break
        print("Read line:", line.strip())
