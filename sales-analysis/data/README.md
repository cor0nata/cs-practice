# Источник данных

Открытый CSV: [Sample - Superstore Sales (Excel).csv](https://github.com/Technology-Hatchery/Rcode/blob/master/Data/Sample%20-%20Superstore%20Sales%20%28Excel%29.csv)

Чтобы скачать файл автоматически из корня проекта:

```bash
python download_data.py
```

Скрипт сохранит исходный файл без преобразования в `data/source.csv`.
Если автоматическая загрузка недоступна, откройте ссылку выше, нажмите **Raw** или **Download raw file** и сохраните CSV под именем `source.csv` в эту папку.

Ожидаемые столбцы: `Order Date`, `City`, `Category`, `Sales`, `Quantity`. Также используется `Order ID`, если он есть.
