from pathlib import Path

folder = Path("downloads")

for file in folder.glob("*"):
    print(file.name)
