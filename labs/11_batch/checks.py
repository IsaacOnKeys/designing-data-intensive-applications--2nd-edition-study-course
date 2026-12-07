def run(m):
    assert m.reduce_partition([("A",10),("B",2),("A",-3)])=={"A":7,"B":2}
    assert m.pipeline(m.INPUT)=={"A":43,"B":28,"C":10}
    assert m.pipeline(m.INPUT,1)==m.pipeline(m.INPUT,4)
    assert m.pipeline([[],[]])=={}
    assert m.pipeline([[("x",1)],[("x",2)]])=={"x":3}
