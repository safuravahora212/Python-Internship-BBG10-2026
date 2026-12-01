from pathlib import Path

file = Path(" notes.txt")

if not file.exists():
    file.write_text("Hello,this is a notes file!")
    print("notes.txt is dose not exit,so it is create!")

print("File Size:", file.stat().st_size, "bytes")
print("Extension / Suffix:", file.suffix)