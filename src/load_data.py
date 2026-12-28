import csv

def load_csv(filepath: str) -> list[dict]:
    """Читает CSV файл и возвращает список словарей."""
    rows = []
    with open(filepath, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append({
                'location': row['Location'],
                'date_time': row['Date_Time'],
                'temperature': float(row['Temperature_C']),
                'humidity': float(row['Humidity_pct']),
                'precipitation': float(row['Precipitation_mm']),
                'wind_speed': float(row['Wind_Speed_kmh']),
            })
    return rows


if __name__ == '__main__':
    data = load_csv('../data/weather.csv')
    print(f"Прочитано строк: {len(data)}")
    print(f"Первая запись: {data[0]}")
