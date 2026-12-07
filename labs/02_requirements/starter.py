import math
from statistics import mean
UNIFORM=[20]*100
SKEWED=[10]*98+[510]*2

def percentile(values,p):
    """Nearest rank; 0 < p <= 100; nonempty sample."""
    # TODO: validate, sort, compute rank.
    raise NotImplementedError("Complete this TODO")

def meets_slo(values,threshold_ms):
    # TODO: reuse percentile.
    raise NotImplementedError("Complete this TODO")

if __name__=="__main__":
    for name,values in (("uniform",UNIFORM),("skewed",SKEWED)):
        print(name,"mean:",mean(values),"ms; max:",max(values))
        try:
            print("p99:",percentile(values,99),"SLO:",meets_slo(values,100))
        except NotImplementedError:
            print("Complete percentile and meets_slo.")
