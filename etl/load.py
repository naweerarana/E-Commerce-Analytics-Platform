import pandas as pd
from sqlalchemy import create_engine

def load_to_db(df):
    # Hardcoded MySQL connection
    engine = create_engine("mysql+pymysql://root:@localhost/ecommerce_db")

    df.to_sql(
        name="sales",
        con=engine,
        if_exists="replace",
        index=False
    )

    print("✅ Loaded into MySQL successfully")

