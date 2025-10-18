import sys
import os
sys.path.append(os.path.dirname(__file__))

from parsers.ozon_parser import parse_ozon
from parsers.yandex_parser import parse_yandex
from parsers.wildberries_parser import parse_wildberries

def test_parser(parser_func, parser_name, query):
    print(f"\n🔍 Тестируем {parser_name} с запросом: '{query}'")
    print("=" * 50)
    
    try:
        results = parser_func(query, limit=3)
        print(f"✅ УСПЕХ: Найдено {len(results)} товаров")
        
        for i, product in enumerate(results, 1):
            print(f"  {i}. {product['title']}")
            print(f"     Цена: {product['price']}")
            print(f"     Ссылка: {product['link'][:80]}...")
            print(f"     Магазин: {product['site']}")
            if product.get('image'):
                print(f"     Изображение: {product['image'][:80]}...")
            print()
            
    except Exception as e:
        print(f"❌ ОШИБКА: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_query = "iphone 13"
    
    print("🚀 ЗАПУСК ТЕСТИРОВАНИЯ ПАРСЕРОВ")
    print("=" * 60)
    
    # Тестируем все парсеры
    test_parser(parse_ozon, "Ozon", test_query)
    test_parser(parse_yandex, "Yandex Market", test_query)
    test_parser(parse_wildberries, "Wildberries", test_query)
    
    print("\n🎯 ТЕСТИРОВАНИЕ ЗАВЕРШЕНО")