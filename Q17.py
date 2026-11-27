from pathlib import Path

source = Path(__file__).with_name("a5_q17_source.txt")
target = Path(__file__).with_name("a5_q17_copy.txt")
source.write_text("Copy this content.\n", encoding="utf-8")
with source.open("r", encoding="utf-8") as input_file, target.open("w", encoding="utf-8") as output_file:
    for line in input_file:
        output_file.write(line)
print("Copied content:", target.read_text(encoding="utf-8"))
