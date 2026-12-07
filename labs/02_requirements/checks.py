def run(m):
    assert m.percentile([4,1,2,3],50)==2
    assert m.percentile([1],100)==1
    assert m.percentile(m.UNIFORM,99)==20
    assert m.percentile(m.SKEWED,99)==510
    assert m.meets_slo(m.UNIFORM,100)
    assert not m.meets_slo(m.SKEWED,100)
    assert m.meets_slo([10]*99+[500],10)
    for values,p in [([],50),([1],0),([1],101)]:
        try: m.percentile(values,p)
        except ValueError: pass
        else: raise AssertionError("Invalid input must raise ValueError")
