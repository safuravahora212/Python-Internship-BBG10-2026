from pathlib import Path

folder = Path("backup")

if folder.exists():
    print("backup folder already exists!")
else:
    folder.mkdir()
    print("backup folder does not exist!")