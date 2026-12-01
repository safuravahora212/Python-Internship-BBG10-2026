from pathlib import Path

relative_path = Path("data/raw_data.txt")

print("Relative Path:", relative_path)
print("Absolute Path:", relative_path.resolve())

# Jo .absolute() use karvu hoy to:
# print("Absolute Path:", relative_path.absolute())