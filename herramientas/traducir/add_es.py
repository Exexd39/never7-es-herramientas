import sys
for p in sys.argv[1:]:
    t=open(p,encoding='utf-8-sig').read().replace('\r\n','\n')
    L=t.split('\n'); out=[]; cur=[]
    def flush():
        global cur
        if cur:
            nc=[l for l in cur if not l.startswith('//')]
            out.extend(cur)
            if len(nc)==4: out.append('ES PLACEHOLDER')
            cur=[]
    for l in L:
        if l.strip()=='': flush(); out.append(l)
        else: cur.append(l)
    flush()
    open(p,'wb').write(b'\xef\xbb\xbf'+'\r\n'.join(out).encode())
