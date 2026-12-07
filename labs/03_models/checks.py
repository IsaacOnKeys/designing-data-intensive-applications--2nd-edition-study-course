def run(m):
    db=m.make_db()
    assert m.customer_orders(db,7)==[(1,"Ada",10),(2,"Ada",20)]
    db.execute("UPDATE customer SET name='Ada Lovelace' WHERE id=7")
    assert m.customer_orders(db,7)==[(1,"Ada Lovelace",10),(2,"Ada Lovelace",20)]
    assert m.customer_orders(db,8)==[(3,"Grace",30)]
    assert m.customer_orders(db,999)==[]
    db.close()
