
import sqlite3
import logging
from datetime import date, timedelta

from library_database import create_database, DATABASE

logging.basicConfig(
    filename="library_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def populate_database():
    connection = None

    try:
        create_database()

        connection = sqlite3.connect(DATABASE)
        cursor = connection.cursor()

        cursor.execute("PRAGMA foreign_keys = ON")

        # Insert 1,000 books
        books = [
            (i, f"Library Book {i}", f"Author {i}", "General")
            for i in range(1, 1001)
        ]

        cursor.executemany("""
            INSERT OR IGNORE INTO Books
            (Book_ID, Title, Author, Category)
            VALUES (?, ?, ?, ?)
        """, books)

        # Insert 100,000 members
        members = [
            (i, f"Member {i}", f"member{i}@library.com")
            for i in range(1, 100001)
        ]

        cursor.executemany("""
            INSERT OR IGNORE INTO Members
            (Member_ID, Member_Name, Email)
            VALUES (?, ?, ?)
        """, members)

        connection.commit()

        # Insert 1,000,000 borrowing records in batches
        total_records = 1_000_000
        batch_size = 10000
        start_date = date(2026, 1, 1)

        for start in range(1, total_records + 1, batch_size):
            end = min(start + batch_size, total_records + 1)

            borrowing_records = [
                (
                    borrow_id,
                    ((borrow_id - 1) % 1000) + 1,
                    ((borrow_id - 1) % 100000) + 1,
                    (start_date + timedelta(days=borrow_id % 365)).isoformat()
                )
                for borrow_id in range(start, end)
            ]

            cursor.executemany("""
                INSERT OR IGNORE INTO Borrowing
                (Borrow_ID, Book_ID, Member_ID, Borrow_Date)
                VALUES (?, ?, ?, ?)
            """, borrowing_records)

            connection.commit()

            print(f"Inserted {end - 1} borrowing records")

        print("\nLibrary database populated successfully!")

        for table in ["Books", "Members", "Borrowing"]:
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            print(f"Total {table}: {cursor.fetchone()[0]}")

    except Exception as error:
        logging.exception("Database population failed: %s", error)
        print("Error:", error)
        raise

    finally:
        if connection:
            connection.close()


if __name__ == "__main__":
    populate_database()
