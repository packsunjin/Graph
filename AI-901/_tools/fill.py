import json,subprocess,time,sys
P="notion/raw/blocks.json"
B=json.load(open(P))
def post(body):
    for a in range(4):
        try:
            out=subprocess.run(["curl","-sf","--max-time","60","-X","POST","https://dog-daughter-ac1.notion.site/api/v3/syncRecordValuesMain","-H","content-type: application/json","--data-binary","@-"],input=json.dumps(body).encode(),capture_output=True,check=True).stdout
            time.sleep(0.4); return json.loads(out)
        except Exception as e: print("retry",e,file=sys.stderr); time.sleep(5*(a+1))
    raise SystemExit("fail")
for rnd in range(30):
    miss=sorted({c for b in B.values() for c in b.get("content",[]) if c not in B})
    print("round",rnd,"missing",len(miss),file=sys.stderr)
    if not miss: break
    got=0
    for i in range(0,len(miss),80):
        d=post({"requests":[{"pointer":{"table":"block","id":x},"version":-1} for x in miss[i:i+80]]})
        for k,v in d["recordMap"].get("block",{}).items():
            x=v.get("value"); 
            if not x: continue
            x=x.get("value",x)
            if x: B[k]=x; got+=1
    if got==0: break
json.dump(B,open(P,"w"),ensure_ascii=False)
miss={c for b in B.values() for c in b.get("content",[]) if c not in B}
print("blocks",len(B),"still missing",len(miss))
