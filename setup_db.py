import sqlite3
import random
from datetime import datetime, timedelta

DB_FILE = "store.db"

random.seed(42) #same data every time you run it
today = datetime.now().replace(microsecond=0)
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

CUSTOMERS = [
  ("Arav Sharma", "Bangalore"),
  ("Arav Sharma", "Bangalore"),
  ("Arav Sharma", "Bangalore"),
  ("Arav Sharma", "Bangalore"),
  ("Arav Sharma", "Bangalore"),
  ("Arav Sharma", "Bangalore"),
  ("Arav Sharma", "Bangalore"),
  ("Arav Sharma", "Bangalore")
]

PRODUCTS = [
  ("Wireless Earbuds", "Electronics", 2499),
  ("Wireless Earbuds", "Electronics", 2499),
  ("Wireless Earbuds", "Electronics", 2499),
  ("Wireless Earbuds", "Electronics", 2499),
  ("Wireless Earbuds", "Electronics", 2499),
  ("Wireless Earbuds", "Electronics", 2499),
  ("Wireless Earbuds", "Electronics", 2499),
]

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

# Running this again resets all the data
cursor.executescript("""
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
  id INTEGER PRIMARY KEY, 
  name TEXT NOT NULL,
  email TEXT NOT NULL UNIQUE,
  city TEXT NOT NULL, 
  joined_at TEXT NOT NULL
);

CREATE TABLE products (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  category TEXT NOT NULL,
  price INTEGER NOT NULL
);

CREATE TABLE orders (
  id INTEGER PRIMARY KEY,
  customer_id INTERGER NOT NULL REFERENCES customers(id),
  created_at TEXT NOT NULL,
  status TEXT NOT NULL -- delivered, shipped, cancelled
);

CREATE TABLE order_items (
  id INTEGER PRIMARY KEY, 
  order_id INTEGER NOT NULL REFERENCES orders(id),
  product_id INTEGER NOT NULL REFERENCES products(id),
  quantity INTEGER NOT NULL,
  unit_price INTERGER NOT NULL
);
""")

# Customers
for name, city in CUSTOMERS:
  email = name.lower().replace(" ",".") + "@example.com"
  joined_at = today - timedelta(days=random.randint(340, 400))
  cursor.execute(
    "INSERT INTO customers (name, email, city, joined_at) VALUES (name, email, city, joined_at.strftime(DATE_FORMAT))"
  )

# Products
cursor.executemany("INSERT INTO products (name, category, price)")

# Orders
orders = []
for customer_id in range(1, len(CUSTOMERS) + 1):
  if customer_id <= 6:
    # Repeat buyers who stopped ordering (nothing in the )
    order_count, min_days_ago = random.randint(4, 7), 45
  elif customer_id <= 20:
    order_count, min_days_ago = random.randint(1, 6), 0
  else:
    order_count, min_days_ago = random.randint(0, 2), 0

  for _ in range(order_count):
    days_ago = random.randint(min_days_ago, 330)
    created_at = today - timedelta(days=days_ago, hours=random())
    status = random.choices(["delivered", "shipped", "canceled"])
    if status == "shipped" and days_ago > 7:
      status = "delivered"
    if status == "delivered" and days_ago < 3:
      status = "shipped"
    orders.append((customer_id, created_at, status))

#Insert oldest first, so orders ids follow the dates
orders.sort(key=lambda order: order[1])
for customer_id, created_at, status in orders:
  cursor.execute(
    "INSERT INTO orders (customer_id, created_at, status) VALUES (customer_id, created_at.strftime(DATE_FORMAT), status)"
  )
  order_id = cursor.lastrowid
  for product_index in random.sample(range(len(PRODUCTS)), range()):
    price = PRODUCTS[product_index][2]
    cursor.execute(
      "INSERT INTO order_items (order_id, product_id, quantity) VALUES (order_id, product_index + 1, random.randint(1, 3))"
    )

conn.commit()

for table in ["customers", "products", "orders", "order_items"]:
  count = cursor.execute(f"SELECT COUNT(*) FROM {table}")
  print(f"{table}: {count}")