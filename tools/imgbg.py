from kit import *
from PIL import ImageFilter
import struct
W_=(255,255,255)
class BG:
    def __init__(s,g,n):
        s.g,s.n=g,n;s.cb=bytearray(F[g,n+'.NCGR']);s.sb=bytearray(F[g,n+'.NSCR']);p=s.cb.index(b'RAHC');s.co=p+8+struct.unpack_from('<I',s.cb,p+28)[0]
        s.so=s.sb.index(b'NRCS')+20;s.t,b=chars(F[g,n+'.NCGR']);assert b==4;s.t=s.t.copy();s.P=pal(F[g,n+'.NCLR']);s.m=scr(F[g,n+'.NSCR'])[0][:4096].reshape(64,64).copy()
        s.o=bg(g,n)[1];s.img=s.P[s.o].astype(float);s.src=s.img.copy()
    def wipe(s,box,thr=130,grow=2,fn=None,ax='both'):
        x0,y0,x1,y1=box;R=s.img[y0-1:y1+1,x0-1:x1+1];m=(fn(R) if fn else R.min(-1)>thr);m[[0,-1]]=False;m[:,[0,-1]]=False
        for i in range(grow):m=dil(m)
        m[[0,-1]]=False;m[:,[0,-1]]=False;H,W=m.shape;out=R.copy()
        yy,xx=np.nonzero(m)
        for y,x in zip(yy,xx):
            c=[];
            for dy,dx in ((0,1),(1,0)):
                if ax=='h' and dy or ax=='v' and dx:continue
                q=[]
                for s_ in(-1,1):
                    a,b,k=y,x,0
                    while 0<=a<H and 0<=b<W and m[a,b]:a+=dy*s_;b+=dx*s_;k+=1
                    if 0<=a<H and 0<=b<W:q.append((k,R[a,b]))
                c+=q
            w=np.array([1/k**2 for k,_ in c]);out[y,x]=(np.array([v for _,v in c])*w[:,None]).sum(0)/w.sum()
        s.img[y0-1:y1+1,x0-1:x1+1]=out
    def txt(s,a,x,y,col=W_,out=None,outa=1.,shadow=None,grad=None,diag=True,outn=1):
        A=place(s.img.shape[:2],a,x,y)
        if shadow:
            dx,dy,c,al=shadow;S=np.roll(np.roll(A,dy,0),dx,1)*al;s.img[:]=s.img*(1-S[...,None])+np.array(c)*S[...,None]
        if out is not None:
            m=A>.35
            for i in range(outn):m=dil(m,diag)
            s.img[m]=s.img[m]*(1-outa)+np.array(out)*outa
        C=np.zeros(s.img.shape);C[:]=col
        if grad:
            gx=[g[0] for g in grad]
            for r in range(a.shape[0]):C[y+r]=[np.interp(r/max(1,a.shape[0]-1),gx,[float(g[1][j]) for g in grad]) for j in range(3)]
        s.img[:]=s.img*(1-A[...,None])+C*A[...,None]
    def out(s):
        use=collections.Counter((s.m&1023).reshape(-1).tolist());ch=(np.abs(s.img-s.src).max(-1)>.5);cells=[]
        for r in range(64):
            for c in range(64):
                if ch[r*8:r*8+8,c*8:c*8+8].any():cells.append((r,c));use[int(s.m[r,c]&1023)]-=1
        free=[i for i in range(1,min(1024,len(s.t))) if use[i]<=0 and (i in use or not s.t[i].any())];made={}
        for r,c in cells:
            e=int(s.m[r,c]);pn=e>>12;P=s.P[pn*256:pn*256+256];I=s.img[r*8:r*8+8,c*8:c*8+8];M=ch[r*8:r*8+8,c*8:c*8+8]
            T=s.o[r*8:r*8+8,c*8:c*8+8]-pn*256;T=T.copy();us=sorted(set(range(1,256)));q=near(np.clip(np.round(I),0,255),P,us);T[M]=q[M];k=(T.astype(np.uint8).tobytes())
            if k not in made:
                if not free:raise Exception(f'{s.n} 타일 부족')
                i=free.pop(0);made[k]=i;s.t[i]=T
            s.m[r,c]=made[k]|pn<<12
        s.cb[s.co:s.co+s.t.size]=s.t.astype(np.uint8).tobytes();s.sb[s.so:s.so+8192]=s.m.astype('<u2').tobytes()
        return {(s.g,s.n+'.NCGR'):bytes(s.cb),(s.g,s.n+'.NSCR'):bytes(s.sb)}
ST={0:'오프닝 세레모니',1:'작은 싸움',2:'화이트베이스를 지켜라',3:'사람의 힘',4:'보급전',5:'테스트 스테이지',7:'최빈 전선',8:'MS 자쿠',9:'대패주 레이스',10:'티안무의 싸움',11:'지상전',12:'북미 대전',13:'캘리포니아 함락',14:'멕시코 라인',15:'자브로 공방전/전편',16:'자브로 공방전/후편',17:'반격의 봉화',18:'정글의 G',19:'떨리는 산/전편',20:'떨리는 산/후편',21:'홍콩 탈환',22:'홍콩 공방전',23:'양면 작전',24:'마 라인',25:'오데사 작전',26:'영광의 최후',27:'추격전',28:'전선 정리',29:'중립국의 슬픔',30:'도즐의 실책',31:'솔로몬의 싸움',32:'공포!/기동 빅 잠',33:'아 바오아 쿠',34:'시작의 끝',35:'되살아나는 건담',36:'레지스탕스',37:'루나리언과의 거래',38:'우주의 로빈 후드',39:'물의 별의 정상',40:'지온 재림',41:'루나리언의 태동',42:'연방 최대의 실책',43:'저지 한계점의 싸움',44:'빼앗긴 아이돌',45:'반역자에게 죽음을',46:'허공의 참극',47:'달에 전화는 피고',48:'덫과 사냥꾼',49:'밀림을 태우는 업화',50:'강화인간의 댄스',51:'홍콩 쇼',52:'하늘로 가는 계단',53:'킬 킬 뱅 뱅',54:'다카르를 곁눈질로',55:'금빛 저격수',56:'배신의 우주',57:'승자 없는 싸움',58:'여신들의 전장',59:'삼파전',60:'이상을 위한 제물',61:'건담 파괴 작전',62:'끝의 시작',63:'쓰러지는 거신',64:'일년전쟁의 상흔',65:'달을 쏘는 유성',66:'영광의 낙일',67:'돌아갈 곳'}
def shear(a,k):
    h,w=a.shape;I=Image.fromarray((a*255).astype(np.uint8));W=w+int(h*k)+1
    return np.array(I.transform((W,h),Image.AFFINE,(1,k,-h*k,0,1,0),Image.BICUBIC))/255.
def ital(t,W,H,k,f='NH'):
    b=ink(t,f,96);b=shear(b,k);x=np.nonzero(b.max(0)>.1)[0];b=b[:,x[0]:x[-1]+1]
    return np.array(Image.fromarray((b*255).astype(np.uint8)).resize((W,H),Image.LANCZOS))/255.
def logo(b,i):
    s=b.img;bgc=s[0,0].copy()
    if i<=16 or 21<=i<=28 or 30<=i<=34:
        s[138:145,222:250]=bgc;b.txt(ink('기동전사','G7',gap=-1),222,136,(0,95,130))
        z=s[143:161,200:251];m=dil(z[...,0]>z[...,2]+45);z[m]=(8,8,8)
        a=ital('건담',44,14,.25);b.txt(a,204,145,(205,165,45),out=(8,8,8))
    elif i in(17,18,19,20):
        s[147:156,192:250]=bgc;b.txt(ink('기동전사 건담','G7'),197,147,(240,95,45))
        g=[(0,(75,90,40)),(.5,(98,115,55)),(1,(60,75,35))]
        s[150:177,141:160]=bgc;b.txt(fit('제','NR',16,23,2),142,152,grad=g);s[157:177,218:250]=bgc;b.txt(fit('소대','NR',29,17,2),219,158,grad=g)
    elif i==29:
        s[158:180,128:248]=bgc;b.txt(fit('주머니 속의 전쟁','SE',114,15,1.4),131,161,(20,75,120))
    elif i in(40,41,42,43,64):
        s[133:146,150:240]=255;b.txt(ink('기동전사 건담 0083','G7'),154,136,W_,out=(0,0,0))
    else:
        q=s[147:160,151:187];m=(q.max(-1)-q.min(-1)<45);q[m]=(0,82,115)
        z=s[150:180,186:254];r=z[...,0]>z[...,2]+35;m=dil(dil(dil(r)));z[m]=(0,82,115) if True else 0
        b.txt(ink('기동전사','G7'),154,150,W_,out=(0,0,0))
        a=ital('건담',58,19,.25);b.txt(a,190,155,(190,62,62),out=(28,20,44),outn=2)
def six():
    N={}
    for i in range(68):
        n=f'ST{i:02d}'
        if (6,n+'.NCGR') not in F:continue
        b=BG(6,n);s=b.img[:192,:256];c=s[0,0].copy()
        if i in ST:
            L=ST[i].split('/');z=np.abs(s[48:137]-c).max(-1)>40;z[78:,120:]=False;z[80:,:]&=(i in(15,16,19,20));ys=np.nonzero(z.any(1))[0]+48
            dark=lum(c.reshape(1,3))[0]<900;cols=(255,255,255) if dark and c[2]<60 else (0,0,0) if c[2]<200 else (24,24,24)
            rows=[];k=ys[0];p=ys[0]
            for y in ys[1:]:
                if y-p>4:rows.append((k,p));k=y
                p=y
            rows.append((k,p));xx=np.nonzero(z.any(0))[0]
            if len(rows)!=len(L):print(n,'줄 수',rows,L)
            for (y0,y1),t in zip(rows,L):
                xx=np.nonzero((np.abs(s[y0:y1+1]-c).max(-1)>40).any(0))[0];cx=(xx[0]+xx[-1]+1)/2
                s[y0-2:y1+3,max(0,xx[0]-3):xx[-1]+4]=c;f='SE' if i in(29,40,41,42,43,64) else 'NE';sz=24
                while True:
                    a=ink(t,f,sz)
                    if a.shape[1]<=248:break
                    sz-=1
                b.txt(a,round(cx-a.shape[1]/2),round((y0+y1+1-a.shape[0])/2),cols)
        logo(b,i);N.update(b.out())
    return N
def tbar(b,box,t,f='G11',size=None,cx=None,shadow=None,out=None,outa=1.,col=W_,**k):
    x0,y0,x1,y1=box;b.wipe(box,**k);a=ink(t,f,size);h,w=a.shape;b.txt(a,round((x0+x1-w)/2) if cx is None else cx-w//2,round((y0+y1-h)/2),col,shadow=shadow,out=out,outa=outa)
AR=[((7,163,42,174),'무기적성'),((55,163,90,174),'공격보정'),((103,163,138,174),'방어보정'),((154,163,189,174),'지형속성')]
def small(b,box,t,bgfn):
    x0,y0,x1,y1=box
    bgfn(b.img,box);a=ink(t,'G9');h,w=a.shape;b.txt(a,round((x0+x1-w)/2),round((y0+y1-h)/2),W_,out=(34,34,34))
def rowlerp(im,box):
    x0,y0,x1,y1=box
    for y in range(y0,y1):
        l,r=im[y,x0-1].copy(),im[y,x1].copy()
        for x in range(x0,x1):im[y,x]=l+(r-l)*(x-x0+1)/(x1-x0+1)
def four():
    N={}
    for n in('OPERATION','INFO_BG'):
        b=BG(4,n)
        for bx,t in AR:small(b,(bx[0]-2,bx[1],bx[2]+2,bx[3]),t,rowlerp)
        small(b,(214,147,243,159),'물자량',rowlerp)
        if n=='OPERATION':
            tbar(b,(92,2,167,14),'스테이지 정보',thr=100,ax='h',shadow=(1,1,(0,0,0),.5),grow=2)
            b.wipe((219,22,250,32),thr=60,grow=2,ax='h');a=ink('턴','G11');b.txt(a,248-a.shape[1],21,W_)
            for y in(75,123):small(b,(146,y,174,y+12),'물자량',rowlerp)
        else:
            for (x,y,w_,t) in((0,0,(96,160),'팀 정보'),(256,0,(90,166),'유닛 정보'),(0,256,(84,172),'편성 팀 정보'),(256,256,(77,177),'캐릭터 정보')):
                tbar(b,(x+w_[0],y+2,x+w_[1],y+14),t,cx=x+128,thr=100,ax='h',grow=2,shadow=(1,1,(0,0,0),.5))
            for x,y0,n_ in((0,40,5),(256,32,6),(0,272,5),(128,272,5)):
                for i,t in enumerate(('공격','방어','이동','소비','보급','기동')[:n_]):
                    y=y0+16*i;rowlerp(b.img,(x+4,y+2,x+29,y+13));a=ink(t,'G11');b.txt(a,x+17-a.shape[1]//2,y+8-a.shape[0]//2,W_,shadow=(1,1,(0,0,0),.4))
            rowlerp(b.img,(163,34,190,47));a=ink('기체수','G9');b.txt(a,163,36,W_)
            rowlerp(b.img,(234,34,249,47));a=ink('기','G11');b.txt(a,236,36,W_)
            for x,y in((162,83),(418,83),(34,355),(162,355)):
                rowlerp(b.img,(x+5,y,x+86,y+12))
                for i,t in enumerate('육황수공우'):a=ink(t,'G11');b.txt(a,x+13+16*i-a.shape[1]//2,y+1,W_)
        N.update(b.out())
    b=BG(4,'BATTLE_BG_OVER01');tbar(b,(90,113,166,126),'전투 결과 예측',thr=120,ax='h',grow=1)
    for x in(0,128):
        for x0,t,g in((16,'전투 전',[(0,(65,125,215)),(.5,(235,245,255)),(1,(65,125,215))]),(64,'전투 후',[(0,(215,70,35)),(.6,(225,190,40)),(1,(215,110,35))])):
            b.wipe((x+x0,131,x+x0+33,142),grow=1,fn=lambda R:R.max(-1)>75);a=ink(t,'G9');b.txt(a,x+x0+16-a.shape[1]//2,132,grad=g)
        b.wipe((x+102,155,x+122,174),grow=1,fn=lambda R:(R.min(-1)>60)|((R[...,1]>R[...,0]+22)&(x==0)&(R[...,1]>R[...,2])));a=fit('기','NE',15,15,1.1);b.txt(a,x+104,157,W_,out=(20,40,35))
    N.update(b.out())
    b=BG(4,'SCENARIO_MENU_BG');tbar(b,(74,2,184,14),'시나리오 메뉴',thr=100,ax='h',shadow=(1,1,(0,0,0),.5),grow=2)
    b.wipe((8,177,180,190),thr=120,grow=2,ax='h');b.txt(ink('시나리오 흐름을 확인합니다','G11'),10,178,W_,shadow=(1,1,(0,0,0),.6))
    rowlerp(b.img,(215,178,246,190));a=ink('뒤로','G11');b.txt(a,230-a.shape[1]//2,178,W_,out=(60,60,60));N.update(b.out())
    for n,y,c in(('TITLE',115,(235,235,235)),('OMAKEBG01',126,(95,95,95))):
        b=BG(4,n);b.wipe((87,y-1,168,y+9),grow=1,fn=lambda R:(R.min(-1)>(105 if n=='TITLE' else 42))&(R.max(-1)-R.min(-1)<60));a=ink('엠블렘 오브 건담','G9');b.txt(a,128-a.shape[1]//2,y-1,c,out=(8,8,10) )
        if n=='TITLE':b.wipe((167,179,254,191),grow=1,thr=60);b.txt(ink('소츠·선라이즈','G11'),170,180,(235,235,235))
        N.update(b.out())
    b=BG(8,'STAFF_20');b.img[97:113,18:238]=255;a=fit('주식회사 반다이남코 게임스','SE',212,14,1.1);b.txt(a,128-a.shape[1]//2,98,(0,0,0));N.update(b.out())
    return N
def view(N,name,cols=4,z=2):
    L=[]
    for (g,n) in N:
        if not n.endswith('NSCR'):continue
        sv=F[g,n],F[g,n[:-4]+'NCGR'];F[g,n]=N[g,n];F[g,n[:-4]+'NCGR']=N[g,n[:-4]+'NCGR'];r,o=bg(g,n[:-5]);F[g,n],F[g,n[:-4]+'NCGR']=sv
        L.append((n,Image.fromarray(r[:192,:256]).resize((256*z,192*z),0)))
    sheet(L,cols,f'shots/{name}.png')
if __name__=='__main__':
    if sys.argv[1]=='4':
        N=four();view(N,'b4',2,4);sv=dict(F);F.update(N);Image.fromarray(bg(4,'INFO_BG')[0][:448]).resize((1536,1344),0).save('shots/ib.png');F.update(sv)
    else:
        N=six();view({k:N[k] for i in (8,15,16,17,20,32,35,59,64) for k in N if f'ST{i:02d}' in k[1]},'b6_0',3,3)
