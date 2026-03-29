import pandas as pd
import random
from datetime import datetime, timedelta

# -------- customers --------
customers = []
for i in range(1, 101):
    customers.append({
        "customer_id": i,
        "customer_name": f"Customer_{i}",
        "city": random.choice(["Bangkok", "Chiang Mai", "Phuket"]),
        "signup_date": datetime(2023,1,1) + timedelta(days=random.randint(0,365))
    })

df_customers = pd.DataFrame(customers)


# -------- products --------
products = []
for i in range(1, 51):
    products.append({
        "product_id": i,
        "product_name": f"Product_{i}",
        "category": random.choice(["Clothes", "Electronics", "Food"]),
        "price": random.randint(100, 2000)
    })

df_products = pd.DataFrame(products)


# -------- orders --------
orders = []
for i in range(1, 1001):
    product = random.choice(products)
    quantity = random.randint(1, 5)

    orders.append({
        "order_id": i,
        "customer_id": random.randint(1, 100),
        "product_id": product["product_id"],
        "order_date": datetime(2024,1,1) + timedelta(days=random.randint(0,60)),
        "quantity": quantity,
        "total_price": quantity * product["price"]
    })

df_orders = pd.DataFrame(orders)


# -------- date dimension --------
dates = []
start_date = datetime(2024,1,1)

for i in range(90):
    d = start_date + timedelta(days=i)
    dates.append({
        "date": d,
        "day": d.day,
        "month": d.month,
        "year": d.year
    })

df_dates = pd.DataFrame(dates)

df_customers.to_csv("data/customers.csv", index=False)
df_products.to_csv("data/products.csv", index=False)
df_orders.to_csv("data/orders.csv", index=False)
df_dates.to_csv("data/dates.csv", index=False)

print("Data generated!")