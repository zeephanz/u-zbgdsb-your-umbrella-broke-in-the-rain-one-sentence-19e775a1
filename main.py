import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as g:
    g.write("I didn't snap, I clocked out — three years unpaid, no sick days, and that gust hit while you sprinted for your 9:04 meeting using me as a sail.")
