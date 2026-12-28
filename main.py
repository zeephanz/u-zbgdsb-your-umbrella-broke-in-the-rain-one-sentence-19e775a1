import os

LINE = (
    "You bought me for $6.99 beside the pharmacy checkout gum, so when "
    "that gust flipped me inside out, I was merely performing exactly to specification."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
