from obj import *
def put(v,a,x,y,top,bot,ring,k=1):
    H,W=v.shape;h,w=a.shape;m=np.zeros((H,W),bool);m[y:y+h,x:x+w]=a>.45;M=m
    for i in range(k):M=dil(M)
    v[M]=ring;yy=np.arange(H)[:,None]<y+h*.55;v[m&yy]=top;v[m&~yy]=bot
def make():
    N={}
    s=OBJ('INFOOBJ')
    for k,t in zip(range(12,18),'공방이소보기'):
        o=s.cells[k][0];v,p=s.tile(o);c=collections.Counter(v[(v!=0)&(v!=1)].tolist()).most_common(2);c=sorted([q for q,_ in c],key=lambda q:-lum(p[q]));v[:]=0
        a=ink(t,'G11');h,w=a.shape;put(v,a,8-w//2,8-h//2,c[0],c[0],1,1);s.put(o,v)
    o=s.cells[110][0];v,p=s.tile(o);y0,x0=9,10;R=v[8:17,9:32];ye=[i for i in range(16) if p[i][0]>200 and p[i][2]<120]
    q=np.isin(R,ye);bk=min(range(1,16),key=lambda i:lum(p[i]));R[dil(q)]=bk;yc=collections.Counter(R[np.isin(R,ye)].tolist())
    main=max(ye,key=lambda i:lum(p[i]));a=fit('건담','NE',20,8,1.5);put(v,a,31-a.shape[1],9,main,main,bk,1);s.put(o,v)
    # Z 로고: 셀 114 를 한 장으로 펼쳐 그림
    C=s.cells[114];x0=min(o[0] for o in C);y0=min(o[1] for o in C);X=max(o[0]+o[2] for o in C)-x0;Y=max(o[1]+o[3] for o in C)-y0;V=np.zeros((Y,X),int)
    for o in C:V[o[1]-y0:o[1]-y0+o[3],o[0]-x0:o[0]-x0+o[2]],p=s.tile(o)
    rd=[i for i in range(1,16) if p[i][0]>150 and p[i][1]<90];q=np.isin(V,rd);bk=min(range(1,16),key=lambda i:lum(p[i]));yy,xx=np.nonzero(q);V[q]=bk;main=max(rd,key=lambda i:p[i][0])
    a=fit('건담','NH',xx.max()-xx.min()-1,yy.max()-yy.min()-1,2);put(V,a,xx.min()+1,yy.min()+1,main,main,bk,1)
    for o in C:s.put(o,V[o[1]-y0:o[1]-y0+o[3],o[0]-x0:o[0]-x0+o[2]])
    def flat(k):
        C=s.cells[k];x0=min(o[0] for o in C);y0=min(o[1] for o in C);V=np.zeros((max(o[1]+o[3] for o in C)-y0,max(o[0]+o[2] for o in C)-x0),int)
        for o in C:V[o[1]-y0:o[1]-y0+o[3],o[0]-x0:o[0]-x0+o[2]]=s.tile(o)[0]
        return C,x0,y0,V
    def back(C,x0,y0,V):
        for o in C:s.put(o,V[o[1]-y0:o[1]-y0+o[3],o[0]-x0:o[0]-x0+o[2]])
    C,x0,y0,V=flat(111);V[3:14,1:9]=1;V[5:14,33:48]=1
    for t,x in(('제',1),('소',33),('대',40)):
        a=ink(t,'G7')>.45;h,w=a.shape;V[6:6+h,x:x+w][a]=6
    back(C,x0,y0,V);C,x0,y0,V=flat(112);V[:]=0;V[1:16,1:47]=1
    for t,y in(('주머니 속의',1),('전쟁',9)):
        a=ink(t,'G7')>.45;h,w=a.shape;x=24-w//2;V[y:y+h,x:x+w][a]=10
    V[8,1:47]=1;back(C,x0,y0,V)
    N[3,'INFOOBJ.NCGR']=bytes(s.b)
    s=OBJ('BATTLE_OBJ_01')
    for k,t in((10,'전진'),(11,'후퇴'),(12,'연전')):
        o=s.cells[k][0];v,p=s.tile(o);v[:]=0;a=ink(t,'G11');h,w=a.shape;put(v,a,15-w//2,8-h//2,15,15,1);s.put(o,v)
    for k,t in((25,'공'),(26,'방')):
        o=s.cells[k][0];v,p=s.tile(o);c=collections.Counter(v[(v!=0)&(v!=1)].tolist()).most_common(2);c=sorted([q for q,_ in c],key=lambda q:-lum(p[q]));v[:]=0
        a=ink(t,'G11');h,w=a.shape;put(v,a,8-w//2,8-h//2,c[0],c[1],1);s.put(o,v)
    N[3,'BATTLE_OBJ_01.NCGR']=bytes(s.b);return N
if __name__=='__main__':
    F.update(make());I=[]
    for n,ks in(('INFOOBJ',list(range(12,18))+[110,111,112,114]),('BATTLE_OBJ_01',[10,11,12,25,26])):
        s=OBJ(n)
        for k in ks:
            for j,o in enumerate(s.cells[k]):v,p=s.tile(o);I.append((f'{n[:4]}{k}.{j}',Image.fromarray(p[v]).resize((o[2]*6,o[3]*6),0)))
    shelf(I,'ob_',W=1500,H=1500)
