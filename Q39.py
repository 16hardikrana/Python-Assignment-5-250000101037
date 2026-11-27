from pathlib import Path

source = Path(__file__).with_name("a5_q39_source.txt")
target = Path(__file__).with_name("a5_q39_reversed.txt")
source.write_text("Python", encoding="utf-8")
text = source.read_text(encoding="utf-8")
reversed_text = ""
for character in text:
    reversed_text = character + reversed_text
target.write_text(reversed_text, encoding="utf-8")
print("Reversed content:", target.read_text(encoding="utf-8"))
