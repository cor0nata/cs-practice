# Sales Analysis — анализ продаж интернет-магазина

**Автор:** Krasikov Andrey

## Исследовательский вопрос

Какие категории товаров и города приносят наибольшую выручку и как меняются продажи по месяцам?

## Данные

Используется открытый набор **Sample Superstore** — строки заказов розничного магазина.
Источник CSV: [Technology-Hatchery/Rcode — Sample Superstore CSV](https://github.com/Technology-Hatchery/Rcode/blob/master/Data/Sample%20-%20Superstore%20Sales%20%28Excel%29.csv).

Файл сохраняется локально как `data/source.csv`. Для скачивания выполните `python download_data.py`. В исходном репозитории CSV опубликован как открытый файл; скрипт скачивает его напрямую.
В наборе есть дата заказа, город, категория, сумма продаж и количество товара.

## Установка и запуск

Требуется Python 3.10 или новее.

```bash
python -m pip install -r requirements.txt
python download_data.py
python src/analysis.py
```

Программа:
- читает CSV стандартным модулем `csv`;
- рассчитывает показатели и записывает их в `results/answers.txt`;
- использует NumPy для массивов и вычислений;
- сохраняет четыре графика в `charts/`.

## Основные показатели

- количество строк;
- общая выручка;
- категория-лидер;
- выручка по месяцам;
- сравнение двух городов-лидеров;
- средняя выручка на единицу товара и средний чек.

## NumPy

Массив `Sales` и двумерная таблица `[Sales, Quantity]` создаются непосредственно из загруженного CSV.

## Графики

1. `charts/monthly_sales.png` — линия по месяцам;
2. `charts/category_sales.png` — столбцы по категориям;
3. `charts/sales_distribution.png` — гистограмма продаж;
4. `charts/sales_quantity_scatter.png` — диаграмма рассеяния.

## Yandex DataLens

После загрузки `data/source.csv` создайте датасет и дашборд по инструкции в `dashboard/DATALENS_GUIDE.md`.
Публичную ссылку сохраните в `dashboard/LINK.txt`, скриншот — в `dashboard/dashboard.png`.

## Ограничения

Набор Sample Superstore является учебным примером розничных заказов, а не полной картиной реального современного интернет-магазина. Анализ описывает только период и географию, представленные в CSV.
