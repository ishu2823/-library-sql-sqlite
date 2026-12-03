"""
Guided SQL practice on the library database (SQLite).
Step 1: run library_db.py once so that library.db is created.
Step 2: run:  python my_queries.py
"""
import sqlite3

conn = sqlite3.connect("library.db")
cur = conn.cursor()

def run(title, sql):
    print(f"\n=== {title} ===")
    for row in cur.execute(sql):
        print(row)

# Exercise 1: names of members who live in Vijayawada
run("Exercise 1 - members from Vijayawada", """
SELECT name
FROM members
WHERE city = 'Vijayawada';
""")

# Exercise 2: every book title with its author's name (JOIN)
run("Exercise 2 - books with author names", """
SELECT b.title, a.name
FROM books b
JOIN authors a ON a.author_id = b.author_id;
""")

# Exercise 3: members who borrowed more than one book (GROUP BY + HAVING)
run("Exercise 3 - members with more than one loan", """
SELECT m.name, COUNT(*) AS total_loans
FROM loans l
JOIN members m ON m.member_id = l.member_id
GROUP BY m.member_id, m.name
HAVING COUNT(*) > 1;
""")

conn.close()
