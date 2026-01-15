import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from parsing.web_parser import HabrParser
from utils.data_saver import DataSaver

def parse_habr_articles():
    print("Запуск парсера Habr...")
    
    try:
        with HabrParser(headless=True) as parser:
            articles = parser.parse_articles(page_count=2)
            
            DataSaver.save_to_csv(
                articles,
                'parsing/data/habr_articles.csv'
            )
            
            DataSaver.save_to_json(
                articles,
                'parsing/data/habr_articles.json'
            )
            
            DataSaver.print_data_summary(articles, "статей с Habr")
            
            return articles
    
    except Exception as e:
        print(f"Ошибка при парсинге: {e}")
        return []

def main():
    print("="*50)
    print("НАЧАЛО ПАРСИНГА ДАННЫХ")
    print("="*50)
    
    habr_data = parse_habr_articles()
    
    print("\n" + "="*50)
    print("ПАРСИНГ ЗАВЕРШЕН!")
    print("="*50)

if __name__ == "__main__":
    main()