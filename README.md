
# Library Relational Joins Queries

## Project Description
This project implements SQL relational joins for a Library Management System. It connects book, member, and borrowing records using SQL INNER JOIN and OUTER JOIN queries.

## Objectives
- Create relational database tables.
- Store library books and member information.
- Insert one million borrowing records.
- Execute INNER JOIN and OUTER JOIN queries.
- Test SQL queries with different input conditions.
- Handle errors and invalid inputs.

## Technologies Used
- Python
- SQLite
- SQL
- Pytest

## Database Tables
1. Books - Stores book details.
2. Members - Stores library member details.
3. Borrowing - Stores borrowing transactions.

## SQL JOIN Operations
- INNER JOIN: Retrieves matching records from related tables.
- LEFT OUTER JOIN: Retrieves all records from the left table and matching records from the right table.
- RIGHT OUTER JOIN: Retrieves all records from the right table and matching records from the left table.
- FULL OUTER JOIN: Retrieves matching and non-matching records from both tables.

SQLite compatibility note: RIGHT and FULL OUTER JOIN operations are implemented using equivalent LEFT JOIN and UNION ALL queries.

## Large Dataset
- 1,000 books.
- 100,000 members.
- 1,000,000 borrowing records.

## Project Files
- library_database.py - Creates database tables.
- populate_database.py - Inserts large library datasets.
- relational_joins.py - Executes SQL JOIN queries.
- test_relational_joins.py - Automated test cases.
- library.db - SQLite database.
- README.md - Project documentation.

## Error Handling
The project includes input validation, exception handling, and error logging to handle missing databases, empty paths, and invalid input types.

## Edge Case Testing
Automated tests cover:
1. Empty database.
2. Very large database.
3. Wrong-type input.
4. Empty path.
5. Missing database.
6. SQL JOIN results.

## How to Run

Create database and insert records:

    python populate_database.py

Execute SQL JOIN queries:

    python relational_joins.py

Run automated tests:

    python -m pytest -v

## Expected Outcome
Successfully execute relational SQL JOIN queries on large library datasets and retrieve connected information about books, members, and borrowing records.
