from fastapi import FastAPI, Query, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import concurrent.futures

# Импортируем СИНХРОННЫЕ парсеры
from parsers.ozon_parser import parse_ozon
from parsers.yandex_parser import parse_yandex  
from parsers.wildberries_parser import parse_wildberries

app = FastAPI(title="PriceScout")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

POPULAR_PRODUCTS = [
    {"name": "Смартфоны", "query": "смартфон"},
    {"name": "Ноутбуки", "query": "ноутбук"},
    {"name": "Наушники", "query": "беспроводные наушники"},
]

def run_parser(parser_func, query):
    try:
        return parser_func(query, 5)
    except Exception as e:
        print(f"Ошибка в {parser_func.__name__}: {e}")
        return []

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "popular_products": POPULAR_PRODUCTS
    })

@app.get("/search")
async def search_products(request: Request, q: str = Query(...)):
    with concurrent.futures.ThreadPoolExecutor() as executor:
        future_ozon = executor.submit(run_parser, parse_ozon, q)
        future_yandex = executor.submit(run_parser, parse_yandex, q)
        future_wildberries = executor.submit(run_parser, parse_wildberries, q)
        
        results_ozon = future_ozon.result()
        results_yandex = future_yandex.result()
        results_wildberries = future_wildberries.result()
    
    all_results = results_ozon + results_yandex + results_wildberries
    
    return templates.TemplateResponse("results.html", {
        "request": request,
        "query": q,
        "results": all_results,
        "total_count": len(all_results),
        "sources": {
            "ozon": len(results_ozon),
            "yandex": len(results_yandex),
            "wildberries": len(results_wildberries)
        }
    })

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)