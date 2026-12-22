"""Скачивает открытый CSV Sample Superstore в data/source.csv."""
from pathlib import Path
from urllib.request import Request, urlopen

URLS = [
    "https://raw.githubusercontent.com/Technology-Hatchery/Rcode/master/Data/Sample%20-%20Superstore%20Sales%20%28Excel%29.csv",
    "https://raw.githubusercontent.com/Technology-Hatchery/Rcode/master/Data/Sample%20-%20Superstore%20Sales%20(Excel).csv",
]
DESTINATION = Path(__file__).parent / "data" / "source.csv"

def main():
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    errors = []
    for url in URLS:
        try:
            print("Скачивание открытого набора Sample Superstore...")
            request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urlopen(request, timeout=60) as response:
                content = response.read()
            if len(content) < 1000 or b"Order Date" not in content[:5000]:
                raise ValueError("Ответ не похож на ожидаемый CSV.")
            DESTINATION.write_bytes(content)
            print(f"Готово: {DESTINATION} ({len(content):,} байт)")
            print("Источник:", url)
            return
        except Exception as error:
            errors.append(f"{url}: {error}")
    print("Не удалось скачать CSV автоматически.")
    for error in errors:
        print("-", error)
    print("Скачайте CSV вручную по ссылке из data/README.md")
    raise SystemExit(1)

if __name__ == "__main__":
    main()
