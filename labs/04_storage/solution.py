import sqlite3
QUERY="SELECT id,amount FROM events WHERE tenant_id=? AND ts>=? ORDER BY ts,id"
def make_db():
    db=sqlite3.connect(":memory:")
    db.execute("CREATE TABLE events(id INTEGER PRIMARY KEY,tenant_id INTEGER,ts INTEGER,amount INTEGER)")
    db.executemany("INSERT INTO events VALUES(?,?,?,?)",((i,i%20,i,i%97) for i in range(10000)))
    return db

def query(db):
    return list(db.execute(QUERY,(3,9500)))

def plan(db):
    return " | ".join(r[3] for r in db.execute("EXPLAIN QUERY PLAN "+QUERY,(3,9500)))

def add_index(db):
    # TODO: CREATE INDEX for equality followed by range.
    db.execute("CREATE INDEX idx_events_tenant_ts ON events(tenant_id,ts)")

if __name__=="__main__":
    db=make_db()
    before=query(db)
    print("Before:",plan(db),"matches:",len(before))
    try:
        add_index(db)
        print("After:",plan(db),"same result:",before==query(db))
    except NotImplementedError: print("Complete add_index.")
    db.close()
