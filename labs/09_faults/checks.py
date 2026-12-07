def run(m):
    s=m.ChargeService()
    try: s.charge("r1",10,True)
    except TimeoutError: pass
    else: raise AssertionError("Expected lost reply")
    assert s.total==10
    assert s.charge("r1",10)==10 and s.total==10
    assert s.charge("r2",5)==15
    assert s.charge("r1",10)==10 and s.total==15
    try: s.charge("r1",11)
    except ValueError: pass
    else: raise AssertionError("ID reuse with different amount must fail")
    assert s.total==15
