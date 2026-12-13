import os

LINE = "$51,240 next Friday: after a 29% monthly washout, thin year-end books plus short covering into Friday options expiry squeeze it through $50k."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
