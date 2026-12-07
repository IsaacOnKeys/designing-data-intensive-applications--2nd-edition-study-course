def run(m):
    db=m.make_db()
    before=m.query(db)
    assert "SCAN" in m.plan(db).upper()
    m.add_index(db)
    assert m.query(db)==before and len(before)==25
    assert "SEARCH" in m.plan(db).upper() and "INDEX" in m.plan(db).upper(),m.plan(db)
    indexes=list(db.execute("PRAGMA index_list('events')"))
    columns=[tuple(r[2] for r in db.execute("PRAGMA index_info('"+i[1]+"')")) for i in indexes]
    assert ("tenant_id","ts") in columns
    db.close()
