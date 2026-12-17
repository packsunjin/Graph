import json,subprocess,os,re,sys,time
B=json.load(open("notion/raw/blocks.json"))
P=json.load(open("notion/paths.json"))
def pageof(k):
    while k in B and B[k]["type"]!="page": k=B[k].get("parent_id")
    return k
items=[]
for k,b in B.items():
    if b["type"] in("image","file") and pageof(k) in P:
        s=b["properties"]["source"][0][0]
        if s.startswith("attachment:"): items.append((k,s,b["space_id"]))
print(len(items))
body={"urls":[{"url":s,"permissionRecord":{"table":"block","id":k,"spaceId":sp}} for k,s,sp in items]}
out=subprocess.run(["curl","-sf","-X","POST","https://dog-daughter-ac1.notion.site/api/v3/getSignedFileUrls","-H","content-type: application/json","--data-binary","@-"],input=json.dumps(body).encode(),capture_output=True,check=True).stdout
urls=json.loads(out)["signedUrls"]
os.makedirs("notion/files",exist_ok=True)
amap={}
for (k,s,sp),u in zip(items,urls):
    name=s.split(":",2)[2]; name=re.sub(r'[\\/:*?"<>|]','_',name)
    sub="files" if B[k]["type"]=="file" else "images"
    fn=name if sub=="files" else f"{k.replace('-','')}_{name}"
    dst=f"notion/files/{sub}/{fn}"; os.makedirs(os.path.dirname(dst),exist_ok=True)
    r=subprocess.run(["curl","-sfL","--retry","3","-o",dst,u],capture_output=True)
    print(r.returncode, sub, fn, os.path.getsize(dst) if os.path.exists(dst) else 0)
    if r.returncode==0: amap[k]=f"_assets/{sub}/{fn}"
json.dump(amap,open("notion/assets_map.json","w"),ensure_ascii=False)
