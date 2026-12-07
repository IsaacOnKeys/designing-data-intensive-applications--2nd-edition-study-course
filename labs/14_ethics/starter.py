ROWS=[("A",0,0),("A",0,0),("A",0,0),("A",0,1),("A",1,1),
      ("B",0,1),("B",0,1),("B",0,1),("B",0,0),("B",1,1),
      ("C",1,1),("C",1,0)]

def false_positive_rates(rows):
    # TODO: count actual negatives and false positives by group.
    raise NotImplementedError("Complete this TODO")

if __name__=="__main__":
    neg=sum(a==0 for _,a,_ in ROWS)
    fp=sum(a==0 and p==1 for _,a,p in ROWS)
    print("Overall false-positive rate:",fp/neg)
    try: print("Group rates:",false_positive_rates(ROWS))
    except NotImplementedError: print("Complete group rates.")
