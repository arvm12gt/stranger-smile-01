import os

LINE = (
    "At 7:04 I held the bakery door for a man juggling 9 oranges, one escaped "
    "to my shoe, and he grinned: 'That one has been trying to meet you all week.'"
)
assert 1 <= len(LINE) <= 280

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
