# One-line forecast for a city that does not exist (make.fun entry).
ENTRY = "Tomorrow in New Umbrella City: 100% chance of weather, with scattered Mondays clearing by Friday."

with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
