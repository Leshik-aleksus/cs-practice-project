# Анализ погодных данных

**Автор:** Алексей Муравянников
**Группа:** ФИИТ КН1

## Описание проекта

Проект анализирует синтетические погодные данные для городов США за период 2024 года.

**Исследовательский вопрос:** Как различаются температура, осадки и скорость ветра по месяцам и городам?

## Данные

- **Источник:** Синтетический датасет о погоде
- **Файл:** `data/weather.csv`
- **Строк:** ~1 000 000
- **Города:** New York, Los Angeles, Chicago, Houston, Phoenix, Philadelphia, San Antonio, San Diego, Dallas, San Jose
- **Колонки:** Location, Date_Time, Temperature_C, Humidity_pct, Precipitation_mm, Wind_Speed_kmh

## Как запустить

```bash
cd project/src
python load_data.py
python analysis.py
python numpy_analysis.py
python charts.py
