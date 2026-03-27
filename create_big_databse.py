import sqlite3
import random
from datetime import datetime, timedelta

conn = sqlite3.connect("big_test.db")
cursor = conn.cursor()

# ------------------ TABLES ------------------

cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    city TEXT,
    signup_date TEXT
)
""")

cursor.execute("""
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    category TEXT,
    price REAL
)
""")

cursor.execute("""
CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    order_date TEXT,
    total_amount REAL,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
""")

cursor.execute("""
CREATE TABLE order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY(order_id) REFERENCES orders(id),
    FOREIGN KEY(product_id) REFERENCES products(id)
)
""")

cursor.execute("""
CREATE TABLE payments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    payment_method TEXT,
    payment_status TEXT,
    FOREIGN KEY(order_id) REFERENCES orders(id)
)
""")

# ------------------ DATA ------------------

names = ["Arnav", "Rahul", "Priya", "Amit", "Sneha", "Rohit", "Anjali"]
cities = ["Mumbai", "Delhi", "Kolkata", "Bangalore", "Chennai"]

# Users
for _ in range(200):
    name = random.choice(names)
    email = f"{name.lower()}{random.randint(1,999)}@gmail.com"
    city = random.choice(cities)
    signup_date = datetime.now() - timedelta(days=random.randint(1, 1000))

    cursor.execute("""
    INSERT INTO users (name, email, city, signup_date)
    VALUES (?, ?, ?, ?)
    """, (name, email, city, signup_date.strftime("%Y-%m-%d")))

# Products
products = [
    ("Laptop", "Electronics", 80000),
    ("Phone", "Electronics", 30000),
    ("Tablet", "Electronics", 20000),
    ("Headphones", "Accessories", 2000),
    ("Keyboard", "Accessories", 1500),
    ("Mouse", "Accessories", 800),
    ("Monitor", "Electronics", 15000),
    ("Printer", "Electronics", 10000)
]

for p in products:
    cursor.execute("INSERT INTO products (name, category, price) VALUES (?, ?, ?)", p)

# Orders + Order Items + Payments
for _ in range(500):
    user_id = random.randint(1, 200)
    order_date = datetime.now() - timedelta(days=random.randint(1, 365))

    total_amount = 0
    cursor.execute("""
    INSERT INTO orders (user_id, order_date, total_amount)
    VALUES (?, ?, ?)
    """, (user_id, order_date.strftime("%Y-%m-%d"), 0))

    order_id = cursor.lastrowid

    # Add items
    for _ in range(random.randint(1, 5)):
        product_id = random.randint(1, len(products))
        quantity = random.randint(1, 3)

        cursor.execute("SELECT price FROM products WHERE id=?", (product_id,))
        price = cursor.fetchone()[0]

        total_amount += price * quantity

        cursor.execute("""
        INSERT INTO order_items (order_id, product_id, quantity)
        VALUES (?, ?, ?)
        """, (order_id, product_id, quantity))

    # Update total
    cursor.execute("UPDATE orders SET total_amount=? WHERE id=?", (total_amount, order_id))

    # Payment
    cursor.execute("""
    INSERT INTO payments (order_id, payment_method, payment_status)
    VALUES (?, ?, ?)
    """, (
        order_id,
        random.choice(["UPI", "Card", "Cash"]),
        random.choice(["Success", "Pending", "Failed"])
    ))

conn.commit()
conn.close()

print("🔥 Big database 'big_test.db' created successfully!")