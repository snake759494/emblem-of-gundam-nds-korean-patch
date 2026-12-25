import sys,os,hashlib,struct,pickle
from cm import R
from bbq import *
from msgs import calls,SOP
from text import *
from nftr import NFTR
from ft import gl
import a9list,arc,numpy as np
import ndspy.rom
OUT=os.environ.get('OUT','kr.nds')
U,M,K,N,bad=load();print('번역',len(K),'/',len(U),'폭 실패',bad[:20])
idx={}
for i,u in enumerate(U):idx[(u[0],u[1],tuple(u[2]))]=i
ALL=[x for r in K.values() for x in r]+list(M.values())+list(N.values())
C=charmap(*ALL,'팀적새미설정우좌');HW={'\ue000':' ','\ue001':',','\ue002':'.','\ue003':'!','\ue004':'?'}
if len(C)<1240:C.update({c:k for c,k in zip(HW,range(0x9040,0x9045))})
print('한글',len(C))
from extract import DEV,TF
new={};LONG=[]
def do_bbq(r):
    b=r[5];S=[s for s in strs(b)];D=[s.decode('cp932') for s in S];b=bytearray(b)
    p6=[y for y in secs(b) if y[1]==6]
    X=list(S);ref={}
    for i,s in enumerate(D):
        if s in M:X[i]=enc(M[s],C)
    if p6:
        base=p6[0][0]+p6[0][4];spk=''
        for i,fn,n,a in calls(r[5]):
            t=[D[x[1]] for x in a if x[0]=='s']
            if fn in(19,299,300):
                if t:spk=t[0]
                continue
            s='' if fn in(37,36) else spk
            k=idx.get((TF.get(fn,str(fn)),s,tuple(t)))
            if k is None or k not in K:continue
            L=list(K[k]);sl=[x for x in a if x[0]=='s' and D[x[1]].strip('\u3000 ')]
            if len(L)>len(sl):sl=[x for x in a if x[0]=='s']
            assert len(L)<=len(sl),(r[2],L)
            for j,x in enumerate(sl):
                e=enc(L[j],C) if j<len(L) else b''
                if e not in ref:ref[e]=len(X) if e else 0;X+= [e] if e else []
                struct.pack_into('<I',b,base+4*(x[2]+2),ref[e])
        used={ar[0] for i,op,ln,ar in code(bytes(b)) if (op&0xf00)==0 and op in SOP}
        named={i for i,s in enumerate(D) if s in M}
        for i in range(len(S)):
            if i not in used and i not in named and D[i] in TXT:X[i]=b''
    if p6:
        old={i:ar[0] for i,op,ln,ar in code(r[5]) if op in SOP}    # 문자열 상자 크기(16/32/64/128바이트)를 번역문 길이에 맞춤
        cc=code(bytes(b))
        for j,(i,op,ln,ar) in enumerate(cc):
            if op not in SOP:continue
            n=len(X[ar[0]])+1;t=next(k for k in(8,9,10,11) if n<=16<<(k-8));nx=cc[j+1] if j+1<len(cc) else (0,0,0,())
            if nx[1] in(0x280e,0x240e,0x200e,0x2c0e) and nx[3]:   # 바로 뒤에서 상자를 바꾸는 경우
                if nx[1]==0x280e and nx[3][0]==10 or nx[1]==0x240e and nx[3][0]==9:
                    if t>nx[3][0]:LONG.append((r[2],X[ar[0]],t,nx[3][0]));t=nx[3][0]
                    struct.pack_into('<H',b,base+4*i,t<<10);continue
            if n>1 and D[old.get(i,0)]=='' and op==0x2000:struct.pack_into('<H',b,base+4*i,10<<10);continue   # 원래 빈 칸이던 자리
            if t>op>>10:LONG.append((r[2],X[ar[0]],t,op>>10))
    p,ty,o,c,q,s=secs(b)[-1];out=bytearray();P=[]
    for x in X:P.append(len(out));out+=x+b'\0'
    h=bytes(b[:p+o]);h=bytearray(h);struct.pack_into('<5I',h,p,7,o,len(X),o+4*len(X),len(out))
    z=bytes(h)+struct.pack(f'<{len(X)}I',*P)+bytes(out);return z+b'\0'*(-len(z)%16)
TXT={l for u in U for l in u[2] if l}
def fixed(nm,b):
    # 전투 파일 5번 구역 맨 앞의 스테이지 이름 칸(64바이트), 제목 화면의 '未設定' 칸(32바이트)
    b=bytearray(b);y=[y for y in secs(b) if y[1]==5]
    if not y:return bytes(b)
    p=y[0][0]+y[0][4]
    if nm[:2]=='ST' and nm.endswith('BATTLE.BBQ'):
        o=bytes(b[p:b.index(b'\0',p)]).decode('cp932')
        if o in M:
            e=enc(M[o],C);assert len(e)<=42;b[p:p+44]=e+b'\0'*(44-len(e))
        else:print('이름 없음',nm,o)
    if nm=='TITLE.BBQ':
        q,z='未設定'.encode('cp932'),enc('미설정',C);h=p+y[0][5];b[p:h]=bytes(b[p:h]).replace(q,z)
    return bytes(b)
for r in R:
    if r[2].endswith('.BBQ') and r[0]<2 and strs(r[5]) is not None and r[2][:-4] not in DEV:new[r[0],r[2]]=fixed(r[2],do_bbq(r))
INV={v:k for k,v in C.items()}
print('상자 초과',len(LONG))
import json;json.dump([(a,x.hex(),p,q) for a,x,p,q in LONG],open('long.json','w'))
def font(nm,f,sz,W):
    b=bytearray(next(r[5] for r in R if r[2]==nm+'.NFTR'));t=NFTR(bytes(b));q=b.index(b'PLGC')+16;d=b.index(b'HDWC')+16
    for c,k in C.items():
        g=t.cmap[k];a=gl(HW.get(c,c),f,sz)[3:3+W,2:2+W];v=np.packbits(a.reshape(-1));z=bytes(v)+b'\0'*(t.sz-len(v));b[q+g*t.sz:q+(g+1)*t.sz]=z
        x=np.nonzero(a.any(0))[0];b[d+3*g:d+3*g+3]=bytes([1,W,W+1]) if c not in HW else bytes([1,W//2,(W+1)//2])
    new[2,nm+'.NFTR']=bytes(b)
font('LC12','Galmuri11.ttf',12,11);font('LC10','Galmuri9.ttf',10,9)
if os.path.exists('mkimg.py') and not os.environ.get('NOIMG'):
    import mkimg;new.update(mkimg.make())
if os.environ.get('XT'):__import__(os.environ['XT']).patch(new,C)
# arm9
a9=bytearray(open('arm9.bin','rb').read())
for p,t,n in a9list.L():
    k=a9tr(N,t)
    if k is None or p>=0x77140:continue
    e=enc(k,C);assert len(e)<=n,(hex(p),k);a9[p:p+n+1]=e+b'\0'*(n+1-len(e))
for p in range(0x76f04,0x76f24,4):   # 갤러리의 한 글자 문자열(右·左)
    k={'右':'우','左':'좌'}[bytes(a9[p:p+2]).decode('cp932')];a9[p:p+2]=enc(k,C)
if os.path.exists('hack.py'):
    import hack;hack.patch(a9)
# 아카이브
import lz
os.makedirs('lzc',exist_ok=True)
def comp(b):
    h='lzc/'+hashlib.md5(b).hexdigest()
    if not os.path.exists(h):open(h,'wb').write(lz.comp(b))
    return open(h,'rb').read()
d,t,cn,go=arc.raw();t=bytearray(t);nb=struct.unpack_from('<I',d,12)[0]
o=bytearray(d[:16]);mp={}
for g in range(14):
    for i in range(cn[g]):
        e=go[g]+12*i;s,z,n=struct.unpack_from('<3I',t,e);nx=struct.unpack_from('<I',t,e+12)[0]
        nm=d[nb+n:d.index(b'\0',nb+n)].decode()
        while len(o)%4:o+=b'\0'
        ns=len(o)
        if (g,nm) in new:
            q=new[g,nm];q+=b'\0'*(-len(q)%16);o+=comp(q);z=1<<28|len(q)
        else:o+=d[s:nx]
        struct.pack_into('<2I',t,e,ns,z)
    for j in(0,1):struct.pack_into('<I',t,go[g]+12*(cn[g]+j),len(o))
while len(o)%4:o+=b'\0'
struct.pack_into('<I',o,12,len(o))
p=go[13]+12*(cn[13]+2)
while p+12<=len(t):
    if struct.unpack_from('<I',t,p)[0]==nb:struct.pack_into('<I',t,p,len(o))
    p+=12
# 헤더에도 이름표 위치가 있으면 고침
o+=d[nb:]
rom=ndspy.rom.NintendoDSRom.fromFile('jp.nds');rom.files[0]=bytes(o);rom.files[1]=bytes(t);rom.arm9=bytes(a9)
if os.path.exists('banner.py'):
    import banner;banner.patch(rom)
open(OUT,'wb').write(rom.save(updateDeviceCapacity=True));print(OUT,os.path.getsize(OUT),'바꾼 파일',len(new),'아카이브',len(o))
