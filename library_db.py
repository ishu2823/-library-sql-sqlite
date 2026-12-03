"""
Library Management Database - SQLite mini project
Covers: normalized schema (3NF), joins, subqueries, CTEs,
window functions, views, indexes and query-plan comparison.
Run:  python library_db.py
"""
import sqlite3

conn = sqlite3.connect("library.db")
cur = conn.cursor()
cur.executescript("""
DROP VIEW  IF EXISTS overdue_loans;
DROP TABLE IF EXISTS loans;
DROP TABLE IF EXISTS books;
DROP TABLE IF EXISTS members;
DROP TABLE IF EXISTS authors;

-- Normalized schema: every table stores one kind of fact, linked by keys
CREATE TABLE authors (
    author_id INTEGER PRIMARY KEY,
    name      TEXT NOT NULL
);
CREATE TABLE books (
    book_id   INTEGER PRIMARY KEY,
    title     TEXT NOT NULL,
    genre     TEXT NOT NULL,
    author_id INTEGER NOT NULL REFERENCES authors(author_id)
);
CREATE TABLE members (
    member_id INTEGER PRIMARY KEY,
    name      TEXT NOT NULL,
    city      TEXT
);
CREATE TABLE loans (
    loan_id     INTEGER PRIMARY KEY,
    book_id     INTEGER NOT NULL REFERENCES books(book_id),
    member_id   INTEGER NOT NULL REFERENCES members(member_id),
    loan_date   TEXT NOT NULL,
    due_date    TEXT NOT NULL,
    return_date TEXT
);
""")

cur.executemany("INSERT INTO authors VALUES (?,?)", [
    (1, "R. K. Narayan"), (2, "Chetan Bhagat"), (3, "A. P. J. Abdul Kalam"), (4, "Ruskin Bond")])
cur.executemany("INSERT INTO books VALUES (?,?,?,?)", [
    (1, "Malgudi Days", "Fiction", 1), (2, "The Guide", "Fiction", 1),
    (3, "Five Point Someone", "Fiction", 2), (4, "2 States", "Romance", 2),
    (5, "Wings of Fire", "Biography", 3), (6, "Ignited Minds", "Non-fiction", 3),
    (7, "The Blue Umbrella", "Fiction", 4), (8, "Room on the Roof", "Fiction", 4)])
cur.executemany("INSERT INTO members VALUES (?,?,?)", [
    (1, "Asha", "Vijayawada"), (2, "Ravi", "Guntur"), (3, "Meena", "Vijayawada"), (4, "Kiran", "Vizag")])
cur.executemany("INSERT INTO loans VALUES (?,?,?,?,?,?)", [
    (1, 1, 1, "2026-01-05", "2026-01-19", "2026-01-18"),
    (2, 2, 1, "2026-01-10", "2026-01-24", "2026-02-02"),
    (3, 5, 2, "2026-01-12", "2026-01-26", "2026-01-25"),
    (4, 3, 3, "2026-02-01", "2026-02-15", None),
    (5, 5, 3, "2026-02-03", "2026-02-17", "2026-02-16"),
    (6, 7, 4, "2026-02-10", "2026-02-24", None),
    (7, 4, 1, "2026-02-14", "2026-02-28", "2026-02-27"),
    (8, 1, 2, "2026-03-01", "2026-03-15", "2026-03-20")])
conn.commit()

def show(title, sql):
    print(f"\n=== {title} ===")
    for row in cur.execute(sql):
        print(row)

# 1. JOIN: which member borrowed which book, with author
show("1. JOIN - loans with member, book and author", """
SELECT m.name AS member, b.title, a.name AS author, l.loan_date
FROM loans l
JOIN members m ON m.member_id = l.member_id
JOIN books   b ON b.book_id   = l.book_id
JOIN authors a ON a.author_id = b.author_id
ORDER BY l.loan_date;""")

# 2. LEFT JOIN: books that were never borrowed
show("2. LEFT JOIN - books never borrowed", """
SELECT b.title
FROM books b
LEFT JOIN loans l ON l.book_id = b.book_id
WHERE l.loan_id IS NULL;""")

# 3. SUBQUERY: members who borrowed more than the average number of loans
show("3. SUBQUERY - members with above-average loans", """
SELECT m.name, COUNT(*) AS total_loans
FROM loans l JOIN members m ON m.member_id = l.member_id
GROUP BY m.member_id
HAVING COUNT(*) > (SELECT AVG(c) FROM (SELECT COUNT(*) AS c FROM loans GROUP BY member_id));""")

# 4. CTE: loans per author
show("4. CTE - total loans per author", """
WITH author_loans AS (
    SELECT a.name AS author, COUNT(l.loan_id) AS loans
    FROM authors a
    JOIN books b ON b.author_id = a.author_id
    LEFT JOIN loans l ON l.book_id = b.book_id
    GROUP BY a.author_id
)
SELECT author, loans FROM author_loans ORDER BY loans DESC;""")

# 5. WINDOW FUNCTION: rank members by loans, and running total of loans by date
show("5a. WINDOW - rank members by number of loans", """
SELECT m.name, COUNT(*) AS loans,
       RANK() OVER (ORDER BY COUNT(*) DESC) AS rnk
FROM loans l JOIN members m ON m.member_id = l.member_id
GROUP BY m.member_id;""")
show("5b. WINDOW - running total of loans over time", """
SELECT loan_date,
       COUNT(*) OVER (ORDER BY loan_date) AS running_total
FROM loans;""")

# 6. VIEW: late or still-unreturned loans
cur.execute("""
CREATE VIEW overdue_loans AS
SELECT l.loan_id, m.name AS member, b.title, l.due_date, l.return_date
FROM loans l
JOIN members m ON m.member_id = l.member_id
JOIN books   b ON b.book_id   = l.book_id
WHERE l.return_date IS NULL OR l.return_date > l.due_date;""")
show("6. VIEW - overdue_loans", "SELECT * FROM overdue_loans;")

# 7. INDEX + query plan before and after
q = "SELECT * FROM loans WHERE member_id = 1"
print("\n=== 7. QUERY PLAN before index ===")
for row in cur.execute("EXPLAIN QUERY PLAN " + q): print(row)
cur.execute("CREATE INDEX idx_loans_member ON loans(member_id)")
print("=== QUERY PLAN after index ===")
for row in cur.execute("EXPLAIN QUERY PLAN " + q): print(row)

conn.close()
