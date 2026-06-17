from etl.extract import extract
from etl.transform import transform
from etl.load import load_to_db

def main():
    customers, orders, items, payments, products = extract()

    sales = transform(
        customers,
        orders,
        items,
        products,
        payments
    )

    load_to_db(sales)

    print("ETL Completed Successfully")

if __name__ == "__main__":
    main()