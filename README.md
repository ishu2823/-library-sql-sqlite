# Library Management Database (SQLite)

A small SQL practice project built with SQLite and Python's built-in `sqlite3` module.

## Database design

The data is split into four related tables:

| Table | Purpose |
|---|---|
| `authors` | One row per author |
| `books` | Books, each linked to an author |
| `members` | Library members and their city |
| `loans` | Which member borrowed which book, with loan, due and return dates |

Tables are linked with primary and foreign keys, so each fact is stored once.

## Files

- `library_db.py` - starter script that creates the tables, inserts sample data and runs example queries. The starter database and example queries were provided to me as a learning base.

## SQL topics in the starter script

Joins, subqueries, CTEs, window functions, a view, and an index with a query plan.

## How to run

```
python library_db.py
```

Requires Python 3. No extra installation is needed.
