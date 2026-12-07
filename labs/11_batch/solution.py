from zlib import crc32
INPUT=[[("A",10),("B",20),("A",5)],[("A",30),("C",7)],[("B",8),("C",3),("A",-2)]]

def map_order(order):
    customer,amount=order
    return customer,amount

def worker_for(key,workers):
    return crc32(key.encode("utf-8"))%workers

def shuffle(pairs,workers):
    buckets=[[] for _ in range(workers)]
    for key,value in pairs: buckets[worker_for(key,workers)].append((key,value))
    return buckets

def reduce_partition(mapped):
    # TODO: aggregate all mapped records by key.
    totals={}
    for key,value in mapped: totals[key]=totals.get(key,0)+value
    return totals

def pipeline(partitions,workers=3):
    mapped=[map_order(order) for part in partitions for order in part]
    result={}
    for bucket in shuffle(mapped,workers):
        partial=reduce_partition(bucket)
        if result.keys() & partial.keys(): raise AssertionError("Key split across reducers")
        result.update(partial)
    return result

if __name__=="__main__":
    print("Input partitions:",INPUT)
    print("Shuffled groups:",shuffle([map_order(o) for p in INPUT for o in p],3))
    try:
        for workers in (1,3,4): print(workers,"workers:",pipeline(INPUT,workers))
    except NotImplementedError: print("Complete reduce_partition.")
