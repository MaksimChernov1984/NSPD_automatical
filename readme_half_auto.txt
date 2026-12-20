0. Установить Python с сайта.

1. Установить rosreestr2coord с сайта Гитхаб: 
1) Win+R
2) открыть cmd
3) pip install rosreestr2coord

2. Скачать файл GeoJSON по КН:
1) в нужной папке открыть cmd
2) python -m rosreestr2coord -c (вида 00:00:000000:0)  
(-t: указать тип объекта (1 — участок, 2 — квартал, 3 — округ, 4 — район); по умолчанию выгружаются участки.)

3. Переименовать файл GeoJSON в data.geojson.

4. Создать файл extract.py либо перенести в папку с файлом  data.geojson.
import json
with open("data.geojson", "r", encoding="utf-8") as f:
    data = json.load(f)
coordinates = data["geometry"]["coordinates"]
with open("coordinates.txt", "w", encoding="utf-8") as f:
    for ring in coordinates:
        for x, y in ring:
            f.write(f"{x} {y}\n")

5. Запустить через cmd файл extract.py:
python extract.py