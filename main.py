import os

LINE = "I resign: the 6 a.m. yowling was overtime, the litter box was understaffed, and you still call me 'just a cat' in meetings."

print(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
