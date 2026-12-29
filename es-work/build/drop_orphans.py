import sys
p=sys.argv[1]; L=open(p,'rb').read().split(b'\n')
head=L[:3]; body=L[3:]; out=[]
for i in range(0,len(body)-2,3):
    if body[i]==b'0x0': continue
    out+=body[i:i+3]
open(p,'wb').write(b'\n'.join(head+out)+b'\n')
