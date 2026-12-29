import sys
p=sys.argv[1]; a=int(sys.argv[2]) if len(sys.argv)>2 else 0; b=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
t=open(p,encoding='utf-8-sig').read().replace('\r\n','\n').split('\n')
blocks=[];cur=[]
for i,l in enumerate(t):
    if l.strip()=='':
        if cur: blocks.append(cur);cur=[]
    elif not l.startswith('//'): cur.append(l)
if cur: blocks.append(cur)
seen={}
for k,bl in enumerate(blocks):
    if k<a or k>=b: continue
    if len(bl)<5: print(k,'#SHORT',bl); continue
    en=bl[1]; d=''
    if en in seen: d=f' =dup{seen[en]}'
    else: seen[en]=k
    jp=bl[0]; sp=jp.split('「')[0] if '「' in jp else ''
    print(f'{k}{d}|{sp}|{en}')
