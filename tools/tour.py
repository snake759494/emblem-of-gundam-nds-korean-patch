# 순회 시험 롬: 전투 시작 → 모든 이벤트 장면 → 승리(또는 LOSE=1이면 패배) → 다음 스테이지
import struct,sys,os
from bbq import *
import swp
from cm import F
from ev import get,raw
TXT={20,21,22,36,37,201}
def pat(b,ob,lose=False):
    b=bytearray(b);p=[y for y in secs(b) if y[1]==6][0];base=p[0]+p[4];c=code(ob);S=strs(ob);assert len(c)==len(code(b));ix={x[0]:j for j,x in enumerate(c)}
    st=[x[0] for x in c if x[1]==0x31]+[c[-1][0]+8]
    fn=[];args={}
    for x in c:
        if x[1] in(0x2d,0xc2d):args[x[3][1]//4]=(x[3][0],x[3][2])
    main=None
    for a,z in zip(st,st[1:]):
        g=[x for x in c if a<=x[0]<z]
        if any(x[1]==0x2e and x[3][0]==227 or x[1]==0xc2e and x[3][0]==227 for x in g):main=(a,z);M=g;continue
        n=sum(x[1] in(0x2e,0xc2e) and x[3][0] in TXT for x in g)
        if n and main and a in args and args[a][1]==0:fn.append((a,args[a][0]))
    def sid(t):return next(j for j,x in enumerate(M) if x[1] in(0x2000,0x2400,0x2800) and S[x[3][0]].decode('cp932')==t)
    j0=sid('戦闘開始')+1
    while M[j0][1]!=0x2e:j0+=1
    lo=M[j0+1][0]                              # F217 다음(29 포함)
    if M[j0+1][1]==0x29:lo=M[j0+2][0]
    e=next(j for j in range(j0,len(M)) if M[j][1]==0x2a);hi=M[e][0]
    # 승리/패배 분기 시작 주소
    k=sid('戦闘終了');q=next(j for j in range(k,len(M)) if M[j][1]==0x2c);win=M[q][0]+3+M[q][3][0]//4;los=M[q+1][0]
    ln=0;o=[]
    F44=[x for x in M[j0:e] if x[1]==0x2e and x[3][0] in(44,)]
    for a,idx in fn:o+=[0x10028,ln,0,0x4002d,ln,idx,a*4,0,0]
    o+=[0x10c00,0,4 if lose else 2,0x2002e,0,233,1,0x29,0]
    pos=lo+len(o);o+=[0x1002a,ln,((win-3 if lose else los)-pos)*4]
    if len(o)>hi-lo:return None,(len(fn),len(o),hi-lo)
    struct.pack_into(f'<{len(o)}i',b,base+lo*4,*o)
    ends=dict(zip(st,st[1:]))
    OK={6,16,17,18,23,24,26,28,30,31,33,34,35,38,19,20,21,22,25,27,36,37,201,299,300,217,196,197,198,199,200,202,203}
    cl={65581,65582}
    for a,z in ends.items():
        q=[x[3][0] for x in c if a<=x[0]<z and x[1]==0x2e]
        if q[:2]==[203,202] and a in args:cl.add(args[a][0])
    for a,_ in fn:
        g=[x for x in c if a<=x[0]<ends[a]][1:]
        beg=0
        for j,x in enumerate(g):
            if x[1] in(0x2a,0x2c,0x2f,0x30,0x32) :beg=j+1;continue
            if x[1] in(0x2e,0x2d,0xc2e,0xc2d):
                e=j+1
                if e<len(g) and g[e][1]==0x29:e+=1
                elif x[1] in(0xc2e,0xc2d):continue          # 값으로 쓰이는 호출
                keep=x[3][0] in(OK if x[1] in(0x2e,0xc2e) else cl)
                if not keep and e<len(g):
                    p0=g[beg][0];d=(g[e][0]-p0)*4
                    if d>=12:struct.pack_into('<3i',b,base+4*p0,0x1002a,0,d)
                beg=e
    return bytes(b),(len(fn),lo,hi,win)
if __name__=='__main__':
    lose='LOSE' in os.environ;E=get('kr.nds');m={}
    for n in range(68):
        k=f'ST{n:02d}BATTLE.BBQ'
        if k not in E:continue
        q,i=pat(raw(E,k),F[1,k],lose);print(n,i,end='; ')
        if q:m[k]=q
    swp.swap('kr.nds','tour_l.nds' if lose else 'tour.nds',m)
