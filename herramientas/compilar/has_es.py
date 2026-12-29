import sys
txt=open(sys.argv[1],encoding='utf-8-sig').read().replace('\r','')
n=0
for blk in txt.split('\n\n'):
    L=[l for l in blk.split('\n') if l and not l.startswith('//')]
    if len(L)>=5 and L[4]!='ES PLACEHOLDER': n+=1
sys.exit(0 if n else 1)
