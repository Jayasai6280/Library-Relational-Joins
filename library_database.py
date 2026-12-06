
import sqlite3
import logging
from pathlib import Path

logging.basicConfig(
    filename="library_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DATABASE = "library.db"


def create_database(database=DATABASE):
    if not isinstance(database, (str, Path)):
        raise TypeError("Database path must be a string or Path.")

    if not str(database).strip():
        raise ValueError("Database path cannot be empty.")

    connection = None

    try:
        connection = sqlite3.connect(database)
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Books (
                Book_ID INTEGER PRIMARY KEY,
                Title TEXT NOT NULL,
                Author TEXT,
                Category TEXT
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Members (
                Member_ID INTEGER PRIMARY KEY,
                Member_Name TEXT NOT NULL,
                Email TEXT
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Borrowing (
                Borrow_ID INTEGER PRIMARY KEY,
                Book_ID INTEGER,
                Member_ID INTEGER,
                Borrow_Date TEXT,
                FOREIGN KEY (Book_ID) REFERENCES Books(Book_ID),
                FOREIGN KEY (Member_ID) REFERENCES Members(Member_ID)
            )
        """)

        connection.commit()
        print("Library database and tables created successfully!")

    except (sqlite3.Error, TypeError, ValueError) as error:
        logging.exception("Database creation failed: %s", error)
        raise

    finally:
        if connection:
            connection.close()


if __name__ == "__main__":
    try:
        create_database()
    except (sqlite3.Error, TypeError, ValueError) as error:
        print("Error:", error)
