from kit import *
from PIL import ImageFilter
W_=(255,255,255)
def make():
    N={}
    t=Tex(9,'MENUBUTTON')
    v,p=t.get(0);src=v.copy()
    for x in range(3,63):v[2:14,x]=src[2:14,64+(x-64)%4]
    v=draw(v,p,ink('전과 포인트','G11'),4,2,(255,255,255),out=(41,41,41),grad=((255,255,255),(222,222,222)));t.put(0,v)
    for k,s in {1:'다음',2:'뒤로',3:'종료',4:'메뉴',5:'결정',6:'시작',7:'종료',8:'정보',9:'이동',10:'대기'}.items():
        v,p=t.get(k);al={0:(5,6,7,8),1:(6,7,8,10),2:(5,6,7,8,9,10)}[1 if k in(2,3,10) else 2 if k in(4,8) else 0]
        v=colmode(v,(20 if k==4 else 22,2,62,14),al);a=ink(s,'G11')
        v=draw(v,p,a,(42 if k==4 else 37)-a.shape[1]//2,3,None or (255,255,255),out=(65,65,65),grad=((255,255,255),(226,226,226)));t.put(k,v)
    N.update(t.out())
    t=Tex(9,'COSTDISP')
    for k in(4,7,8,9):
        v,p=t.get(k);a=ink('물자량','G7');dk=5 if k==7 else 1
        v[1:8,1:25]=dk
        if k<8:v[7]=t.get(k)[0][7]
        v=draw(v,p,a,2,(8-a.shape[0])//2,(246,246,238));t.put(k,v)
    N.update(t.out())
    B0=(0,0,213);CY=(0,238,255)
    S1=[(0,B0),(.25,(0,120,238)),(.5,CY),(.68,(0,190,246)),(1,B0)]
    S2=[(0,(98,0,238)),(.35,(148,49,255)),(.6,(180,106,255)),(1,(82,0,189))]
    S3=[(0,(0,131,205)),(.35,(106,197,255)),(.55,(131,205,255)),(1,(0,106,172))]
    MT=[(0,(222,214,214)),(.5,(148,139,148)),(1,(98,57,74))];LO=[(0,(255,222,115)),(.45,(255,213,24)),(1,(172,115,8))]
    T_,Wh=(0,164,156),(255,255,255)
    for n,ks,s,f,kk,box,rc,gr,mx in [('NEXT_01',(0,),'연전','NH',2,(0,0,64,32),None,None,1.2),('NEXT_02',(0,),'전진','NH',2,(0,0,64,32),None,None,1.2),('NEXT_03',(0,),'후퇴','NH',2,(0,0,64,32),None,None,1.2),('NEXT_04',(0,),'후퇴','NH',2,(0,0,64,32),None,None,1.2),('NEXT_05',(0,),'계속','NH',2,(0,0,64,32),None,None,1.2),
        ('NEXT_03',(1,),'공격측','NE',1,(0,0,48,16),None,None,1.1),('NEXT_04',(1,),'방어측','NE',1,(0,0,48,16),None,None,1.1),
        ('BATTLESTART',(0,),'전','NH',2,(0,0,44,48),((57,49,74),(246,246,246)),MT,1.1),('BATTLESTART',(1,),'멸','NH',2,(0,0,48,48),((57,49,74),(246,246,246)),MT,1.1),
        ('BTL_LOST',(0,),'격','NH',2,(0,0,30,32),((49,41,41),Wh),LO,1.1),('BTL_LOST',(1,),'파','NH',2,(0,0,30,32),((49,41,41),Wh),LO,1.1),*[("BTL_LOST",(k,),c,"NH",2,(0,0,30,32),((49,41,41),Wh),LO,1.1) for k,c in((12,"기"),(13,"손"),(14,"실"))],
        ('BTL_INF_BNR00',(0,),'전투 개시','NH',2,(0,0,106,34),((65,8,0),(65,8,0)),None,1.3),('BTL_INF_BNR02',(0,),'전투 결과','NH',2,(0,0,110,26),None,None,1.3),
        ('BTL_BNR_UNIT',(2,),'스킬 발동','NH',2,(0,0,152,34),(T_,Wh),S1,1.25),('BTL_BNR_CHAR',(2,),'스킬 발동','NH',2,(0,0,152,34),(T_,Wh),S1,1.25),
        ('BTL_BNR_UNIT',(3,),'유닛 스킬','NH',2,(0,0,150,34),((0,74,115),Wh),S2,1.3),('BTL_BNR_CHAR',(3,),'캐릭터 스킬','NH',2,(0,0,152,34),((0,74,115),Wh),S3,1.3)]:
        t=Tex(9,n)
        if (9,n+'.GLD') in N:t.D=bytearray(N[9,n+'.GLD'])
        for k in ks:v,p=t.get(k);t.put(k,restyle(v,p,box,s,kk,rc,gr,font=f,maxsx=mx))
        N.update(t.out())
    t=Tex(9,'BATTLESTART');t.D=bytearray(N[9,'BATTLESTART.GLD']);v,p=t.get(15);v[:]=0;a=ink('기','G11')>.45;h,w=a.shape;A=place(v.shape,a*1.,8-w//2,8-h//2)>.5;v[dil(A)]=1;v[A]=5;t.put(15,v);N.update(t.out())
    t=Tex(9,'FORMATION_BUTTON');v,p=t.get(24);v[1:14,11:31]=3;a=ink('종료','G7')>.45;h,w=a.shape;A=place(v.shape,a*1.,21-w//2,7-h//2)>.5;v[dil(A)&(np.arange(32)<31)]=6;v[A]=7;t.put(24,v);N.update(t.out())
    t=Tex(9,'BATON_BG01');v,p=t.get(0);a=ink('바통 루트 선택','G11');v=colmode(v,(76,2,182,14),(3,4,5,6,7,8,11));v=draw(v,p,a,128-a.shape[1]//2,2,W_);t.put(0,v)
    z=v.copy();q=t.get(10);v,p=q;src=t.get(0)[0].copy();src=colmode(Tex(9,'BATON_BG01').get(0)[0],(76,2,182,14),(3,4,5,6,7,8,11));a=ink('역사의 바통을 어디로 이을까?','G11')
    g0=Tex(9,'BATON_BG01').get(0)[1]
    if np.array_equal(g0,p):v[2:14,30:226]=src[2:14,30:226]
    else:v[2:14,30:226]=near(g0[src[2:14,30:226]],p,list(range(1,len(p))))
    v=draw(v,p,a,128-a.shape[1]//2,2,W_);t.put(10,v);N.update(t.out())
    t=Tex(9,'HISTORY_MARK')
    def mk(v,a,x,y):
        h,w=a.shape;v[y-1:y+h+1,x-1:x+w+1]=4;v[y:y+h,x:x+w][a>0]=5
    for k,c in {18:'배속한계',19:'배치한계',20:'강화한계'}.items():
        v,p=t.get(k);v[:]=0
        for ch,(x,y) in zip(c,[(1,1),(22,1),(1,22),(22,22)]):
            a=ink(ch,'G9');h,w=a.shape;mk(v,a,x if x<9 else 31-w,y if y<9 else 31-h)
        t.put(k,v)
    v,p=t.get(17);v[:]=0;a=ink('출격중','G7');mk(v,a,31-a.shape[1],31-a.shape[0]);t.put(17,v);N.update(t.out())
    t=Tex(9,'SAVEMESSAGE')
    for k,s in {3:'저장하고 있습니다',4:'저장을 마쳤습니다',8:'시스템 데이터 작성 중',9:'시스템 데이터를 작성했습니다'}.items():
        v,p=t.get(k);y,x=np.nonzero(v);on=collections.Counter(v[v!=0].tolist()).most_common(1)[0][0];cx=(x.min()+x.max()+1)//2;cy=(y.min()+y.max()+1)//2;print(k,x.min(),x.max(),y.min(),y.max())
        a=ink(s,'G11');v[:]=0;y0=cy-a.shape[0]//2;x0=cx-a.shape[1]//2;v[y0:y0+a.shape[0],x0:x0+a.shape[1]][a>0]=on;t.put(k,v)
    N.update(t.out())
    t=Tex(9,'CLEARREQ')
    for k,s in {3:'승리 조건',4:'승리 조건',5:'패배 조건',6:'패배 조건'}.items():
        v,p=t.get(k);v=colsmooth(v,p,(36,3,114,21))
        a=ink(s,'N',18);v=draw(v,p,a,75-a.shape[1]//2,round(11.5-a.shape[0]/2),W_,shadow=(1,1,(0,0,0),.45));t.put(k,v)
    N.update(t.out())
    t=Tex(9,'RESULTBG')
    for k,s in {5:'전과 합계',6:'전과 합계',7:'전과 포인트',8:'전과 포인트'}.items():
        v,p=t.get(k)
        if k<7:v[6:26,18:84]=v[6:7,18:84];a=ink(s,'N',16);x,y=20,round(16-a.shape[0]/2)
        else:v[3:21,32:118]=v[3:4,32:118];a=ink(s,'N',14);x,y=75-a.shape[1]//2,round(11.5-a.shape[0]/2)
        v=draw(v,p,a,x,y,W_,shadow=(1,1,(0,0,0),.35));t.put(k,v)
    for k,s in {9:'획득 포인트',10:'소지 포인트'}.items():
        v,p=t.get(k);y,x=np.nonzero(v[:,:130]);on=collections.Counter(v[v!=0].tolist()).most_common(1)[0][0];v[:,:130]=0;a=ink(s,'G11');h,w=a.shape
        print(k,x.min(),x.max(),y.min(),y.max(),on);y0=(y.min()+y.max()+1-h)//2;v[y0:y0+h,x.max()+1-w:x.max()+1][a>0]=on;t.put(k,v)
    N.update(t.out())
    t=Tex(9,'SCN_CHART01');a,p=t.get(12);b,_=t.get(13);V=np.hstack([a[:,:126],b[:,:130]]);L=lum(p);S=p.max(1).astype(int)-p.min(1);X=[];Q=[]
    for x in range(70,202):    # 글자가 있는 열만 바탕색으로 되돌림
        z=[i for i in V[2:14,x].tolist() if p[i].max()<175 and S[i]>40]
        if len(z)>4:X.append(x);Q.append(np.median(p[z],0))
    Q=np.array(Q)
    for x in range(78,194):
        for y in range(2,14):
            i=V[y,x]
            if p[i].max()>=170 or S[i]<=40 or abs(p[i].astype(int)-[np.interp(x,X,Q[:,j]) for j in range(3)]).sum()>30:V[y,x]=near(np.array([[[np.interp(x,X,Q[:,j]) for j in range(3)]]]),p,list(range(1,len(p))))[0,0]
    k=ink('시나리오 차트','G11');V=draw(V,p,k,128-k.shape[1]//2,(16-k.shape[0])//2,W_);a[:,:126]=V[:,:126];b[:,:130]=V[:,126:];t.put(12,a);t.put(13,b);N.update(t.out())
    t=Tex(9,'RETIRE_BNR');g,p=t.get(2);l4,p4=t.get(4)
    for k in(6,7):
        v,p=t.get(k);v[8:32,78:178]=g[8:32,78:178]
        a=fit('퇴역 통지','SE',94,22,1.2);h,w=a.shape;x=128-w//2;y=11
        A=place(v.shape,a,x,y);G=np.array(Image.fromarray((A*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)))/255.*1.6;G=np.clip(G,0,1)
        img=p[v].astype(float);col=np.array([110,200,0.]);img=img*(1-G[...,None]*(.45 if k==6 else .9))+col*G[...,None]*(.45 if k==6 else .9)
        if k==7:img=img*(1-A[...,None])+255*A[...,None]
        q=near(img,p,list(range(1,len(p))));m=G>.03;v[m]=q[m];t.put(k,v)
    N.update(t.out())
    return N
def view(N,W=1560):
    import subprocess
    I=[]
    for (g,n) in N:
        n=n[:-4];old=F[g,n+'.GLD'];
        for tag in(0,1):
            F[g,n+'.GLD']=old if tag==0 else N[g,n+'.GLD'];L=images(g,n)
            if tag:
                for k,(o,m) in enumerate(zip(L0,L)):
                    if o[1] is None or o[1].tobytes()==m[1].tobytes():continue
                    for z in(o[1],m[1]):I.append((f'{n}{k}',z.resize((z.width*3,z.height*3),0)))
            L0=L
        F[g,n+'.GLD']=old
    shelf(I,'n_',W=W,H=1560)
if __name__=='__main__':view(make())
