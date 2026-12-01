with open("my_story.txt", "a") as file:
    file.write("2026-07-22\n")

with open("my_story.txt", "r") as file:
    print(file.read())