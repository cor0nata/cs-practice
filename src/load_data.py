"""Чтение CSV без pandas."""
import csv
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = PROJECT_ROOT / "data" / "source.csv"

def parse_date(value):
    """Понимает распространённые форматы дат Sample Superstore."""
    value = value.strip()
    for date_format in ("%m/%d/%Y", "%d/%m/%Y", "%Y-%m-%d", "%m-%d-%Y"):
        try:
            return datetime.strptime(value, date_format).date()
        except ValueError:
            pass
    raise ValueError(f"Неизвестный формат даты: {value!r}")

def load_data(path=CSV_PATH):
    """Возвращает список словарей, где каждая запись — строка CSV."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Файл не найден: {path}\nСначала запустите: python download_data.py"
        )

    rows = []
    with path.open("r", encoding="cp1252", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        required = {"Order Date", "Province", "Product Category", "Sales", "Order Quantity"}
        if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
            raise ValueError(
                "В CSV не найдены обязательные столбцы. "
                f"Ожидаются: {', '.join(sorted(required))}"
            )

        for line_number, row in enumerate(reader, start=2):
            try:
                rows.append({
                    "order_id": row.get("Order ID", "").strip(),
                    "date": parse_date(row["Order Date"]),
                    "city": row["Province"].strip(),
                    "category": row["Product Category"].strip(),
                    "sales": float(row["Sales"].replace(",", "").strip()),
                    "quantity": int(float(row["Order Quantity"].strip())),
                })
            except (ValueError, KeyError) as error:
                raise ValueError(f"Ошибка в строке CSV {line_number}: {error}") from error

    if not rows:
        raise ValueError("CSV-файл не содержит строк с данными.")
    return rows

if __name__ == "__main__":
    data = load_data()
    print(f"Загружено строк: {len(data)}")
    print("Первая запись:", data[0])
