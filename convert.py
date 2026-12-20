from pathlib import Path
from openpyxl import Workbook

folder = Path(__file__).parent.resolve()   # папка geojson
parcel_name = folder.parent.parent.name    # имя папки участка

txt_file = folder / "coordinates.txt"
xlsx_file = folder / f"{parcel_name}.xlsx"

try:
    text = txt_file.read_text(encoding="utf-8")
except UnicodeDecodeError:
    text = txt_file.read_text(encoding="cp1251")

wb = Workbook()
ws = wb.active
ws.title = "Координаты"

for line in text.splitlines():
    parts = line.split()
    if len(parts) != 2:
        continue
    lon, lat = parts
    ws.append([float(lat), float(lon)])

ws.column_dimensions["A"].width = 22
ws.column_dimensions["B"].width = 22

for row in ws.iter_rows():
    for cell in row:
        cell.number_format = "0.###############"

wb.save(xlsx_file)

# НОВОЕ: закрываем окно Проводника с папкой участка (окно geojson не трогаем)
import win32com.client

parcel_folder = folder.parent.parent
shell = win32com.client.Dispatch("Shell.Application")
for window in shell.Windows():
    try:
        path = window.Document.Folder.Self.Path
    except Exception:
        continue                      # это не окно Проводника — пропускаем
    if path.lower() == str(parcel_folder).lower():
        window.Quit()                 # закрываем только это окно