def run(m):
    c=m.WindowCounter()
    assert [c.ingest(t,a) for t,a in m.EVENTS]==[True,True,True,True,False,True]
    assert c.watermark==16
    assert c.totals=={0:15,10:23,20:7}
    assert c.late==[(4,100)]
    c=m.WindowCounter()
    assert c.watermark is None
    assert c.ingest(10,1)
    assert c.ingest(5,2), "Exactly at watermark is accepted"
    assert not c.ingest(4,9)
    assert c.totals=={0:2,10:1}
