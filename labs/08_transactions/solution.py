import sqlite3

def make_db():
    db=sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE counter(value INTEGER);
        INSERT INTO counter VALUES(0);
        CREATE TABLE accounts(name TEXT PRIMARY KEY,balance INTEGER CHECK(balance>=0));
        INSERT INTO accounts VALUES('A',100),('B',20);
    """)
    return db

def read_counter(db):
    return db.execute("SELECT value FROM counter").fetchone()[0]

def unsafe_two_increments(db):
    a=read_counter(db);b=read_counter(db)
    db.execute("UPDATE counter SET value=?",(a+1,))
    db.execute("UPDATE counter SET value=?",(b+1,))
    db.commit()

def balances(db):
    return dict(db.execute("SELECT name,balance FROM accounts"))

def increment(db):
    # TODO: perform the increment without an application-side read.
    with db: db.execute("UPDATE counter SET value=value+1")

def transfer(db,amount,fail=False):
    # TODO: validate amount; transactionally debit, inject failure if requested, credit.
    if amount<=0: raise ValueError("amount must be positive")
    with db:
        db.execute("UPDATE accounts SET balance=balance-? WHERE name='A'",(amount,))
        if fail: raise RuntimeError("Injected failure")
        db.execute("UPDATE accounts SET balance=balance+? WHERE name='B'",(amount,))

if __name__=="__main__":
    db=make_db()
    unsafe_two_increments(db)
    print("Two increments expected: 2; unsafe result:",read_counter(db))
    print("Initial balances:",balances(db))
    try:
        increment(db)
        transfer(db,30)
        print("After atomic increment and transfer:",read_counter(db),balances(db))
    except NotImplementedError: print("Complete increment and transfer.")
    db.close()
