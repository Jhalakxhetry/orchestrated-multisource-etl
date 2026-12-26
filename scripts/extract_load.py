import csv, getpass, json, os
import psycopg2, requests

password = os.getenv("DB_PASSWORD") or getpass.getpass("DB password: ")

with open("data/customers.csv") as f:
    customers = [(r["customer_id"], r["name"], r["city"]) for r in csv.DictReader(f)]

r = requests.get("https://fakestoreapi.com/products", timeout = 30)
r.raise_for_status()
products = [(p["id"], p["title"], p["price"]) for p in r.json()]

with open("data/orders.json") as f:
    orders = [(o["order_id"], o["customer_id"], o["product_id"], o["quantity"])
              for o in json.load(f)]

conn = psycopg2.connect(host="localhost", port=5434, dbname="etl_db",
                        user ="etl_user", password=password)
with conn, conn.cursor() as cur:
    for table, rows in [("customers", customers), ("products", products), ("orders",orders)]:
        cur.execute(f"TRUNCATE raw.{table}")
        marks = ",".join(["%s"] * len(rows[0]))
        cur.executemany(f"INSERT INTO raw.{table} VALUES ({marks})", rows)
        print(table, len(rows),"rows loaded")
conn.close()

