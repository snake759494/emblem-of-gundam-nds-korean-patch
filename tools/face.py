# 얼굴 아이콘 창(F18(1))에서 나오는 대사 번호 → face.json
import json
from cm import *
from bbq import *
U=json.load(open('units.json',encoding='utf8'));P={}
for i,u in enumerate(U):
    if u[0]=='talk':
        for f,p in u[3]:P[f,p]=i
A=set();n=0
for (g,nm),b in F.items():
    if g!=1 or nm[:-4] not in {k[0] for k in P}:continue
    st=1 if 'BATTLE' in nm else 2;pv=None
    for x in code(b):
        if x[1]==0x31:st=1 if 'BATTLE' in nm else 2
        if x[1]==0x2e and x[3][0]==18 and pv[1]==0xc00:st=pv[3][0]
        if x[1]==0x2e and x[3][0]==20 and st==1:
            i=P.get((nm[:-4],x[0]))
            if i is not None:A.add(i)
        pv=x
json.dump(sorted(A),open('face.json','w'));print(len(A),'/',sum(u[0]=='talk' for u in U))
