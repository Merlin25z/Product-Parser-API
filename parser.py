import requests
from urllib.parse import quote
from math import ceil

def parse_products(search_word="термопаста"):
    encoded_word = quote(search_word)
    url = "https://search.wb.ru/exactmatch/ru/common/v5/search"
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Referer": f"https://www.wildberries.ru/catalog/0/search.aspx?search={encoded_word}",
        "Accept": "application/json",
    }

    params = {"query": search_word, "resultset": "catalog", "sort": "popular", "page": 1, "appType": 1, "curr": "rub", "dest": "-1257786", "spp": 30}
    r = requests.get(url, params=params, headers=headers)
    data = r.json()
    total = data.get("data", {}).get("total", 0)
    per_page = 100
    total_pages = ceil(total / per_page)
    all_products = []

    for page in range(1, total_pages + 1):
        params["page"] = page
        params["spp"] = per_page
        r = requests.get(url, params=params, headers=headers)
        products = r.json().get("data", {}).get("products", [])
        if not products:
            break
        remaining = total - len(all_products)
        all_products.extend(products[:remaining])
        if len(all_products) >= total:
            break

    result = []
    for p in all_products:
        sizes = p.get("sizes", [])
        price_info = sizes[0].get("price", {}) if sizes else {}
        result.append({
            "id": p.get("id"),
            "name": p.get("name"),
            "price_basic": price_info.get("basic", 0)/100,
            "price_product": price_info.get("product", 0)/100,
            "rating": p.get("reviewRating") or 0,
            "feedbacks": p.get("feedbacks") or 0,
            "total_quantity": p.get("totalQuantity") or 0
        })
    return result
