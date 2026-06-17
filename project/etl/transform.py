import os
import pandas as pd

def transform(customers, orders, items, products, payments, drop_timestamp=False):
    # Remove duplicates
    customers = customers.drop_duplicates()
    orders = orders.drop_duplicates()
    items = items.drop_duplicates()
    products = products.drop_duplicates()
    payments = payments.drop_duplicates()

    # Merge tables
    sales = orders.merge(items, on="order_id", how="left") \
                  .merge(products, on="product_id", how="left") \
                  .merge(customers, on="customer_id", how="left") \
                  .merge(payments, on="order_id", how="left")

    # Map Brazilian state codes to full names
    state_map = {
        "AC": "Acre","AL": "Alagoas","AM": "Amazonas","AP": "Amapa",
        "BA": "Bahia","CE": "Ceara","DF": "Federal District","ES": "Espirito Santo",
        "GO": "Goias","MA": "Maranhao","MG": "Minas Gerais","MS": "Mato Grosso Do Sul",
        "MT": "Mato Grosso","PA": "Para","PB": "Paraiba","PE": "Pernambuco",
        "PI": "Piaui","PR": "Parana","RJ": "Rio De Janeiro","RN": "Rio Grande Do Norte",
        "RO": "Rondonia","RR": "Roraima","RS": "Rio Grande Do Sul","SC": "Santa Catarina",
        "SE": "Sergipe","SP": "Sao Paulo","TO": "Tocantins"
    }
    if "customer_state" in sales.columns:
        sales["customer_state"] = sales["customer_state"].replace(state_map)

    # Fill missing values
    text_cols = sales.select_dtypes(include=["object"]).columns
    sales[text_cols] = sales[text_cols].fillna("Unknown")

    numeric_cols = ["price", "freight_value", "payment_value", "payment_installments"]
    for col in numeric_cols:
        if col in sales.columns:
            sales[col] = pd.to_numeric(sales[col], errors="coerce").fillna(0)

    # Compute Revenue
    if "price" in sales.columns:
        sales["Revenue"] = sales["price"]
    else:
        sales["Revenue"] = sales.get("payment_value", 0)

    # Optionally drop timestamp column
    if drop_timestamp and "order_purchase_timestamp" in sales.columns:
        sales = sales.drop(columns=["order_purchase_timestamp"])

    # Save cleaned CSV
    os.makedirs("data/cleaned", exist_ok=True)
    sales.to_csv("data/cleaned/final_sales_data.csv", index=False)

    print("✅ Transformation complete")
    print("✅Clean file saved")
    return sales
  

