
import sqlite3
import pytest

from relational_joins import run_join_queries


def create_test_database(path, large=False):
    connection = sqlite3.connect(path)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE Books (
            Book_ID INTEGER PRIMARY KEY,
            Title TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE Members (
            Member_ID INTEGER PRIMARY KEY,
            Member_Name TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE Borrowing (
            Borrow_ID INTEGER PRIMARY KEY,
            Book_ID INTEGER,
            Member_ID INTEGER,
            Borrow_Date TEXT
        )
    """)

    if large:
        cursor.executemany(
            "INSERT INTO Books VALUES (?, ?)",
            [(i, f"Book {i}") for i in range(1, 1001)]
        )

        cursor.executemany(
            "INSERT INTO Members VALUES (?, ?)",
            [(i, f"Member {i}") for i in range(1, 10001)]
        )

        cursor.executemany(
            "INSERT INTO Borrowing VALUES (?, ?, ?, ?)",
            [
                (i, ((i - 1) % 1000) + 1,
                 ((i - 1) % 10000) + 1, "2026-01-01")
                for i in range(1, 100001)
            ]
        )

    connection.commit()
    connection.close()


def test_empty_database(tmp_path, capsys):
    database = tmp_path / "empty_library.db"
    create_test_database(database)

    run_join_queries(database)

    output = capsys.readouterr().out
    assert "All SQL JOIN queries executed successfully!" in output


def test_very_large_database(tmp_path, capsys):
    database = tmp_path / "large_library.db"
    create_test_database(database, large=True)

    run_join_queries(database)

    output = capsys.readouterr().out
    assert "All SQL JOIN queries executed successfully!" in output


def test_wrong_type_input():
    with pytest.raises(TypeError):
        run_join_queries(12345)


def test_empty_path():
    with pytest.raises(ValueError):
        run_join_queries("")


def test_missing_database(tmp_path):
    database = tmp_path / "missing.db"

    with pytest.raises(FileNotFoundError):
        run_join_queries(database)


def test_join_results(tmp_path, capsys):
    database = tmp_path / "test_library.db"
    create_test_database(database, large=True)

    run_join_queries(database)

    output = capsys.readouterr().out

    assert "INNER JOIN" in output
    assert "LEFT OUTER JOIN" in output
    assert "RIGHT OUTER JOIN" in output
    assert "FULL OUTER JOIN" in output
