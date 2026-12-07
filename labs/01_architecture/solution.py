import sqlite3

def make_db():
    db=sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE orders(id INTEGER PRIMARY KEY, customer TEXT, amount INTEGER);
        CREATE TABLE summary(customer TEXT PRIMARY KEY, total INTEGER);
        INSERT INTO orders VALUES(1,'A',10),(2,'B',20),(3,'A',30);
        INSERT INTO summary SELECT customer,SUM(amount) FROM orders GROUP BY customer;
    """)
    return db

def source_totals(db):
    return dict(db.execute("SELECT customer,SUM(amount) FROM orders GROUP BY customer"))

def snapshot(db):
    return dict(db.execute("SELECT customer,total FROM summary"))

def refresh_summary(db):
    """Replace snapshot with current source totals without changing orders."""
    # TODO: use a transaction.
    with db:
        db.execute("DELETE FROM summary")
        db.execute("INSERT INTO summary SELECT customer,SUM(amount) FROM orders GROUP BY customer")

if __name__=="__main__":
    db=make_db()
    print("Initial:",source_totals(db),snapshot(db))
    db.execute("INSERT INTO orders VALUES(4,'A',5)")
    db.commit()
    print("After write, source vs snapshot:",source_totals(db),snapshot(db))
    try:
        refresh_summary(db)
        print("After refresh:",snapshot(db))
    except NotImplementedError:
        print("Complete refresh_summary.")
    db.close()
