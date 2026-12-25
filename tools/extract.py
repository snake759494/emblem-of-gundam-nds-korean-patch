# 번역 단위 추출: units.json = [{id,file(s),fn,spk,lines}]
from msgs import *
import json
DEV=set('JUMP JUMP_R STAGEJUMP BTLMOVVIEWER EVMOVVIEWER MAPVIEWER NAKAMURA SHIKATA TAKESHITA OKAJIMA KOYAMA SUGAYA OKAYAMA NAKASHIMA ONO SUZUKI FUKE TEST00_STAGE TEST00_BATTLE TEST00_MILITARY TEST00_MAP'.split())
TF={20:'talk',37:'narr',36:'info',22:'evcap',21:'evcap',166:'choice',116:'x116',170:'x170',201:'x201'}
def units():
    U=collections.OrderedDict();names=collections.Counter();other=collections.OrderedDict()
    for r in R:
        if r[0]!=1 or r[2][:-4] in DEV:continue
        b=r[5];S=[s.decode('cp932') for s in strs(b)];spk='';u=set()
        for i,fn,n,a in calls(b):
            t=[S[x[1]] for x in a if x[0]=='s']
            for x in a:
                if x[0]=='s':u.add(x[1])
            if fn in(19,299,300):
                if t:spk=t[0];names[spk]+=1
                continue
            if fn in(37,36):s=''
            else:s=spk
            if any(t):U.setdefault((TF.get(fn,str(fn)),s,tuple(t)),[]).append((r[2][:-4],i))
        for i,s in enumerate(S):
            if i not in u and s and s not in names:other.setdefault(s,[]).append(r[2][:-4])
    return U,names,other
if __name__=='__main__':
    U,N,O=units()
    print('units',len(U),'chars',sum(len(l) for k in U for l in k[2]),'names',len(N),'other',len(O))
    K=collections.OrderedDict()
    for k in U:K.setdefault(k[2],set()).add(k[1])
    print('uniq texts',len(K),sum(len(l) for k in K for l in k))
    C=collections.Counter(k[0] for k in U);print(C)
    for f in C:
        m=collections.Counter(len(l) for k in U if k[0]==f for l in k[2]);print(f,sorted(m.items())[-6:], 'lines',collections.Counter(sum(1 for l in k[2] if l) for k in U if k[0]==f))
    print(list(N));print(list(O))
    P=collections.OrderedDict()
    for k,v in U.items():P.setdefault(v[0][0],[0,0]);P[v[0][0]][0]+=1;P[v[0][0]][1]+=sum(map(len,k[2]))
    print(P)
