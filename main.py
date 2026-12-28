import os

LINE = (
    "I survived a hundred drizzles for you, but that gust "
    "flipped me inside out in front of the 9am meeting "
    "crowd, and frankly my ribs filed for early retirement."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
