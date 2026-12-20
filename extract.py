import json

with open("data.geojson", "r", encoding="utf-8") as f:
    data = json.load(f)

coordinates = data["geometry"]["coordinates"]

with open("coordinates.txt", "w", encoding="utf-8") as f:
    for ring in coordinates:
        for x, y in ring:
            f.write(f"{x} {y}\n")