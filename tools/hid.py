from cm import *
from bbq import *
from extract import DEV
import re,collections
pat=re.compile(rb'(?:(?:[\x81-\x9f\xe0-\xea][\x40-\x7e\x80-\xfc])){2,}[^\0]*\0')
def hid(b):
    S=secs(b);o=[]
    lim=len(b)
    if S[-1][1]==7:lim=S[-1][0]+S[-1][2]
    bad=[(y[0]+y[4],y[0]+y[4]+y[5]) for y in S if y[1]==6]
    for m in pat.finditer(b[:lim]):
        if any(a<=m.start()<z for a,z in bad):continue
        try:t=m[0][:-1].decode('cp932')
        except:continue
        if not re.search('[ぁ-んァ-ヶ一-鿿]',t):continue
        z=0
        while b[m.end()-1+z:m.end()+z]==b'\0':z+=1
        o.append((m.start(),t,len(m[0])-1,z,[(y[1],m.start()-y[0]-y[4]) for y in S if y[0]+y[4]<=m.start()][-1:]))
    return o
if __name__=='__main__':
    C=collections.OrderedDict()
    for r in R:
        if r[0]>1 or r[2][:-4] in DEV or len(r[5])<32 or not r[2].endswith('.BBQ'):continue
        for o,t,l,z,s in hid(r[5]):C.setdefault((t),[]).append((r[2],hex(o),l,z,s))
    print(len(C))
    for k,v in C.items():print(repr(k),len(v),v[0])
