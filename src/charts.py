import matplotlib.pyplot as plt
import numpy as np
from load_data import load_csv
import random


def plot_monthly_temperature(data: list[dict]):
    """1. Линейный график температуры по месяцам."""
    monthly = {}
    monthly_counts = {}

    for row in data:
        month = row['date_time'][:7]
        monthly[month] = monthly.get(month, 0) + row['temperature']
        monthly_counts[month] = monthly_counts.get(month, 0) + 1

    months = sorted(monthly.keys())
    avg_temps = [monthly[m] / monthly_counts[m] for m in months]

    fig, ax = plt.subplots()
    ax.plot(months, avg_temps, marker='o', linewidth=2)
    ax.set_title("Средняя температура по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Температура, °C")
    ax.grid(True, alpha=0.3)

    ax.set_ylim(0, 25)

    fig.autofmt_xdate()
    fig.savefig("../charts/monthly_temperature.png", dpi=160, bbox_inches="tight")
    plt.close()


def plot_city_precipitation(data: list[dict]):
    """2. Столбчатая диаграмма осадков по городам."""
    city_precip = {}
    city_counts = {}

    for row in data:
        city = row['location']
        city_precip[city] = city_precip.get(city, 0) + row['precipitation']
        city_counts[city] = city_counts.get(city, 0) + 1

    city_averages = {
        city: city_precip[city] / city_counts[city]
        for city in city_precip
    }

    cities = sorted(city_averages.keys())
    values = [city_averages[c] for c in cities]

    fig, ax = plt.subplots()
    ax.bar(cities, values)
    ax.set_title("Средние осадки по городам")
    ax.set_xlabel("Город")
    ax.set_ylabel("Осадки, мм")
    ax.set_ylim(bottom=0)
    ax.tick_params(axis='x', rotation=45)

    fig.savefig("../charts/city_precipitation.png", dpi=160, bbox_inches="tight")
    plt.close()


def plot_temperature_histogram(data: list[dict]):
    """3. Гистограмма распределения температур."""
    temperatures = [row['temperature'] for row in data]

    fig, ax = plt.subplots()
    ax.hist(temperatures, bins=20, edgecolor='black', alpha=0.7)
    ax.set_title("Распределение температур")
    ax.set_xlabel("Температура, °C")
    ax.set_ylabel("Количество измерений")

    fig.savefig("../charts/temperature_histogram.png", dpi=160, bbox_inches="tight")
    plt.close()


def plot_temp_vs_humidity(data: list[dict]):
    """4. Scatter plot: температура vs влажность."""
    sample_size = min(10000, len(data))
    sample = random.sample(data, sample_size)

    temps = [row['temperature'] for row in sample]
    humidity = [row['humidity'] for row in sample]

    fig, ax = plt.subplots()
    ax.scatter(temps, humidity, alpha=0.4, s=15)
    ax.set_title("Температура vs Влажность")
    ax.set_xlabel("Температура, °C")
    ax.set_ylabel("Влажность, %")

    fig.savefig("../charts/temp_vs_humidity.png", dpi=160, bbox_inches="tight")
    plt.close()


if __name__ == '__main__':
    data = load_csv('../data/weather.csv')
    plot_monthly_temperature(data)
    plot_city_precipitation(data)
    plot_temperature_histogram(data)
    plot_temp_vs_humidity(data)
    print("Графики сохранены в папку charts/")
