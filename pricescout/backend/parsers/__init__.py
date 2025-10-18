# parsers/__init__.py
"""
Пакет парсеров для маркетплейсов.
"""

from .ozon_parser import parse_ozon
from .yandex_parser import parse_yandex
from .wildberries_parser import parse_wildberries

__version__ = "1.0.0"
__author__ = "Your Name"

# Список всех доступных парсеров
PARSERS = {
    "ozon": parse_ozon,
    "yandex": parse_yandex, 
    "wildberries": parse_wildberries
}

def get_parser(site_name):
    """Возвращает функцию парсера по названию сайта"""
    return PARSERS.get(site_name.lower())

def get_available_parsers():
    """Возвращает список доступных парсеров"""
    return list(PARSERS.keys())

__all__ = [
    'parse_ozon',
    'parse_yandex', 
    'parse_wildberries',
    'get_parser',
    'get_available_parsers',
    'PARSERS'
]