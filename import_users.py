import csv
import sqlite3

with open("users.csv", newline="", encoding="utf-8-sig") as file:
    users = list(csv.DictReader(file))

db = sqlite3.connect("users.db")

try:
    with db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)

        for user in users:
            db.execute(
                "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                (user["name"], user["email"])
            )

    print("Users saved in the database:")
    for name, email in db.execute("SELECT name, email FROM users"):
        print(f"{name} | {email}")
finally:
    db.close()