# 폭 계산과 자동 줄바꿈
LIM={'talk':231,'face':200,'narr':195,'info':195,'evcap':208,'x201':156,'x170':240}
def cw(c): return 7 if ord(c)<0x7f else 13
def w(t): return sum(map(cw,t))
def wrap(t,typ,n):
    """t: 한 문장열('/'=강제 줄바꿈 가능). 반환: 줄 목록 또는 None(안 들어감)"""
    lim=LIM[typ];q=t[:1] in '「『(' and typ!='x201';ind='　' if t[:1] in '「『' and typ!='x201' else ''
    if '/' in t:
        L=[x.strip() for x in t.split('/')];L=[L[0]]+[ind+x for x in L[1:]]
        return L if len(L)<=n and all(w(x)<=lim for x in L) else None
    W=t.split(' ')
    if any(w(x)>lim-12 for x in W): return None if w(t)>lim else [t]
    def part(k):
        INF=1e18;m=len(W);D=[[INF]*(k+1) for _ in range(m+1)];P=[[0]*(k+1) for _ in range(m+1)];D[0][0]=0
        for i in range(1,m+1):
            for j in range(1,k+1):
                for a in range(i-1,-1,-1):
                    x=w(' '.join(W[a:i]))+(13 if j>1 and ind else 0)
                    if x>lim:break
                    if D[a][j-1]>=INF:continue
                    c=(lim-x)**2
                    if i<m and W[i-1][-1:] in '.!?…,':c-=1500
                    if D[a][j-1]+c<D[i][j]:D[i][j]=D[a][j-1]+c;P[i][j]=a
        if D[m][k]>=INF:return None
        L=[];i=m
        for j in range(k,0,-1):a=P[i][j];L.append(' '.join(W[a:i]));i=a
        L=L[::-1];return [L[0]]+[ind+x for x in L[1:]]
    for k in range(1,n+1):
        r=part(k)
        if r:return r
    return None
