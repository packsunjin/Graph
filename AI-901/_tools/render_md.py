import json, os, re, sys, urllib.parse
B=json.load(open("notion/raw/blocks.json"))
COLL=json.load(open("notion/raw/collection.json"))
ROOT="57ba6598-e25a-8377-abd6-01c2088be84c"
OUT=sys.argv[1]
ATT={}   # block id -> local asset rel path (from OUT root)
if os.path.exists("notion/assets_map.json"): ATT=json.load(open("notion/assets_map.json"))

def title(b):
    t=b.get("properties",{}).get("title")
    return "".join(s[0] for s in t).strip() if t else "Untitled"
def slug(s):
    s=re.sub(r'[\\/:*?"<>|#%\n\r\t]',' ',s); s=re.sub(r'\s+',' ',s).strip().strip('.')
    return s[:80] or "Untitled"

# assign paths to pages (tree from root + database rows)
PATH={}
def assign(pid, dirpath, isroot=False):
    b=B[pid]
    if isroot: PATH[pid]=os.path.join(dirpath,"README.md"); sub=dirpath
    else:
        name=slug(title(b))
        sub=os.path.join(dirpath,name); PATH[pid]=os.path.join(sub,"README.md")
    n=0
    def scan(i):
        nonlocal n
        for c in B[i].get("content",[]):
            cb=B.get(c)
            if not cb: continue
            if cb["type"]=="page" and cb.get("parent_id")==i or (cb["type"]=="page" and c not in PATH):
                if c in PATH: continue
                n+=1; assign_child(c, sub, n)
            elif cb["type"]!="page": scan(c)
    scan(pid)
def assign_child(c, sub, n):
    b=B[c]; name=f"{n:02d}. "+slug(title(b))
    d=os.path.join(sub,name); PATH[c]=os.path.join(d,"README.md")
    m=0
    def scan(i):
        nonlocal m
        for cc in B[i].get("content",[]):
            cb=B.get(cc)
            if not cb: continue
            if cb["type"]=="page":
                if cc in PATH: continue
                m+=1; assign_child(cc,d,m)
            else: scan(cc)
    scan(c)
assign(ROOT, OUT, True)
QB=os.path.join(OUT,"AI-901 문제은행(52문항)")
rows=sorted(COLL["rows"], key=lambda r: float((B[r].get("properties",{}).get("_xI:") or [["0"]])[0][0] or 0))
for r in rows:
    num=(B[r].get("properties",{}).get("_xI:") or [["0"]])[0][0]
    PATH[r]=os.path.join(QB, slug(title(B[r]))+".md")

def rel(frm, to):
    p=os.path.relpath(to, os.path.dirname(frm))
    return urllib.parse.quote(p.replace(os.sep,"/"))

CUR=[None]
def rich(p):
    if not p: return ""
    out=""
    for seg in p:
        s=seg[0]; fm=seg[1] if len(seg)>1 else []
        link=None; code=bold=it=strike=False
        for f in fm:
            k=f[0]
            if k=="p":
                tid=f[1]; tb=B.get(tid)
                s=title(tb) if tb else "(페이지)"
                if tid in PATH: link=rel(CUR[0],PATH[tid])
            elif k=="a":
                link=f[1]
                m=re.search(r'notion\.(?:com|so|site)/(?:p/)?(?:[^/?#]*-)?([0-9a-f]{32})', link)
                if m:
                    h=m.group(1); tid=f"{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}"
                    if tid in PATH: link=rel(CUR[0],PATH[tid])
            elif k=="c": code=True
            elif k=="b": bold=True
            elif k=="i": it=True
            elif k=="s": strike=True
        if not s: continue
        if code: s=f"`{s}`"
        if s.strip():
            lead=s[:len(s)-len(s.lstrip())]; trail=s[len(s.rstrip()):]; core=s.strip()
            if it: core=f"*{core}*"
            if bold: core=f"**{core}**"
            if strike: core=f"~~{core}~~"
            s=lead+core+trail
        if link: s=f"[{s}]({link})"
        out+=s
    return out

def cell(t): return rich(t).replace("|","\\|").replace("\n","<br>")

def render(ids, ind=""):
    lines=[]; num=0
    for i in ids:
        b=B.get(i)
        if not b or not b.get("alive",True): continue
        t=b["type"]; pr=b.get("properties",{}); tx=rich(pr.get("title")).replace("\n","<br>\n")
        if t!="numbered_list": num=0
        kids=b.get("content",[])
        if t=="page":
            if i in PATH: lines.append(f"{ind}- 📄 [{title(b)}]({rel(CUR[0],PATH[i])})")
            continue
        if t=="collection_view_page":
            lines.append(f"{ind}- 🗂️ [AI-901 문제은행(52문항)]({rel(CUR[0],os.path.join(QB,'README.md'))})"); continue
        if t=="text": lines.append(f"{ind}{tx}" if tx else ""); lines+=render(kids,ind+"  ") if kids else []
        elif t=="header": lines.append(f"{ind}# {tx}")
        elif t=="sub_header": lines.append(f"{ind}## {tx}")
        elif t=="sub_sub_header": lines.append(f"{ind}### {tx}")
        elif t=="header_4": lines.append(f"{ind}#### {tx}")
        elif t=="bulleted_list":
            lines.append(f"{ind}- {tx}"); lines+=render(kids,ind+"  ")
        elif t=="numbered_list":
            num+=1; lines.append(f"{ind}{num}. {tx}"); lines+=render(kids,ind+"   ")
        elif t=="to_do":
            ck="x" if (pr.get("checked") or [["No"]])[0][0]=="Yes" else " "
            lines.append(f"{ind}- [{ck}] {tx}"); lines+=render(kids,ind+"  ")
        elif t=="quote":
            lines.append(f"{ind}> {tx}".replace("\n","\n"+ind+"> "))
        elif t=="callout":
            icon=b.get("format",{}).get("page_icon","")
            icon = icon if icon and not icon.startswith("http") and not icon.startswith("/") else "💡"
            body=[f"{icon} {tx}".rstrip()] if tx else []
            body+=render(kids)
            body=[x for x in body]
            while body and not body[0].strip(): body.pop(0)
            lines+=[f"{ind}> {x}".rstrip() for x in "\n".join(body).split("\n")]
        elif t=="toggle":
            lines.append(f"{ind}<details>\n{ind}<summary>{tx}</summary>\n")
            lines+=render(kids,ind); lines.append(f"\n{ind}</details>")
        elif t=="divider": lines.append(f"{ind}---")
        elif t=="code":
            lang=(pr.get("language") or [[""]])[0][0].lower()
            code="".join(s[0] for s in pr.get("title",[]))
            lines.append(f"{ind}```{lang}"); lines+=[ind+l for l in code.split("\n")]; lines.append(f"{ind}```")
        elif t=="table":
            order=b.get("format",{}).get("table_block_column_order") or []
            rows=[B[r] for r in kids if r in B]
            if not rows: continue
            hdr=b.get("format",{}).get("table_block_column_header",False)
            data=[[cell(r.get("properties",{}).get(c)) for c in order] for r in rows]
            if not hdr: data=[[""]*len(order)]+data
            lines.append(f"{ind}| "+" | ".join(data[0])+" |")
            lines.append(f"{ind}|"+"---|"*len(order))
            for r in data[1:]: lines.append(f"{ind}| "+" | ".join(r)+" |")
        elif t in("column_list","column"):
            lines+=render(kids,ind)
        elif t=="image":
            src=pr.get("source",[[""]])[0][0]; cap=rich(pr.get("caption")) or "image"
            if i in ATT: lines.append(f"{ind}![{cap}]({rel(CUR[0],os.path.join(OUT,ATT[i]))})")
            elif src.startswith("http"): lines.append(f"{ind}![{cap}]({src})")
            else: lines.append(f"{ind}*(이미지: 원본 첨부 — 내려받지 않음)*")
        elif t=="file":
            name=tx or "file"
            if i in ATT: lines.append(f"{ind}- 📎 [{name}]({rel(CUR[0],os.path.join(OUT,ATT[i]))})")
            else: lines.append(f"{ind}- 📎 {name} *(이 저장소에는 포함하지 않음)*")
        elif t=="bookmark":
            link=pr.get("link",[[""]])[0][0]; lines.append(f"{ind}- 🔗 [{tx or link}]({link})")
        elif t=="table_row": pass
        else: lines.append(f"{ind}<!-- unsupported: {t} -->")
        if t in("text","header","sub_header","sub_sub_header","header_4","table","code","divider","quote","callout","toggle"): lines.append("")
    return lines

def clean(lines):
    s="\n".join(lines); s=re.sub(r'\n{3,}','\n\n',s); return s.strip()+"\n"

for pid,path in PATH.items():
    b=B[pid]; CUR[0]=path
    os.makedirs(os.path.dirname(path),exist_ok=True)
    head=[f"# {title(b)}",""]
    if pid in COLL["rows"]:
        sch=COLL["collection"]["schema"]; pr=b.get("properties",{})
        for k in ["_xI:",">uQq","vjeE","xA>w","dSf^"]:
            if k in pr: head.append(f"- **{sch[k]['name']}**: {cell(pr[k])}")
        head.append("")
    open(path,"w").write(clean(head+render(b.get("content",[]))))

os.makedirs(QB,exist_ok=True)
sch=COLL["collection"]["schema"]
L=["# AI-901 문제은행 (52문항)","","| 번호 | 문제 | 시험 영역 | 모듈 | 유형 | 정답 |","|---|---|---|---|---|---|"]
for r in rows:
    pr=B[r].get("properties",{}); g=lambda k: cell(pr.get(k))
    L.append(f"| {g('_xI:')} | [{title(B[r])}]({urllib.parse.quote(os.path.basename(PATH[r]))}) | {g('vjeE')} | {g('>uQq')} | {g('xA>w')} | {g('dSf^')} |")
open(os.path.join(QB,"README.md"),"w").write("\n".join(L)+"\n")
json.dump(PATH,open("notion/paths.json","w"),ensure_ascii=False)
print("pages written",len(PATH))
