"""
My own SQL queries on the library database.
Step 1: run library_db.py once so that library.db is created.
Step 2: write each query yourself between the triple quotes, then run:  python my_queries.py
"""
import sqlite3

conn = sqlite3.connect("library.db")
cur = conn.cursor()

def run(title, sql):
    print(f"\n=== {title} ===")
    for row in cur.execute(sql):
        print(row)

# Exercise 1: names of members who live in Vijayawada
run("Exercise 1", """
-- write your query here
SELECT 1;
""")

# Exercise 2: every book title with its author's name (use a JOIN)
run("Exercise 2", """
-- write your query here
SELECT 1;
""")

# Exercise 3: members who borrowed more than one book (GROUP BY + HAVING)
run("Exercise 3", """
-- write your query here
SELECT 1;
""")

conn.close()
