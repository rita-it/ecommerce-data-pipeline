# ...existing code...
import os
from dotenv import load_dotenv

import pandas as pd
from sqlalchemy import create_engine


def main():
    load_dotenv()
    engine = create_engine(os.getenv("DB_URL"))

    # โหลด raw tables
    orders = pd.read_sql("SELECT * FROM fact_orders", engine, parse_dates=["order_date"])
    products = pd.read_sql("SELECT * FROM dim_products", engine)
    customers = pd.read_sql("SELECT * FROM dim_customers", engine)
    dates = pd.read_sql("SELECT * FROM dim_date",engine)
    # join data
    df = orders.merge(products, on="product_id", how="left")
    df = df.merge(customers, on="customer_id", how="left")

    # create metric
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(0)
    df["price"] = pd.to_numeric(df["price"], errors="coerce").fillna(0)
    df["revenue"] = df["quantity"] * df["price"]

    # fact: daily revenue
    df["order_date"] = pd.to_datetime(df["order_date"])
    daily = (
        df.assign(order_day=df["order_date"].dt.date)
          .groupby("order_day", as_index=False)
          .agg(revenue=("revenue", "sum"), orders=("order_id", "nunique"))
    )

    # customer summary
    customer_summary = (
        df.groupby("customer_id", as_index=False)
          .agg(
              total_revenue=("revenue", "sum"),
              total_orders=("order_id", "nunique"),
              avg_order_value=("revenue", "mean"),
              first_order_date=("order_date", "min"),
              last_order_date=("order_date", "max"),
          )
    )

    # write back to Postgres
    daily.rename(columns={"order_day": "order_date"}, inplace=True)
    daily.to_sql("fact_daily_revenue", engine, if_exists="replace", index=False)
    customer_summary.to_sql("customer_summary", engine, if_exists="replace", index=False)

    print("Wrote tables: fact_daily_revenue, customer_summary")

if __name__ == "__main__":
    main()
# ...existing code...