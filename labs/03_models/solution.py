import sqlite3
DOCUMENTS=[{"id":1,"customer":{"id":7,"name":"Ada"},"amount":10},
           {"id":2,"customer":{"id":7,"name":"Ada"},"amount":20}]

def make_db():
    db=sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE customer(id INTEGER PRIMARY KEY,name TEXT);
        CREATE TABLE orders(id INTEGER PRIMARY KEY,customer_id INTEGER,amount INTEGER);
        INSERT INTO customer VALUES(7,'Ada'),(8,'Grace');
        INSERT INTO orders VALUES(1,7,10),(2,7,20),(3,8,30);
    """)
    return db

def customer_orders(db,customer_id):
    """List (order_id, customer_name, amount), sorted by order_id."""
    # TODO: parameterized JOIN and WHERE.
    return list(db.execute("SELECT o.id,c.name,o.amount FROM orders o "
        "JOIN customer c ON o.customer_id=c.id WHERE c.id=? ORDER BY o.id",(customer_id,)))

if __name__=="__main__":
    print("Embedded copies:",DOCUMENTS)
    db=make_db()
    db.execute("UPDATE customer SET name='Ada Lovelace' WHERE id=7")
    print("Single source updated:",list(db.execute("SELECT * FROM customer")))
    try: print("Orders after update:",customer_orders(db,7))
    except NotImplementedError: print("Complete JOIN.")
    db.close()
