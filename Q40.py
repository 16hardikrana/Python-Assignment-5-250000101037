from pathlib import Path

first = Path(__file__).with_name("a5_q40_first.txt")
second = Path(__file__).with_name("a5_q40_second.txt")
merged = Path(__file__).with_name("a5_q40_merged.txt")
first.write_text("First file content.\n", encoding="utf-8")
second.write_text("Second file content.\n", encoding="utf-8")
with merged.open("w", encoding="utf-8") as output_file:
    for source in (first, second):
        output_file.write(source.read_text(encoding="utf-8"))
print("Merged content:")
print(merged.read_text(encoding="utf-8"))
