import os

EXCUSE = "Sorry I'm late: I got into the wrong silver Camry at Starbucks, and the guy drove six blocks before politely admitting he wasn't my Uber."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE)
