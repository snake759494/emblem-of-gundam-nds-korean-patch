# 번역문 적재, 한글 부호표
import json,re,glob,collections
from wrap import *
def load():
    U=json.load(open('units.json',encoding='utf8'));A=json.load(open('misc.json',encoding='utf8'));T={}
    for f in 'ab':
        for l in open(f'tr/misc_{f}.txt',encoding='utf8').read().split('\n'):
            if l:i,t=l.split('|',1);T[int(i)]=t
    M={}
    for i,(tag,s) in enumerate(A):
        t=T[i].replace('\\n','\n')
        if '\n@' in t:
            a,b=t.split('\n@');k=max(w(a)-w(b)+13,104-w(b));t=a+'\n'+'\u3000'*(k//13)+b
        M[s]=t
    for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':M['チーム'+c]='팀'+c;M['敵チーム'+c]='적팀'+c
    K={};bad=[];FC=set(json.load(open('face.json')))
    for f in sorted(glob.glob('tr/out/*.txt')):
        for l in open(f,encoding='utf8'):
            if l[:1].isdigit():
                i,t=l.rstrip('\n').split('|',1);i=int(i);u=U[i];n=len(u[2])
                r=wrap(t.strip(),'face' if i in FC else u[0],n)
                if not r:bad.append(i);continue
                if u[0]=='x201':r=[x+'\u3000'*((156-w(x))//13)+(' ' if (156-w(x))%13>=7 else '') for x in r]
                K[i]=r
    for l in open('tr/choice_ko.txt',encoding='utf8'):
        i,t=l.rstrip('\n').split('|');K[int(i)]=[x.replace('\\n','\n') for x in t.split('/')]
    N={}
    for l in open('tr/arm9.txt',encoding='utf8').read().split('\n'):
        if l:
            a,b=l.rsplit('|',1);N[a.replace('\\n','\n')]=b.replace('\\n','\n')
    return U,M,K,N,bad
def a9tr(N,t):
    if t in N:return N[t]
    m=re.fullmatch('(敵|新)?チーム([Ａ-Ｚ])',t)
    if m:return {'敵':'적팀','新':'새 팀',None:'팀'}[m[1]]+chr(ord(m[2])-0xfee0)
FIX={'·':'・','—':'―','~':'～','–':'－'}
def norm(t):return ''.join(FIX.get(c,c) for c in t)
def charmap(*S):
    H=sorted({c for t in S for c in t if '가'<=c<='힣' or 'ㄱ'<=c<='ㅣ'});codes=[]
    for hi in range(0x88,0xeb):
        if 0xa0<=hi<0xe0:continue
        for lo in list(range(0x40,0x7f))+list(range(0x80,0xfd)):
            k=hi<<8|lo
            try:c=bytes([hi,lo]).decode('cp932')
            except:continue
            if k>=0x889f and '\u4e00'<=c<='\u9fff':codes.append(k)
    return dict(zip(H,codes))
def enc(t,C):
    o=bytearray()
    for c in norm(t):
        if c in C:o+=C[c].to_bytes(2,'big')
        else:o+=c.encode('cp932')
    return bytes(o)
