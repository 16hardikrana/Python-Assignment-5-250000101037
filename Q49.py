import os
from pathlib import Path

base = Path(__file__).parent
old_path = base / "a5_q49_before.txt"
new_path = base / "a5_q49_after.txt"
old_path.write_text("Content after rename.", encoding="utf-8")
if new_path.exists():
    new_path.unlink()
os.rename(old_path, new_path)
print("Renamed file:", new_path.name)
with new_path.open("r", encoding="utf-8") as file:
    print("Contents after rename:")
    print(file.read())
