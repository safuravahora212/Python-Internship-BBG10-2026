with open("my_story.txt", "r") as f:
    for line in f:
        line = line.strip()
        print(f"{line} - Length: {len(line)}")