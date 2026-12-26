from decimal import Decimal,InvalidOperation
import json
UNITS={"m","m2","m3","kg","ea"}
def audit(rows):
    seen=set();totals={};errors=[]
    for i,r in enumerate(rows,1):
        code=(r.get("item_id") or "").strip();unit=(r.get("unit") or "").strip();why=[]
        if not code:why.append("missing item_id")
        elif code in seen:why.append("duplicate item_id")
        if code:seen.add(code)
        if unit not in UNITS:why.append("unknown unit")
        try:
            q=Decimal(str(r.get("quantity","")))
            if not q.is_finite() or q<0:raise ValueError()
        except (InvalidOperation,ValueError):
            q=None;why.append("invalid quantity")
        if why:errors.append({"row":i,"issues":why})
        else:totals[unit]=totals.get(unit,Decimal(0))+q
    return {"status":"issues" if errors else "ok","totals":{k:str(v) for k,v in sorted(totals.items())},"errors":errors}
if __name__=="__main__":
    print(json.dumps(audit([{"item_id":"A","unit":"m","quantity":"12.5"},{"item_id":"B","unit":"m3","quantity":"3.2"}]),indent=2))
