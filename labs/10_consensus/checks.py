def run(m):
    assert m.majority_read({"B":m.REPLICAS["B"],"C":m.REPLICAS["C"]},3)==(2,"new")
    assert m.majority_read({"A":m.REPLICAS["A"],"C":m.REPLICAS["C"]},3)==(2,"new")
    assert m.majority_read(m.REPLICAS,3)==(2,"new")
    assert m.majority_read({"A":(2,"x"),"B":(1,"y"),"C":(1,"y")},5)==(2,"x")
    for r,n in [({"C":(1,"old")},3),({},3),({"A":(1,"x"),"B":(1,"x")},4)]:
        try: m.majority_read(r,n)
        except m.Unavailable: pass
        else: raise AssertionError("Strict majority required")

    assert m.elected({"A":"X","B":"X","C":"Y"},"X",3)
    assert not m.elected({"A":"X","B":"X","C":"Y"},"Y",3)
    assert not m.elected({"A":"X","B":"Y"},"X",3)
    assert not m.elected({"A":"X","B":"X"},"X",4)
