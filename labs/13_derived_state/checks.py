def run(m):
    expected=m.rebuild(m.EVENTS)
    assert expected=={"A":13,"B":20}
    assert m.rebuild(list(reversed(m.EVENTS)))==expected
    assert m.rebuild([])=={}
    assert m.differences(expected,m.CORRUPTED_VIEW)=={"A":(13,12),"B":(20,40),"C":(0,1)}
    assert m.differences(expected,expected)=={}
    assert m.differences({"A":0},{})=={}
    try: m.rebuild([("e","A",1),("e","A",2)])
    except ValueError: pass
    else: raise AssertionError("Conflicting duplicate must not be silently discarded")
