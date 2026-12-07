class ReplicatedStore:
    def __init__(self):
        self.leader={}
        self.follower={}
        self.pending=[]
        self.version=0

    def write(self,key,value):
        self.version+=1
        item=(value,self.version)
        self.leader[key]=item
        self.pending.append((key,item))
        return self.version

    def replicate(self):
        for key,item in self.pending:
            self.follower[key]=item
        self.pending.clear()

    def follower_read(self,key):
        return self.follower.get(key,(None,0))

    def session_read(self,key,min_version):
        """Return (value, version, 'follower' or 'leader'); min_version applies to this key."""
        # TODO: select a replica with sufficient version.
        raise NotImplementedError("Complete this TODO")

if __name__=="__main__":
    s=ReplicatedStore()
    s.write("name","old");s.replicate()
    v=s.write("name","new")
    print("Acknowledged:",v,"follower:",s.follower_read("name"))
    try: print("Session read:",s.session_read("name",v))
    except NotImplementedError: print("Complete session_read.")
    s.replicate()
    print("Follower after replication:",s.follower_read("name"))
