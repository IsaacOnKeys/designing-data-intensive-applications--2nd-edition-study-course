def run(m):
    assert m.read_v1(m.V2)=={"id":1,"amount":25}
    assert m.read_v2(m.V1)=={"id":1,"amount":25,"currency":"EUR"}
    assert m.read_v2(m.V2)=={"id":1,"amount":25,"currency":"USD"}
    assert m.read_v2('{"id":2,"amount":0,"other":true}')=={"id":2,"amount":0,"currency":"EUR"}
    try: m.read_v2(m.RENAMED)
    except KeyError: pass
    else: raise AssertionError("Renamed required field should not be silently accepted")
