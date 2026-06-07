import pandas as pd
from ingestion.ingest import load_orders, load_customers, load_order_items

def clean_orders(df):
    print("Cleaning orders...")
    df = df.dropna(subset=['order_id', 'customer_id'])
    df = df[df['order_status'] == 'delivered'].copy()
    df['order_purchase_timestamp'] = pd.to_datetime(
        df['order_purchase_timestamp']
    )
    print(f"After cleaning: {df.shape[0]} rows")
    return df

def merge_data():
    print("Starting merge...")
    orders = load_orders()
    customers = load_customers()
    items = load_order_items()

    orders_clean = clean_orders(orders)

    merged = orders_clean.merge(customers, on='customer_id', how='left')
    merged = merged.merge(items, on='order_id', how='left')

    merged['revenue'] = merged['price'] + merged['freight_value']
    merged['order_month'] = merged[
        'order_purchase_timestamp'
    ].dt.to_period('M').astype(str)

    print(f"Final merged shape: {merged.shape[0]} rows")
    return merged