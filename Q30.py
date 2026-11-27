from pathlib import Path

file_path = Path(__file__).with_name("a5_q30_close.txt")
file = file_path.open("w", encoding="utf-8")
print("Is file closed before close():", file.closed)
file.write("Closing demo.")
file.close()
print("Is file closed after close():", file.closed)
