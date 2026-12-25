# 모든 이벤트를 일직선으로 재생하는 시험 롬. python ev.py NN [STAGE]
import sys,struct,ndspy.rom,ndspy.lz10
from bbq import *
import swp
def get(src):
    r=ndspy.rom.NintendoDSRom.fromFile(src);d,t=r.files[0],r.files[1];nb=struct.unpack_from('<I',d,12)[0]
    c=struct.unpack_from('<16I',t,12);go=struct.unpack_from('<16I',t,76);E={}
    for i in range(c[1]):
        p=go[1]+12*i;s,z,n=struct.unpack_from('<3I',t,p);e=struct.unpack_from('<I',t,p+12)[0];nm=d[nb+n:d.index(b'\0',nb+n)].decode();E[nm]=(d,s,e,z)
    return E
def raw(E,nm):
    d,s,e,z=E[nm];b=d[s:e]
    return bytes(ndspy.lz10.decompress(b))[:z&0xfffffff] if z>>28 else bytes(b)[:z]
def lin(b,lo=None):
    b=bytearray(b);p=[y for y in secs(b) if y[1]==6][0];base=p[0]+p[4];c=code(b)
    if lo is None:
        k=next(j for j,x in enumerate(c) if x[1]==0xc2d and c[j+2][1]==0xc18 and c[j+3][1]==0x2c and c[j+5][1]==0xc2e and c[j+5][3][0]==290);lo=c[k][0]
    hi=next((x[0] for x in c if x[0]>lo and x[1]==0x31),1<<30)
    tg=lambda x:x[0]+3+x[3][0]//4
    keep=set()
    for x in c:
        if x[1]==0x2a and lo<x[0]<hi and tg(x)>lo and x[3][0]<0:
            keep.add(x[0])
            for y in c:
                if tg(x)<=y[0]<x[0] and y[1]==0x2c and tg(y)>=x[0]:keep.add(y[0])
    n=0
    for x in c:
        if lo<x[0]<hi and x[1] in(0x2a,0x2c) and x[0] not in keep:struct.pack_into('<i',b,base+4*(x[0]+2),0);n+=1
    return bytes(b),n,len(keep)
if __name__=='__main__':
    n=sys.argv[1];E=get('kr.nds');q,a,k=lin(raw(E,f'ST{n}BATTLE.BBQ'));print(n,a,k)
    m={'ST00STAGE.BBQ':f'ST{n}STAGE.BBQ','ST00MILITARY.BBQ':f'ST{n}MILITARY.BBQ','ST00BATTLE.BBQ':q}
    m.update({f'ST00.{x}':f'ST{n}.{x}' for x in('NCGR','NCLR','NSCR')});swp.swap('kr.nds',f'e{n}.nds',m)
