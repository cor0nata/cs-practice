"""Р§С‚РµРЅРёРµ CSV Р±РµР· pandas."""
import csv
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = PROJECT_ROOT / "data" / "source.csv"

def parse_date(value):
    """РџРѕРЅРёРјР°РµС‚ СЂР°СЃРїСЂРѕСЃС‚СЂР°РЅС‘РЅРЅС‹Рµ С„РѕСЂРјР°С‚С‹ РґР°С‚ Sample Superstore."""
    value = value.strip()
    for date_format in ("%m/%d/%Y", "%d/%m/%Y", "%Y-%m-%d", "%m-%d-%Y"):
        try:
            return datetime.strptime(value, date_format).date()
        except ValueError:
            pass
    raise ValueError(f"РќРµРёР·РІРµСЃС‚РЅС‹Р№ С„РѕСЂРјР°С‚ РґР°С‚С‹: {value!r}")

def load_data(path=CSV_PATH):
    """Р’РѕР·РІСЂР°С‰Р°РµС‚ СЃРїРёСЃРѕРє СЃР»РѕРІР°СЂРµР№, РіРґРµ РєР°Р¶РґР°СЏ Р·Р°РїРёСЃСЊ вЂ” СЃС‚СЂРѕРєР° CSV."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Р¤Р°Р№Р» РЅРµ РЅР°Р№РґРµРЅ: {path}\nРЎРЅР°С‡Р°Р»Р° Р·Р°РїСѓСЃС‚РёС‚Рµ: python download_data.py"
        )

    rows = []
    with path.open("r", encoding="cp1252", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        required = {"Order Date", "Province", "Product Category", "Sales", "Order Quantity"}
        if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
            raise ValueError(
                "Р’ CSV РЅРµ РЅР°Р№РґРµРЅС‹ РѕР±СЏР·Р°С‚РµР»СЊРЅС‹Рµ СЃС‚РѕР»Р±С†С‹. "
                f"РћР¶РёРґР°СЋС‚СЃСЏ: {', '.join(sorted(required))}"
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
                raise ValueError(f"РћС€РёР±РєР° РІ СЃС‚СЂРѕРєРµ CSV {line_number}: {error}") from error

    if not rows:
        raise ValueError("CSV-С„Р°Р№Р» РЅРµ СЃРѕРґРµСЂР¶РёС‚ СЃС‚СЂРѕРє СЃ РґР°РЅРЅС‹РјРё.")
    return rows

if __name__ == "__main__":
    data = load_data()
    print(f"Р—Р°РіСЂСѓР¶РµРЅРѕ СЃС‚СЂРѕРє: {len(data)}")
    print("РџРµСЂРІР°СЏ Р·Р°РїРёСЃСЊ:", data[0])



