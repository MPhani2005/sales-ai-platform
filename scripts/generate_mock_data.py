import os
import pandas as pd
import numpy as np

def main():
    print("🚀 Generating realistic mock dataset...")
    # Paths
    data_dir = "data"
    customers_path = os.path.join(data_dir, "olist_customers_dataset.csv")
    orders_path = os.path.join(data_dir, "olist_orders_dataset.csv")
    items_path = os.path.join(data_dir, "olist_order_items_dataset.csv")

    if not os.path.exists(customers_path):
        print(f"❌ Error: {customers_path} does not exist.")
        return

    # Load customers
    customers_df = pd.read_csv(customers_path)
    print(f"Loaded {len(customers_df)} customers from database.")

    # Generate 150 orders
    num_orders = 150
    np.random.seed(42)  # For reproducibility

    # Sample distinct customer records
    sampled_customers = customers_df.sample(n=num_orders, replace=False)
    customer_ids = sampled_customers['customer_id'].tolist()

    # Generate order statuses (mostly delivered, some shipped or canceled)
    order_ids = [f"order_{i+1}" for i in range(num_orders)]
    statuses = ['delivered'] * 140 + ['shipped'] * 6 + ['canceled'] * 4

    start_date = pd.to_datetime('2017-01-01')
    end_date = pd.to_datetime('2017-12-31')
    random_dates = start_date + (end_date - start_date) * np.random.rand(num_orders)
    random_dates = pd.to_datetime(random_dates).sort_values()
    dates_str = [d.strftime('%Y-%m-%d %H:%M:%S') for d in random_dates]

    orders_df = pd.DataFrame({
        'order_id': order_ids,
        'customer_id': customer_ids,
        'order_status': statuses,
        'order_purchase_timestamp': dates_str
    })
    orders_df.to_csv(orders_path, index=False)
    print(f"✅ Saved {len(orders_df)} orders to {orders_path}.")

    # Generate order items for each order
    items_list = []
    for i, order_id in enumerate(order_ids):
        # 85% of orders have 1 item, 15% have 2 items
        num_items = np.random.choice([1, 2], p=[0.85, 0.15])
        for item_idx in range(1, num_items + 1):
            product_id = f"prod_{np.random.randint(100, 500)}"
            price = round(float(np.random.uniform(15.0, 350.0)), 2)
            freight = round(float(np.random.uniform(5.0, 45.0)), 2)
            items_list.append({
                'order_id': order_id,
                'order_item_id': item_idx,
                'product_id': product_id,
                'price': price,
                'freight_value': freight
            })

    items_df = pd.DataFrame(items_list)
    items_df.to_csv(items_path, index=False)
    print(f"✅ Saved {len(items_df)} order items to {items_path}.")
    print("🎉 Mock generation complete! Now you should run the ETL pipeline.")

if __name__ == "__main__":
    main()
