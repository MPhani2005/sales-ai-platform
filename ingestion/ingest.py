import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

DATA_PATH = "data/"

def load_orders():
    path = f"{DATA_PATH}olist_orders_dataset.csv"
    df = pd.read_csv(path)
    print(f"Orders loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    return df

def load_customers():
    path = f"{DATA_PATH}olist_customers_dataset.csv"
    df = pd.read_csv(path)
    print(f"Customers loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    return df

def load_order_items():
    path = f"{DATA_PATH}olist_order_items_dataset.csv"
    df = pd.read_csv(path)
    print(f"Order items loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    return df