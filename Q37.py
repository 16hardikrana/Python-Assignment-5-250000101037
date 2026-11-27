from pathlib import Path

file_path = Path(__file__).with_name("a5_q37_startswith.txt")
file_path.write_text("Apple\nBanana\nApricot\nCherry\n", encoding="utf-8")
character = input("Enter starting character: ")
with file_path.open("r", encoding="utf-8") as file:
    for line in file:
        if line.startswith(character):
            print(line.strip())
