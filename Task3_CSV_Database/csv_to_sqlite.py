
import csv
import sqlite3
from pathlib import Path

# STEP 1: Locate the CSV file
folder = Path(__file__).parent
csv_file = folder / "users.csv"
database_file = folder / "users.db"

# STEP 2: Connect to SQLite database
connection = sqlite3.connect(database_file)
cursor = connection.cursor()

# STEP 3: Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
)
""")

# STEP 4: Read CSV file
with open(csv_file, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    # Check CSV columns
    if not {"name", "email"}.issubset(reader.fieldnames or []):
        raise ValueError("CSV must contain name and email columns")

    # STEP 5: Insert records into database
    for row in reader:
        name = row["name"].strip()
        email = row["email"].strip()

        if name and email:
            cursor.execute("""
                INSERT OR IGNORE INTO users (name, email)
                VALUES (?, ?)
            """, (name, email))

# STEP 6: Save database changes
connection.commit()

# STEP 7: Retrieve saved users
cursor.execute("SELECT * FROM users")
users = cursor.fetchall()

print("Users stored in database:")

for user in users:
    print(user)

# STEP 8: Close database
connection.close()

print("\nCSV import completed successfully!")
