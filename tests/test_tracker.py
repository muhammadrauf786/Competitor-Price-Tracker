import pytest
from src.shopify_scraper import ShopifyScraper

def test_scraper_mock():
    scraper = ShopifyScraper()
    products = scraper.fetch_products("http://mock.example.com")
    assert len(products) == 1
    assert products[0]['title'] == "Cool Shirt"
