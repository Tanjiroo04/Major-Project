import sqlite3

# Connect to your database
conn = sqlite3.connect("instance/food.db")
cur = conn.cursor()

# Fetch all items
cur.execute("SELECT id, name, price FROM items")
rows = cur.fetchall()

# Print them
for row in rows:
    print(row)

conn.close()
