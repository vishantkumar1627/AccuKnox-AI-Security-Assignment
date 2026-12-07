
import requests
import sqlite3



url = "https://openlibrary.org/search.json?q=python&limit=5"

response = requests.get(url, timeout=15)
response.raise_for_status()

data = response.json()
books = data["docs"]

print("Books fetched:", len(books))




connection = sqlite3.connect("books.db")

cursor = connection.cursor()




cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_key TEXT UNIQUE,
    title TEXT,
    author TEXT,
    published_year INTEGER
)
""")




for book in books:

    book_key = book.get("key")
    title = book.get("title", "Unknown")

    authors = book.get("author_name", [])
    author = ", ".join(authors)

    year = book.get("first_publish_year")

    cursor.execute("""
        INSERT OR IGNORE INTO books
        (book_key, title, author, published_year)
        VALUES (?, ?, ?, ?)
    """, (book_key, title, author, year))




connection.commit()




cursor.execute("SELECT * FROM books")

saved_books = cursor.fetchall()




print("\nBooks stored in SQLite database:")

for book in saved_books:
    print(book)




connection.close()

print("\nTask completed successfully!")
