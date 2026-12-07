EVENTS=[("e1","A",10),("e2","B",20),("e3","A",5),("e2","B",20),("e4","A",-2)]
CORRUPTED_VIEW={"A":12,"B":40,"C":1}

def unsafe_view(events):
    totals={}
    for _,customer,delta in events: totals[customer]=totals.get(customer,0)+delta
    return totals

def rebuild(events):
    # TODO: track event IDs and payloads; aggregate unique events.
    raise NotImplementedError("Complete this TODO")

def differences(expected,observed):
    # TODO: compare union of keys, treating missing values as zero.
    raise NotImplementedError("Complete this TODO")

if __name__=="__main__":
    print("Unsafe replay:",unsafe_view(EVENTS))
    print("Corrupted view:",CORRUPTED_VIEW)
    try:
        expected=rebuild(EVENTS)
        print("Expected:",expected,"mismatches:",differences(expected,CORRUPTED_VIEW))
    except NotImplementedError: print("Complete rebuild and differences.")
