import pytest
import pandas as pd
from pipeline.etl import clean_orders

def test_clean_orders_removes_nulls():
    df = pd.DataFrame({
        'order_id': ['1', None, '3'],
        'customer_id': ['a', 'b', 'c'],
        'order_status': ['delivered', 'delivered', 'delivered'],
        'order_purchase_timestamp': [
            '2023-01-01', '2023-01-02', '2023-01-03'
        ]
    })
    result = clean_orders(df)
    assert result['order_id'].isnull().sum() == 0
    print("✅ Null test passed!")

def test_clean_orders_only_delivered():
    df = pd.DataFrame({
        'order_id': ['1', '2', '3'],
        'customer_id': ['a', 'b', 'c'],
        'order_status': ['delivered', 'cancelled', 'delivered'],
        'order_purchase_timestamp': [
            '2023-01-01', '2023-01-02', '2023-01-03'
        ]
    })
    result = clean_orders(df)
    assert len(result) == 2
    print("✅ Status filter test passed!")