
import csv
import sqlite3

CSV_FILE = "users.csv"
DATABASE_FILE = "users.db"


def create_database():
    connection = sqlite3.connect(DATABASE_FILE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    connection.commit()
    return connection


def import_users(connection):
    cursor = connection.cursor()
    inserted_count = 0

    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["name"].strip()
            email = row["email"].strip()

            if not name or not email:
                continue

            cursor.execute("""
                INSERT OR IGNORE INTO users (name, email)
                VALUES (?, ?)
            """, (name, email))

            inserted_count += cursor.rowcount

    connection.commit()
    return inserted_count


def display_users(connection):
    cursor = connection.cursor()

    cursor.execute("SELECT id, name, email FROM users")
    users = cursor.fetchall()

    print("\nUSERS STORED IN SQLITE DATABASE")
    print("-" * 50)

    for user in users:
        print(f"ID: {user[0]}")
        print(f"Name: {user[1]}")
        print(f"Email: {user[2]}")
        print("-" * 50)

    print("Total users:", len(users))


def main():
    connection = None

    try:
        connection = create_database()

        inserted = import_users(connection)

        print("New users inserted:", inserted)

        display_users(connection)

        print("\nCSV import completed successfully!")

    except (OSError, KeyError, sqlite3.Error) as error:
        print("Error:", error)

    finally:
        if connection:
            connection.close()


if __name__ == "__main__":
    main()
