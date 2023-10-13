import pandas as pd
import os
import datetime

class DataManager:
    def __init__(self, db_file="history.csv"):
        self.db_file = db_file

    def append_daily_data(self, products, store_url):
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        
        records = []
        for p in products:
            title = p.get('title')
            for v in p.get('variants', []):
                records.append({
                    "date": today,
                    "store": store_url,
                    "product": title,
                    "sku": v.get("sku", "UNKNOWN"),
                    "price": float(v.get("price", 0)),
                    "available": v.get("available", False)
                })
                
        df = pd.DataFrame(records)
        
        if os.path.exists(self.db_file):
            existing_df = pd.read_csv(self.db_file)
            combined = pd.concat([existing_df, df], ignore_index=True)
            combined.to_csv(self.db_file, index=False)
        else:
            df.to_csv(self.db_file, index=False)
            
        print(f"Saved {len(records)} records to {self.db_file}")

    def get_history_for_sku(self, sku):
        if not os.path.exists(self.db_file):
            return pd.DataFrame()
            
        df = pd.read_csv(self.db_file)
        return df[df['sku'] == sku].sort_values(by="date")
