# paste_to_txt.py

import sys
from pathlib import Path


def get_clipboard_text():
    """
    Читает текст из буфера обмена.
    Сначала пытается использовать встроенный tkinter,
    при неудаче - pyperclip, если он установлен.
    """
    try:
        import tkinter as tk

        root = tk.Tk()
        root.withdraw()
        root.update()

        try:
            text = root.clipboard_get()
        finally:
            root.destroy()

        return text

    except Exception:
        try:
            import pyperclip
            return pyperclip.paste()
        except Exception as exc:
            raise RuntimeError(
                "Не удалось прочитать буфер обмена. "
                "Сначала скопируйте 3 столбца в геокалькуляторе."
            ) from exc


def is_number(value: str) -> bool:
    """
    Проверяет, похоже ли значение на число.
    Понимает и точку, и запятую как десятичный разделитель.
    """
    try:
        float(value.replace(",", "."))
        return True
    except ValueError:
        return False


def normalize_clipboard(text: str) -> str:
    """
    Приводит скопированные столбцы к виду:
    номер X Y
    с одним пробелом между столбцами.
    """
    good_lines = []
    fallback_lines = []

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        # Если скопировано как таблица, обычно разделителем является табуляция.
        if "\t" in line:
            cols = [c.strip() for c in line.split("\t")]
            cols = [c for c in cols if c]
        else:
            cols = line.split()

        if len(cols) < 3:
            continue

        # Оставляем только первые 3 столбца: номер, X, Y.
        cols = cols[:3]

        # Сохраняем запасной вариант, даже если вдруг числа не распознались.
        fallback_lines.append(" ".join(cols))

        # Если второй и третий столбцы похожи на числа, считаем строку корректной.
        if is_number(cols[1]) and is_number(cols[2]):
            good_lines.append(" ".join(cols))

    result = good_lines if good_lines else fallback_lines
    return "\n".join(result)


def choose_excel_file(folder: Path) -> Path:
    """
    Ищет Excel-файл в папке со скриптом.
    Если файл один - использует его.
    Если их несколько - предлагает выбрать.
    """
    xlsx_files = [
        p for p in folder.glob("*.xlsx")
        if not p.name.startswith("~$")
    ]

    if not xlsx_files:
        raise FileNotFoundError(
            f"В папке {folder} не найдено ни одного файла .xlsx."
        )

    if len(xlsx_files) == 1:
        return xlsx_files[0]

    xlsx_files.sort(key=lambda p: p.name.lower())

    print("Найдено несколько Excel-файлов:")
    for i, f in enumerate(xlsx_files, start=1):
        print(f"{i}. {f.name}")

    while True:
        choice = input("Введите номер нужного Excel-файла: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(xlsx_files):
            return xlsx_files[int(choice) - 1]
        print("Некорректный номер. Попробуйте еще раз.")


def main():
    script_folder = Path(__file__).resolve().parent

    # Если файл передали аргументом:
    # python paste_to_txt.py имя.xlsx
    if len(sys.argv) > 1:
        excel_path = Path(sys.argv[1])

        if not excel_path.is_absolute():
            excel_path = script_folder / excel_path

        if excel_path.suffix.lower() != ".xlsx":
            excel_path = excel_path.with_suffix(".xlsx")

        if not excel_path.exists():
            raise FileNotFoundError(f"Файл не найден: {excel_path}")

    else:
        excel_path = choose_excel_file(script_folder)

    txt_path = excel_path.with_suffix(".txt")

    clipboard_text = get_clipboard_text()

    if not clipboard_text or not clipboard_text.strip():
        raise ValueError(
            "Буфер обмена пуст. "
            "Сначала скопируйте 3 столбца в геокалькуляторе."
        )

    normalized = normalize_clipboard(clipboard_text)

    if not normalized.strip():
        raise ValueError(
            "В буфере обмена не найдено строк с тремя столбцами."
        )

    txt_path.write_text(normalized + "\n", encoding="utf-8")

    print(f"Готово. Файл сохранен: {txt_path}")


if __name__ == "__main__":
    try:
        main()
    except Exception as err:
        print(f"Ошибка: {err}")

