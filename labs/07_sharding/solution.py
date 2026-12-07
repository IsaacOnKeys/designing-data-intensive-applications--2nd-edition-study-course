from collections import Counter
from zlib import crc32
RANGE_SKEWED=list(range(75,100))*4
HOT_KEY=[99]*70+list(range(30))
def stable_hash(key):
    return crc32(str(key).encode("ascii"))

def route(key,strategy):
    # TODO: validate the key, then route using selected strategy.
    if not 0<=key<=99: raise ValueError("key outside range")
    if strategy=="range": return key//25
    if strategy=="hash": return stable_hash(key)%4
    raise ValueError("unknown strategy")

def count_requests(keys,strategy):
    # TODO: increment a counter for each routed request.
    counts=[0]*4
    for key in keys: counts[route(key,strategy)]+=1
    return counts

if __name__=="__main__":
    print("Range skew:",len(set(RANGE_SKEWED)),"unique keys")
    print("Hot keys:",Counter(HOT_KEY).most_common(3))
    try:
        for name,keys in (("range skew",RANGE_SKEWED),("hot key",HOT_KEY)):
            print(name,"range:",count_requests(keys,"range"),"hash:",count_requests(keys,"hash"))
    except NotImplementedError: print("Complete routing functions.")
