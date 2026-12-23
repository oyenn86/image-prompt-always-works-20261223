import os

ENTRY = (
    "[SUBJECT] off-center, eye-level, low sun from left, plain backdrop, "
    "bare ground, one long diagonal shadow\n"
    "one long diagonal shadow\n"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
