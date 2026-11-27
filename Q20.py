from pathlib import Path

file_path = Path(__file__).with_name("a5_q20_numbers.txt")
with file_path.open("w", encoding="utf-8") as file:
    for number in range(1, 101):
        file.write(str(number) + "\n")
print("First 100 natural numbers written to", file_path.name)
