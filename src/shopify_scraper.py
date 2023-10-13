import requests
import time
import random

class ShopifyScraper:
    def __init__(self):
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"
        ]

    def fetch_products(self, base_url, page=1):
        # Shopify exposes products at /products.json
        url = f"{base_url.rstrip('/')}/products.json?page={page}&limit=250"
        headers = {"User-Agent": random.choice(self.user_agents)}
        
        print(f"Scraping {url}...")
        if "mock" in base_url:
            return [{
                "id": 123,
                "title": "Cool Shirt",
                "variants": [{"sku": "SHIRT-01", "price": "19.99", "available": True}]
            }]
            
        try:
            r = requests.get(url, headers=headers, timeout=10)
            if r.status_code == 200:
                data = r.json()
                return data.get("products", [])
            else:
                print(f"Error {r.status_code}")
                return []
        except Exception as e:
            print(f"Request failed: {e}")
            return []

    def get_all_products(self, base_url):
        all_products = []
        page = 1
        while True:
            products = self.fetch_products(base_url, page)
            if not products:
                break
            all_products.extend(products)
            page += 1
            time.sleep(2) # Prevent Cloudflare blocking
        return all_products
