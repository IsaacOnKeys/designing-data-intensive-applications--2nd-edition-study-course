class ChargeService:
    def __init__(self):
        self.total=0
        self.requests={}
    def unsafe_charge(self,amount,lose_reply=False):
        self.total+=amount
        if lose_reply: raise TimeoutError("reply lost after commit")
        return self.total
    def charge(self,request_id,amount,lose_reply=False):
        """Return total immediately after this distinct request first committed."""
        # TODO: look up request ID; validate its payload; apply and remember only new requests.
        raise NotImplementedError("Complete this TODO")

if __name__=="__main__":
    s=ChargeService()
    try: s.unsafe_charge(10,True)
    except TimeoutError: print("Reply lost; server total:",s.total)
    s.unsafe_charge(10)
    print("Unsafe retry total:",s.total)
    s=ChargeService()
    try:
        try: s.charge("r1",10,True)
        except TimeoutError: pass
        print("Safe retry:",s.charge("r1",10),"total:",s.total)
    except NotImplementedError: print("Complete charge.")
