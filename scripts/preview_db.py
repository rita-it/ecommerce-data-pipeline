from dotenv import load_dotenv
from sqlalchemy import create_engine
import os, pandas as pd
load_dotenv()
engine = create_engine(os.getenv("DB_URL"))
print(pd.read_sql("SELECT * FROM fact_daily_revenue LIMIT 5", engine))
print(pd.read_sql("SELECT * FROM customer_summary LIMIT 5", engine))