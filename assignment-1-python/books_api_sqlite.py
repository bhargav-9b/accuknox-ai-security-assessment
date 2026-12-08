
import requests
import sqlite3

API_URL = "https://openlibrary.org/search.json?q=python&limit=10"


def fetch_books():
    response = requests.get(API_URL, timeout=20)
    response.raise_for_status()
    data = response.json()
    return data.get("docs", [])


def create_database():
    connection = sqlite3.connect("books.db")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER
        )
    """)

    connection.commit()
    return connection


def store_books(connection, books):
    cursor = connection.cursor()

    for book in books:
        title = book.get("title")
        authors = book.get("author_name", [])
        author = ", ".join(authors) if authors else "Unknown"
        year = book.get("first_publish_year")

        if title:
            cursor.execute("""
                INSERT INTO books (title, author, publication_year)
                VALUES (?, ?, ?)
            """, (title, author, year))

    connection.commit()


def display_books(connection):
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, title, author, publication_year
        FROM books
    """)

    print("\nBOOKS STORED IN SQLITE DATABASE")
    print("-" * 60)

    for book_id, title, author, year in cursor.fetchall():
        print(f"ID: {book_id}")
        print(f"Title: {title}")
        print(f"Author: {author}")
        print(f"Publication Year: {year}")
        print("-" * 60)


def main():
    connection = None

    try:
        print("Fetching books from API...")

        books = fetch_books()
        print("Books fetched:", len(books))

        connection = create_database()
        store_books(connection, books)
        display_books(connection)

        print("\nTask completed successfully!")

    except requests.RequestException as error:
        print("API Error:", error)

    except sqlite3.Error as error:
        print("Database Error:", error)

    finally:
        if connection:
            connection.close()


if __name__ == "__main__":
    main()
