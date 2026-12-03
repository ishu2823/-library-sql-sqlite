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
- `my_queries.py` - queries I wrote myself while practicing (see below).

## SQL topics practiced

The starter script demonstrates joins, subqueries, CTEs, window functions, a view, and an index with a query plan.

## Queries I wrote myself

Add one line here for each query you have written and run yourself. For example:

- Listed all members from a given city using `WHERE`.
- Listed each book with its author's name using `JOIN`.
- Found members with more than one loan using `GROUP BY` and `HAVING`.

## How to run

```
python library_db.py
```

Requires Python 3. No extra installation is needed.
