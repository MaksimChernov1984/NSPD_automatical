import os
import subprocess
from pathlib import Path

script_folder = Path(__file__).parent.resolve()
folder_name = input("Введите КН ЗУ: ").strip().replace(":", "_")
kadastr = folder_name.replace("_", ":")

if not folder_name:
    print("Введите КН ЗУ:")
else:
    new_folder = script_folder / folder_name
    if new_folder.exists() and not new_folder.is_dir():
        pass
    else:
        try:
            new_folder.mkdir(exist_ok=True)
            os.startfile(new_folder)
            output_folder = new_folder / "output"
            geojson_folder = output_folder / "geojson"
            geojson_files = geojson_folder / "*.geojson"
            extract_file = script_folder / "extract.py"
            convert_file = script_folder / "convert.py"
            paste_file = script_folder / "paste_to_txt.py"
            
            command = (
                f'cmd /K python -m rosreestr2coord -c {kadastr}'
                f' && ren "{geojson_files}" data.geojson'
                f' && copy /Y "{extract_file}" "{geojson_folder}"'
                f' && copy /Y "{convert_file}" "{geojson_folder}"'
                f' && copy /Y "{paste_file}" "{geojson_folder}"'
                f' && start "" "{geojson_folder}"'
                f' && start "" /D "{geojson_folder}" '
                'cmd /K "python extract.py && python convert.py && exit"'
                f' && exit'
            )
            subprocess.Popen(
                command,
                cwd=new_folder,
                creationflags=subprocess.CREATE_NEW_CONSOLE
            )
        except PermissionError:
            pass
        except OSError:
            print('Ошибка: в названии есть запрещённые символы \\ / * ? " < > |')