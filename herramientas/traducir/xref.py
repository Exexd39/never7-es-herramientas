import sys,glob,os
m={}
for f in sorted(glob.glob(os.environ.get('REPO','.')+'/text/chapters-psp-n7/*.txt')):
    t=open(f,encoding='utf-8-sig').read().replace('\r\n','\n')
    for b in t.split('\n\n'):
        L=[l for l in b.split('\n') if l and not l.startswith('//')]
        if len(L)>=5 and L[4]!='ES PLACEHOLDER': m.setdefault(L[1],(L[4],f.split('/')[-1]))
p=sys.argv[1]
t=open(p,encoding='utf-8-sig').read().replace('\r\n','\n').split('\n')
blocks=[];cur=[]
for l in t:
    if l.strip()=='':
        if cur: blocks.append(cur);cur=[]
    elif not l.startswith('//'): cur.append(l)
if cur: blocks.append(cur)
for k,b in enumerate(blocks):
    if len(b)>=5 and b[4]=='ES PLACEHOLDER' and b[1] in m and len(b[1])>12:
        print(f'{k}: "{m[b[1]][0]}",  # {m[b[1]][1]}')
