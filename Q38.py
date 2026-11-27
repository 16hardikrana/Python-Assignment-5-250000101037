from pathlib import Path

source = Path(__file__).with_name("a5_q38_source.txt")
target = Path(__file__).with_name("a5_q38_upper.txt")
source.write_text("python programming is fun\n", encoding="utf-8")
with source.open("r", encoding="utf-8") as input_file, target.open("w", encoding="utf-8") as output_file:
    for line in input_file:
        output_file.write(line.upper())
print("Uppercase file content:")
print(target.read_text(encoding="utf-8"))
