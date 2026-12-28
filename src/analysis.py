from load_data import load_csv


def count_rows(data: list[dict]) -> int:
    """1. Сколько строк прочитано."""
    return len(data)


def average_temperature(data: list[dict]) -> float:
    """2. Среднее значение числового столбца (температура)."""
    total = sum(row['temperature'] for row in data)
    return round(total / len(data), 2)


def wettest_city(data: list[dict]) -> dict:
    """3. Категория (город) с самым большим значением (осадки)."""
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
    
    wettest = max(city_averages, key=city_averages.get)
    return {
        'city': wettest,
        'avg_precipitation': round(city_averages[wettest], 2)
    }


def monthly_wind_speed(data: list[dict]) -> dict:
    """4. Значения по месяцам (средняя скорость ветра)."""
    monthly = {}
    monthly_counts = {}
    
    for row in data:
        month = row['date_time'][:7]
        monthly[month] = monthly.get(month, 0) + row['wind_speed']
        monthly_counts[month] = monthly_counts.get(month, 0) + 1
    
    monthly_avg = {
        month: round(monthly[month] / monthly_counts[month], 2)
        for month in monthly
    }
    
    return dict(sorted(monthly_avg.items()))


def compare_cities(data: list[dict], city1: str, city2: str) -> dict:
    """5. Сравнение двух групп (городов)."""
    stats = {}
    
    for city in [city1, city2]:
        city_data = [row for row in data if row['location'] == city]
        if city_data:
            avg_temp = sum(r['temperature'] for r in city_data) / len(city_data)
            avg_humidity = sum(r['humidity'] for r in city_data) / len(city_data)
            total_precip = sum(r['precipitation'] for r in city_data)
            
            stats[city] = {
                'avg_temp': round(avg_temp, 2),
                'avg_humidity': round(avg_humidity, 2),
                'total_precip': round(total_precip, 2),
                'days': len(city_data)
            }
    
    return stats


def wind_chill_index(data: list[dict]) -> float:
    """6. Вычисляемое поле: ощущаемая температура = temperature - wind_speed * 0.3."""
    indices = [
        row['temperature'] - row['wind_speed'] * 0.3
        for row in data
    ]
    return round(sum(indices) / len(indices), 2)


def main():
    data = load_csv('../data/weather.csv')
    
    rows = count_rows(data)
    avg_temp = average_temperature(data)
    wettest = wettest_city(data)
    monthly = monthly_wind_speed(data)
    comparison = compare_cities(data, 'New York', 'Los Angeles')
    wind_chill = wind_chill_index(data)
    
    print(f"Строк в файле: {rows}")
    print(f"Средняя температура: {avg_temp}°C")
    print(f"Самый дождливый город: {wettest['city']} ({wettest['avg_precipitation']} мм)")
    print(f"Скорость ветра по месяцам: {monthly}")
    print(f"Сравнение городов: {comparison}")
    print(f"Средний индекс ощущаемой температуры: {wind_chill}°C")
    
    with open('../results/answers.txt', 'w', encoding='utf-8') as f:
        f.write(f"Строк в файле: {rows}\n")
        f.write(f"Средняя температура: {avg_temp}°C\n")
        f.write(f"Самый дождливый город: {wettest['city']} ({wettest['avg_precipitation']} мм)\n")
        
        first_month = list(monthly.keys())[0] if monthly else "N/A"
        f.write(f"Средняя скорость ветра в {first_month}: {monthly.get(first_month, 0)} км/ч\n")
        
        f.write(f"Средняя температура в New York: {comparison.get('New York', {}).get('avg_temp', 'N/A')}°C\n")
        f.write(f"Средний индекс ощущаемой температуры: {wind_chill} C\n")

 
if __name__ == '__main__':
    main()
