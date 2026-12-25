# 빌드된 롬에 남은 일본어(가나) 문자열 검사
import ndspy.rom,struct,ndspy.lz10 as lz,sys,re,collections
from bbq import *
from extract import DEV
from text import *
U,M,K,N,bad=load();ALL=[x for r in K.values() for x in r]+list(M.values())+list(N.values());INV={v:k for k,v in charmap(*ALL,'팀적새미설정').items()}
def dec(s):
    o='';i=0
    while i<len(s):
        n=2 if 0x81<=s[i]<=0x9f or s[i]>=0xe0 else 1;k=int.from_bytes(s[i:i+n],'big')
        o+=INV[k] if n==2 and k in INV else s[i:i+n].decode('cp932','replace');i+=n
    return o
def arch(rom='kr.nds'):
    r=ndspy.rom.NintendoDSRom.fromFile(rom);d,t=r.files[0],r.files[1];nb=struct.unpack_from('<I',d,12)[0]
    c=struct.unpack_from('<16I',t,12);o=struct.unpack_from('<16I',t,76);R={}
    for g in range(2):
        for i in range(c[g]):
            s,z,n=struct.unpack_from('<3I',t,o[g]+12*i);e=struct.unpack_from('<I',t,o[g]+12*i+12)[0];nm=d[nb+n:d.index(b'\0',nb+n)].decode()
            R[g,nm]=bytes(lz.decompress(d[s:e])) if z>>28 else d[s:s+(z&0xfffffff)]
    return R,r
if __name__=='__main__':
    R,r=arch();c=collections.Counter()
    for k,b in R.items():
        if not k[1].endswith('.BBQ') or len(b)<32:continue
        for s in strs(b) or []:
            x=dec(s)
            if re.search('[ぁ-んァ-ヴ]',x):c[k]+=1;print(k[1],'DEV' if k[1][:-4] in DEV else '',x[:60].replace('\n','/')) if c[k]<4 else 0
    import hid
    for k,b in R.items():
        if k[1].endswith('.BBQ') and len(b)>32 and k[1][:-4] not in DEV:
            y=[y for y in secs(b) if y[1]==5]
            if y and k[1].endswith('BATTLE.BBQ') and k[1][:2]=='ST':
                p=y[0][0]+y[0][4];print('이름칸',k[1],dec(b[p:b.index(b'\0',p)]))
    print(sum(c.values()),dict(c))
