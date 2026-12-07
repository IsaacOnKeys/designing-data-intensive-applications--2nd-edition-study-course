class Unavailable(Exception): pass
REPLICAS={"A":(2,"new"),"B":(2,"new"),"C":(1,"old")}

def majority_read(responses,replica_count):
    # TODO: require strict majority and choose highest version.
    if len(responses)<=replica_count//2: raise Unavailable("no majority")
    return max(responses.values(),key=lambda item:item[0])

def elected(votes,candidate,replica_count):
    """Fixed term: each known replica may cast exactly one vote."""
    return sum(vote==candidate for vote in votes.values())>replica_count//2

if __name__=="__main__":
    print("Replica states:",REPLICAS)
    print("One stale replica:",REPLICAS["C"])
    print("Write quorum {A,B}; read quorum {B,C}; intersection {B}.")
    try: print("Majority read:",majority_read({"B":REPLICAS["B"],"C":REPLICAS["C"]},3))
    except NotImplementedError: print("Complete majority_read.")

    try:
        votes={"A":"X","B":"X","C":"Y"}
        print("Votes:",votes,"X elected:",elected(votes,"X",3),"Y elected:",elected(votes,"Y",3))
    except NotImplementedError: print("Complete elected.")
