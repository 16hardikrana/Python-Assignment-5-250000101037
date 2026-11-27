import os
from pathlib import Path

base = Path(__file__).parent
old_path = base / "a5_q43_old.txt"
new_path = base / "a5_q43_new.txt"
old_path.write_text("Rename demo content.", encoding="utf-8")
if new_path.exists():
    new_path.unlink()
os.rename(old_path, new_path)
print("Renamed to:", new_path.name)
print("Contents:", new_path.read_text(encoding="utf-8"))
