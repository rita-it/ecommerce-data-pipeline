import os
from dotenv import load_dotenv

import pandas as pd
from sqlalchemy import create_engine

# connect DB
load_dotenv()
engine = create_engine(os.getenv("DB_URL"))

# load data
df_customers = pd.read_csv("data/customers.csv")
df_products = pd.read_csv("data/products.csv")
df_orders = pd.read_csv("data/orders.csv")
df_dates = pd.read_csv("data/dates.csv")

# load to database
df_customers.to_sql("dim_customers", engine, if_exists="replace", index=False)
df_products.to_sql("dim_products", engine, if_exists="replace", index=False)
df_orders.to_sql("fact_orders", engine, if_exists="replace", index=False)
df_dates.to_sql("dim_date", engine, if_exists="replace", index=False)

print("Data loaded successfully")
