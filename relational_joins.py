
import sqlite3
import logging
from pathlib import Path

from library_database import DATABASE

logging.basicConfig(
    filename="library_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_join_queries(database=DATABASE):
    if not isinstance(database, (str, Path)):
        raise TypeError("Database path must be a string or Path.")

    if not str(database).strip():
        raise ValueError("Database path cannot be empty.")

    if not Path(database).exists():
        raise FileNotFoundError("Library database not found.")

    connection = None

    queries = {
        "INNER JOIN": """
            SELECT Books.Title, Members.Member_Name, Borrowing.Borrow_Date
            FROM Books
            INNER JOIN Borrowing
                ON Books.Book_ID = Borrowing.Book_ID
            INNER JOIN Members
                ON Borrowing.Member_ID = Members.Member_ID
        """,

        "LEFT OUTER JOIN": """
            SELECT Books.Title, Borrowing.Borrow_ID
            FROM Books
            LEFT JOIN Borrowing
                ON Books.Book_ID = Borrowing.Book_ID
        """,

        "RIGHT OUTER JOIN": """
            SELECT Members.Member_Name, Borrowing.Borrow_ID
            FROM Borrowing
            LEFT JOIN Members
                ON Borrowing.Member_ID = Members.Member_ID
        """,

        "FULL OUTER JOIN": """
            SELECT Books.Book_ID, Books.Title, Borrowing.Borrow_ID
            FROM Books
            LEFT JOIN Borrowing
                ON Books.Book_ID = Borrowing.Book_ID

            UNION ALL

            SELECT Books.Book_ID, Books.Title, Borrowing.Borrow_ID
            FROM Borrowing
            LEFT JOIN Books
                ON Borrowing.Book_ID = Books.Book_ID
            WHERE Books.Book_ID IS NULL
        """
    }

    try:
        connection = sqlite3.connect(database)
        cursor = connection.cursor()

        for join_name, query in queries.items():
            print(f"\n========== {join_name} ==========")

            cursor.execute(query)

            # Count all matching records
            total_records = 0

            while True:
                rows = cursor.fetchmany(10000)

                if not rows:
                    break

                total_records += len(rows)

                # Display only the first 5 records
                if total_records <= 10000:
                    for row in rows[:5]:
                        print(row)

            print("Total matching records:", total_records)

        print("\nAll SQL JOIN queries executed successfully!")

    except Exception as error:
        logging.exception("SQL JOIN query failed: %s", error)
        print("Error:", error)
        raise

    finally:
        if connection:
            connection.close()


if __name__ == "__main__":
    run_join_queries()
