import json, sys, time, urllib.request, os
BASE="https://dog-daughter-ac1.notion.site/api/v3/"
OUT="notion/raw"; os.makedirs(OUT, exist_ok=True)
def post(ep, body):
    for a in range(4):
        try:
            import subprocess
            out=subprocess.run(["curl","-sf","--max-time","60","-X","POST",BASE+ep,"-H","content-type: application/json","--data-binary","@-"],input=json.dumps(body).encode(),capture_output=True,check=True).stdout
            time.sleep(0.4)
            return json.loads(out)
        except Exception as e:
            print("retry",ep,e,file=sys.stderr); time.sleep(5*(a+1))
    raise SystemExit("fail")
blocks={}
def load_page(pid):
    cursor={"stack":[]}; n=0
    while True:
        d=post("loadPageChunk",{"pageId":pid,"limit":100,"cursor":cursor,"chunkNumber":n,"verticalColumns":False})
        for k,v in d["recordMap"].get("block",{}).items():
            x=v["value"]; x=x.get("value",x)
            blocks[k]=x
        cursor=d.get("cursor",{"stack":[]})
        n+=1
        if not cursor.get("stack"): break
root=sys.argv[1]
todo=[root]; done=set()
while todo:
    p=todo.pop(0)
    if p in done: continue
    done.add(p); load_page(p)
    # find child pages reachable from p without crossing into other pages
    st=list(blocks[p].get("content",[]))
    while st:
        c=st.pop()
        b=blocks.get(c)
        if not b: continue
        if b["type"] in ("page",) and c not in done: todo.append(c); continue
        st+=b.get("content",[])
    print(len(done), len(todo), len(blocks), file=sys.stderr)
json.dump(blocks, open(OUT+"/blocks.json","w"), ensure_ascii=False)
# report still-missing
miss=set()
for b in blocks.values():
    for c in b.get("content",[]):
        if c not in blocks: miss.add(c)
print("pages",len(done),"blocks",len(blocks),"missing",len(miss))
