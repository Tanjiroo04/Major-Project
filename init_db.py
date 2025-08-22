import sqlite3

# Connect to database (inside instance folder)
connection = sqlite3.connect("instance/food.db")

with open("schema.sql") as f:
    connection.executescript(f.read())

connection.commit()
connection.close()

print("✅ Database initialized successfully!")
