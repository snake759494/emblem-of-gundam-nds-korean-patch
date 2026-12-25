from cm import *
from bbq import *
import collections,re
SOP=(0x2000,0x2400,0x2800)
BIN={0xc0f,0xc10,0xc11,0xc12,0xc13,0xc14}
def calls(b):
    """yield (fn,nargs,[strings idx or int in arg order, first arg first], [code pos])"""
    S=strs(b);st=[]
    for i,op,ln,ar in code(b):
        if op in SOP: st.append(('s',ar[0],i,op))
        elif op in(0x280e,0x29):
            pass
        elif op==0x2e:
            n=ar[1];a=st[-n:][::-1] if n else []
            yield i,ar[0],n,a
            st=[]
        elif op in(0xc00,0xc01,0xc03): st.append(('i',ar[0],i,op))
        elif op in(0xc18,0x31,0x2a,0x2c): st=[] if op in(0xc18,0x31) else st
        elif op in BIN: del st[-2:];st.append(('?',op,i,op))
        else: st.append(('?',op,i,op))
if __name__=='__main__':
    C=collections.Counter();ex={}
    refd=collections.Counter();unref=collections.Counter()
    for r in R:
        if r[0]!=1:continue
        b=r[5];S=strs(b);u=set()
        for i,fn,n,a in calls(b):
            t=[S[x[1]].decode('cp932') for x in a if x[0]=='s' and x[1]]
            if t:
                C[fn,n]+=1;ex.setdefault((fn,n),[]).append((r[2],t))
        for i,op,ln,ar in code(b):
            if op in SOP:u.add(ar[0])
        for i,s in enumerate(S):
            if i not in u:unref[s.decode('cp932')]+=1
    for k,v in C.most_common():print(k,v,ex[k][len(ex[k])//2],ex[k][0] )
    print('unref',len(unref),unref.most_common(30))
