import numpy as np
from load_data import load_csv


def numpy_analysis():
    data = load_csv('../data/weather.csv')
    
    temperatures = np.array([row['temperature'] for row in data])
    print(f"\nNumPy анализ:")
    print(f"Форма массива температур: {temperatures.shape}")
    print(f"Средняя температура: {temperatures.mean():.2f}°C")
    print(f"Максимальная температура: {temperatures.max():.2f}°C")
    print(f"Минимальная температура: {temperatures.min():.2f}°C")
    
    above_average = temperatures[temperatures > temperatures.mean()]
    print(f"Дней с температурой выше среднего: {len(above_average)}")
    
    table = np.array([
        [row['temperature'], row['humidity']]
        for row in data
    ])
    print(f"\nФорма таблицы (температура, влажность): {table.shape}")
    print(f"Первые 3 строки:\n{table[:3]}")


if __name__ == '__main__':
    numpy_analysis()
