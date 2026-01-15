import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from collecting_from_api.api_collector import WeatherDataCollector
from utils.config import CITIES

def main():3
    weather_collector = WeatherDataCollector()
    weather_data = weather_collector.collect_multiple_cities(CITIES[:5])
    weather_collector.save_to_csv(
        weather_data,
        'collecting_from_api/data/weather_data.csv'
    )
    
    print("\n" + "="*50)
    print("СБОР ДАННЫХ ЗАВЕРШЕН!")
    print(f"Файл сохранен: collecting_from_api/data/weather_data.csv")
    print("="*50)

if __name__ == "__main__":
    main()