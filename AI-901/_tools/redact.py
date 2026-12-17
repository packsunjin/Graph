import os,re,sys
root=sys.argv[1]
R=[(re.compile(r'aicei\d+~\d+@[\w.-]+'),'[비공개: 실습 계정]'),
   (re.compile(r'password1!'),'[비공개: 강사에게 문의]'),
   (re.compile(r'\[[^\]]*실습계정[^\]]*\]\(https://[^)]*sharepoint[^)]*\)'),'[비공개: 계정 정보 파일]')]
n=0
for d,_,fs in os.walk(root):
    for f in fs:
        if not f.endswith(".md"): continue
        p=os.path.join(d,f); s=open(p).read(); o=s
        for rx,rep in R: s=rx.sub(rep,s)
        if s!=o: open(p,"w").write(s); n+=1
print("redacted files",n)
