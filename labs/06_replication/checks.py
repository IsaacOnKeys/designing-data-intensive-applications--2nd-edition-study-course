def run(m):
    s=m.ReplicatedStore()
    v1=s.write("name","old");s.replicate()
    assert s.session_read("name",v1)==("old",v1,"follower")
    v2=s.write("name","new")
    assert s.session_read("name",v2)==("new",v2,"leader")
    assert s.session_read("name",v1)==("old",v1,"follower")
    s.replicate()
    assert s.session_read("name",v2)==("new",v2,"follower")
    assert s.session_read("missing",0)==(None,0,"follower")
    try: s.session_read("name",v2+1)
    except ValueError: pass
    else: raise AssertionError("Cannot promise future version")
