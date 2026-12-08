import json
from pathlib import Path
def main():
    f = input("Enter file name: ") or "template.json"
    dest = Path(input("Enter destination: "))
    import json as js
    plan = js.load(open(f))
    root = dest / plan["root_name"]
    print("PREVIEW")
    for i in plan["folders"]:
        print(root / i["path"])
    if input("Create? y/n: ") != 'y':
        return
    for i in plan["folders"]:
        fo = root / i["path"]
        fo.mkdir(parents=True, exist_ok=True)
        print("Created:", fo)
        for fn in i.get("files", []):
            (fo / fn).write_text("Template")
    print("DONE!")
main()
