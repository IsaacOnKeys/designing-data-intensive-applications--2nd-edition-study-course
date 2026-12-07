def run(m):
    db=m.make_db()
    m.increment(db);m.increment(db)
    assert m.read_counter(db)==2
    m.transfer(db,30)
    assert m.balances(db)=={"A":70,"B":50}
    try: m.transfer(db,10,fail=True)
    except RuntimeError: pass
    else: raise AssertionError("Injected failure should propagate")
    assert m.balances(db)=={"A":70,"B":50}
    try: m.transfer(db,71)
    except m.sqlite3.IntegrityError: pass
    else: raise AssertionError("Overspending should fail")
    assert m.balances(db)=={"A":70,"B":50}
    try: m.transfer(db,-1)
    except ValueError: pass
    else: raise AssertionError("Negative transfer should fail")
    db.close()
