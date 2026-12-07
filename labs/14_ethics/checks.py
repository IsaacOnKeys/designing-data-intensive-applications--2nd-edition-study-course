def run(m):
    assert m.false_positive_rates(m.ROWS)=={"A":0.25,"B":0.75,"C":None}
    assert m.false_positive_rates([])=={}
    assert m.false_positive_rates([("x",0,0)])=={"x":0.0}
    assert m.false_positive_rates([("x",0,1),("x",1,0),("x",1,1)])=={"x":1.0}
