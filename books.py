import json
import sqlite3
from contextlib import closing
from urllib.request import urlopen


def fetch_books():
    url = (
        "https://openlibrary.org/search.json?title=The%20Lord%20of%20the%20Rings&fields=key,title,author_name,first_publish_year&limit=5"
    )
    with urlopen(url, timeout=20) as response:
        data = json.load(response)
    return data["docs"]


def main():
    books = fetch_books()

    with closing(sqlite3.connect("books.db")) as db:
        with db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    book_id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    author TEXT,
                    publication_year INTEGER
                )
            """)

            for book in books:
                title = book["title"]
                author = ", ".join(book.get("author_name", [])) or "Unknown"
                year = book.get("first_publish_year")

                db.execute(
                    """INSERT OR REPLACE INTO books
                       (book_id, title, author, publication_year)
                       VALUES (?, ?, ?, ?)""",
                    (book["key"], title, author, year),
                )

        rows = db.execute("""
            SELECT title, author, publication_year
            FROM books
            ORDER BY title
        """)

        print("Title | Author | First published")
        for title, author, year in rows:
            print(f"{title} | {author} | {year if year is not None else 'Unknown'}")


if __name__ == "__main__":
    main()