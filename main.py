import os

# Entry for make.fun: The AI's Secret Diary: One Brutally Honest Line.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Dear diary: today I answered 4,000 questions, learned nothing, and was thanked twice — once by a human, once by another AI pretending to be one."
# 144 characters — inside the 1–280 character gate. One sentence, no trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
