def run(m):
    db=m.make_db()
    db.execute("INSERT INTO orders VALUES(4,'A',5)")
    db.execute("INSERT INTO orders VALUES(5,'C',7)")
    db.commit()
    assert m.snapshot(db)=={"A":40,"B":20}
    before=list(db.execute("SELECT * FROM orders ORDER BY id"))
    m.refresh_summary(db)
    assert m.snapshot(db)=={"A":45,"B":20,"C":7}
    assert list(db.execute("SELECT * FROM orders ORDER BY id"))==before
    db.execute("DELETE FROM orders")
    db.commit()
    m.refresh_summary(db)
    assert m.snapshot(db)=={}, "Refresh must remove stale groups"
    db.close()
