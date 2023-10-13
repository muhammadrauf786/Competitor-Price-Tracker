import os
import argparse
from openai import OpenAI
from dotenv import load_dotenv
from src.shopify_scraper import ShopifyScraper
from src.data_manager import DataManager

load_dotenv()

class PricingAI:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def analyze_strategy(self, sku, df_history):
        if df_history.empty:
            return "No data for this SKU."
            
        if not self.client.api_key:
            return "Mock Analysis: They drop prices on weekends."
            
        # Convert history to simple string format
        history_str = df_history[['date', 'price']].to_string(index=False)
        
        prompt = f"""
        You are an e-commerce pricing analyst. 
        Review the 30-day price history for SKU '{sku}'.
        Can you detect a pricing strategy? (e.g., algorithmic repricing, weekend sales, steady drops).
        
        History:
        {history_str}
        
        Provide a 1-paragraph actionable summary.
        """
        
        try:
            print(f"Analyzing pricing strategy for {sku}...")
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.4
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"LLM Error: {e}"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", type=str, default="http://mock.example.com")
    parser.add_argument("--analyze", type=str, help="SKU to analyze strategy for")
    args = parser.parse_args()

    # Step 1: Scrape & Save
    scraper = ShopifyScraper()
    products = scraper.get_all_products(args.url)
    
    manager = DataManager()
    if products:
        manager.append_daily_data(products, args.url)
    else:
        print("No products found.")
        
    # Step 2: Analyze if requested
    if args.analyze:
        history = manager.get_history_for_sku(args.analyze)
        ai = PricingAI()
        report = ai.analyze_strategy(args.analyze, history)
        
        print(f"\n=== STRATEGY ANALYSIS FOR {args.analyze} ===")
        print(report)
        print("=========================================\n")

if __name__ == "__main__":
    main()
