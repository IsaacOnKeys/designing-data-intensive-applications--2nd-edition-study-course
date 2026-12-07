def run(m):
    assert [m.route(k,"range") for k in [0,24,25,49,50,99]]==[0,0,1,1,2,3]
    assert m.route(88,"hash")==m.stable_hash(88)%4
    assert m.count_requests([],"hash")==[0,0,0,0]
    assert m.count_requests(m.RANGE_SKEWED,"range")==[0,0,0,100]
    h=m.count_requests(m.RANGE_SKEWED,"hash")
    assert sum(h)==100 and max(h)<60
    h=m.count_requests(m.HOT_KEY,"hash")
    assert sum(h)==100 and max(h)>=70
