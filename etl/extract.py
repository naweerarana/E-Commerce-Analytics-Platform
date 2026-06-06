import pandas as pd

def extract():

    customers = pd.read_csv(
        "data/raw/olist_customers_dataset.csv"
    )

    orders = pd.read_csv(
        "data/raw/olist_orders_dataset.csv"
    )

    items = pd.read_csv(
        "data/raw/olist_order_items_dataset.csv"
    )

    payments = pd.read_csv(
        "data/raw/olist_order_payments_dataset.csv"
    )

    products = pd.read_csv(
        "data/raw/olist_products_dataset.csv"
    )

    return customers, orders, items, payments, products