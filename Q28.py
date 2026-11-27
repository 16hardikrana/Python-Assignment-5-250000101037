from pathlib import Path

file_path = Path(__file__).with_name("a5_q28_seek.txt")
file_path.write_text("ABCDEFGHIJ", encoding="utf-8")
with file_path.open("r", encoding="utf-8") as file:
    file.seek(5)
    print("Position after seek(5):", file.tell())
    print("Content from position 5:", file.read())
