import sys
for p in sys.argv[1:]:
    L=open(p,'rb').read().split(b'\n')[4:]
    es=[L[i] for i in range(2,len(L),3)]
    for l in es:
        for page in l.split(b'%P'):
            n=page.count(b'%N')+1
            if n>5: print(p.split('/')[-1], n, l[:120])
