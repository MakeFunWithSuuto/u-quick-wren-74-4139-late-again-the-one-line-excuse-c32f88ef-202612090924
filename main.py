import os

EXCUSE = "Sorry I'm late: my four-year-old asked 'why' at the door, and by the sixth one I had no good reason to leave either."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE)
