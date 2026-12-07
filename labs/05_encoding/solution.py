import json
V1='{"id":1,"amount":25}'
V2='{"id":1,"amount":25,"currency":"USD","coupon":"FIRST"}'
RENAMED='{"id":1,"total":25}'

def read_v1(payload):
    e=json.loads(payload)
    return {"id":e["id"],"amount":e["amount"]}

def read_v2(payload):
    # TODO: parse required fields and supply a sensible default.
    e=json.loads(payload)
    return {"id":e["id"],"amount":e["amount"],"currency":e.get("currency","EUR")}

if __name__=="__main__":
    print("Old reader on old message:",read_v1(V1))
    print("Old reader on new message:",read_v1(V2))
    try: read_v1(RENAMED)
    except KeyError as exc: print("Renamed field breaks reader:",exc)
    try: print("New reader on old message:",read_v2(V1))
    except NotImplementedError: print("Complete read_v2.")
