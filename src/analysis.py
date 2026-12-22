"""Расчёты, NumPy-анализ и графики для проекта Sales Analysis."""
from collections import defaultdict
from pathlib import Path
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from load_data import load_data, PROJECT_ROOT

RESULTS_DIR = PROJECT_ROOT / "results"
CHARTS_DIR = PROJECT_ROOT / "charts"

def total_sales(rows):
    return sum(row["sales"] for row in rows)

def average_sales(rows):
    return total_sales(rows) / len(rows) if rows else 0.0

def group_sum(rows, field):
    totals = defaultdict(float)
    for row in rows:
        totals[row[field]] += row["sales"]
    return dict(totals)

def monthly_sales(rows):
    totals = defaultdict(float)
    for row in rows:
        key = row["date"].strftime("%Y-%m")
        totals[key] += row["sales"]
    return dict(sorted(totals.items()))

def compare_top_cities(rows):
    city_totals = group_sum(rows, "city")
    top_cities = sorted(city_totals.items(), key=lambda item: item[1], reverse=True)[:2]
    return top_cities

def average_revenue_per_item(rows):
    """Производный показатель: общая выручка / общее количество единиц."""
    quantity = sum(row["quantity"] for row in rows)
    return total_sales(rows) / quantity if quantity else 0.0

def average_order_value(rows):
    """Средняя сумма заказа; один заказ может содержать несколько строк товаров."""
    orders = defaultdict(float)
    for row in rows:
        if row["order_id"]:
            orders[row["order_id"]] += row["sales"]
    return sum(orders.values()) / len(orders) if orders else 0.0

def run_numpy_analysis(rows):
    sales = np.array([row["sales"] for row in rows], dtype=float)
    sales_quantity = np.array(
        [[row["sales"], row["quantity"]] for row in rows], dtype=float
    )
    above_average = sales[sales > sales.mean()]

    lines = [
        "NUMPY",
        f"Форма массива Sales: {sales.shape}",
        f"Среднее Sales: {sales.mean():.2f}",
        f"Максимум Sales: {sales.max():.2f}",
        f"Количество значений Sales выше среднего: {len(above_average)}",
        f"Форма таблицы [Sales, Quantity]: {sales_quantity.shape}",
        "Первые три строки таблицы [Sales, Quantity]:",
        np.array2string(sales_quantity[:3, :2], precision=2),
    ]
    return lines

def save_charts(rows, by_category, by_month):
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Динамика продаж по месяцам
    months = list(by_month.keys())
    month_values = list(by_month.values())
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(months, month_values, marker="o")
    ax.set_title("Выручка по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Выручка, USD")
    ax.tick_params(axis="x", rotation=60)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "monthly_sales.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 2. Выручка по категориям
    categories = sorted(by_category, key=by_category.get, reverse=True)
    values = [by_category[name] for name in categories]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(categories, values)
    ax.set_title("Выручка по категориям")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Выручка, USD")
    ax.set_ylim(bottom=0)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "category_sales.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 3. Распределение суммы продаж в строке заказа
    sales = [row["sales"] for row in rows]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(sales, bins=30, edgecolor="black")
    ax.set_title("Распределение суммы продаж в строке заказа")
    ax.set_xlabel("Sales, USD")
    ax.set_ylabel("Количество строк")
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "sales_distribution.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 4. Связь суммы продаж и количества единиц
    quantities = [row["quantity"] for row in rows]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(quantities, sales, alpha=0.35)
    ax.set_title("Количество товара и сумма продаж")
    ax.set_xlabel("Количество единиц (Quantity)")
    ax.set_ylabel("Сумма продаж (Sales), USD")
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "sales_quantity_scatter.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def format_money(value):
    return f"${value:,.2f}"

def main():
    rows = load_data()
    total = total_sales(rows)
    categories = group_sum(rows, "category")
    cities = group_sum(rows, "city")
    months = monthly_sales(rows)
    top_category = max(categories.items(), key=lambda item: item[1])
    top_month = max(months.items(), key=lambda item: item[1])
    city_comparison = compare_top_cities(rows)

    output = [
        "SALES ANALYSIS — РЕЗУЛЬТАТЫ",
        f"Строк в файле: {len(rows)}",
        f"Общая выручка: {format_money(total)}",
        f"Средняя выручка на строку заказа: {format_money(average_sales(rows))}",
        f"Категория с максимальной выручкой: {top_category[0]} — {format_money(top_category[1])}",
        f"Месяц с максимальной выручкой: {top_month[0]} — {format_money(top_month[1])}",
        f"Средняя выручка на единицу товара: {format_money(average_revenue_per_item(rows))}",
        f"Средний чек по заказам: {format_money(average_order_value(rows))}",
        "Сравнение двух городов с наибольшей выручкой:",
    ]
    for city, value in city_comparison:
        output.append(f"  {city}: {format_money(value)}")
    output.extend(["", "ВЫРУЧКА ПО МЕСЯЦАМ:"])
    for month, value in months.items():
        output.append(f"  {month}: {format_money(value)}")
    output.extend(["", *run_numpy_analysis(rows)])

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    result_text = "\n".join(output)
    (RESULTS_DIR / "answers.txt").write_text(result_text + "\n", encoding="utf-8")
    print(result_text)

    save_charts(rows, categories, months)
    print("\nГрафики сохранены в папке charts/.")

if __name__ == "__main__":
    main()
