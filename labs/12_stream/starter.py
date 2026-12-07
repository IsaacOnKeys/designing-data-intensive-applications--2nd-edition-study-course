class WindowCounter:
    def __init__(self,width=10,lag=5):
        self.width=width
        self.lag=lag
        self.max_seen=None
        self.totals={}
        self.late=[]
    @property
    def watermark(self):
        return None if self.max_seen is None else self.max_seen-self.lag
    def ingest(self,event_time,amount):
        # TODO: validate timestamp, reject late events, compute window start, update state.
        raise NotImplementedError("Complete this TODO")

EVENTS=[(2,10),(13,20),(9,5),(21,7),(4,100),(16,3)]
if __name__=="__main__":
    print("Arrivals (event_time,amount):",EVENTS)
    c=WindowCounter()
    try:
        for t,a in EVENTS: print(t,"accepted:",c.ingest(t,a),"watermark:",c.watermark)
        print("Totals:",c.totals,"late:",c.late)
    except NotImplementedError: print("Complete ingest.")
