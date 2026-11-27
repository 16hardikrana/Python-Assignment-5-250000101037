import os
from pathlib import Path

directory = Path(__file__).with_name("a5_q45_demo_dir")
try:
    os.mkdir(directory)
    print("Directory created:", directory.name)
except FileExistsError:
    print("Directory already exists:", directory.name)
