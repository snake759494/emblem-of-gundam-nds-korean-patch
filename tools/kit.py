# 이미지 한글화 공용 도구
from agl import *
from PIL import ImageFont,ImageDraw
import collections,functools
B='../'
FN={'G11':('Galmuri11.ttf',12),'G9':('Galmuri9.ttf',10),'G7':('Galmuri7.ttf',8),'G11B':('Galmuri11-Bold.ttf',12),'G14':('Galmuri14.ttf',15),'G11C':('Galmuri11-Condensed.ttf',12)}
@functools.lru_cache(None)
def fnt(f,s):return ImageFont.truetype(f if 'Galmuri' in f else B+f,s)
def ink(t,f,size=None,gap=0,sx=1.0,h=None):
    '''글자 농도(0~1) 배열, 여백 없이'''
    if f in FN:
        F0=fnt(*FN[f]);mode='1'
    else:F0=fnt({'N':'NanumSquareNeo-cBd.ttf','NE':'NanumSquareNeo-dEb.ttf','NH':'NanumSquareNeo-eHv.ttf','NR':'NanumSquareNeo-bRg.ttf','S':'SeoulHangangB.ttf','SE':'SeoulHangangEB.ttf','SM':'SeoulHangangM.ttf'}[f],size);mode='L'
    I=Image.new(mode,(1400,200));D=ImageDraw.Draw(I);x=10
    if gap==0:D.text((x,40),t,font=F0,fill=255 if mode=='L' else 1)
    else:
        for c in t:D.text((x,40),c,font=F0,fill=255 if mode=='L' else 1);x+=D.textlength(c,font=F0)+gap
    a=np.array(I).astype(float);a=a/255 if mode=='L' else a.astype(float)
    y,x=np.nonzero(a>.05);a=a[y.min():y.max()+1,x.min():x.max()+1]
    if sx!=1 or h:
        w=round(a.shape[1]*sx);a=np.array(Image.fromarray((a*255).astype(np.uint8)).resize((w,h or a.shape[0]),Image.LANCZOS))/255.
    return a
def dil(m,diag=True):
    p=np.pad(m,1);o=p.copy()
    for dy in(-1,0,1):
        for dx in(-1,0,1):
            if diag or not(dx and dy):o|=np.roll(np.roll(p,dy,0),dx,1)
    return o[1:-1,1:-1]
def place(shape,a,x,y):
    o=np.zeros(shape);h,w=a.shape;y0=max(0,y);x0=max(0,x);y1=min(shape[0],y+h);x1=min(shape[1],x+w)
    if y1>y0 and x1>x0:o[y0:y1,x0:x1]=a[y0-y:y1-y,x0-x:x1-x]
    if (y0,x0,y1,x1)!=(y,x,y+h,x+w):print('  !! 잘림',shape,a.shape,x,y)
    return o
def near(rgbimg,pal,ok):
    p=pal[ok].astype(int);d=((rgbimg.reshape(-1,1,3).astype(int)-p[None])**2*np.array([3,4,2])).sum(-1)
    return np.array(ok)[d.argmin(1)].reshape(rgbimg.shape[:2])
class Tex:
    def __init__(s,g,n):
        s.g,s.n=g,n;s.D=bytearray(F[g,n+'.GLD']);s.r,s.T,s.P,q=tex(g,n);s.d=dims(s.r,len(s.T));s.C=rgb(s.P)
    def get(s,k):
        w,h=s.d[k];x=s.r[k];v,s.a=dec(x,s.T,s.P,w,h);n={1:32,2:4,3:16,4:256,6:8}[x[1]];b=x[0]*(8 if x[1]!=2 else 4);p=s.C[b:b+n];return v.copy(),p
    def put(s,k,v):
        x=s.r[k];f=x[1];z=v.reshape(-1).astype(np.uint8)
        if f==3:z=z[::2]|z[1::2]<<4
        elif f==2:z=z[::4]|z[1::4]<<2|z[2::4]<<4|z[3::4]<<6
        elif f!=4:raise Exception('형식')
        s.D[28+x[6]:28+x[6]+len(z)]=z.tobytes()
    def out(s):return {(s.g,s.n+'.GLD'):bytes(s.D)}
def lum(p):return p.astype(int)@np.array([3,5,2])
def rings(v,k):
    '''투명(0)에서 떨어진 깊이'''
    m=v!=0;d=np.zeros(v.shape,int);cur=~m;p=np.pad(cur,1,constant_values=True)
    for i in range(1,k+1):
        q=p.copy()
        for dy in(-1,0,1):
            for dx in(-1,0,1):q|=np.roll(np.roll(p,dy,0),dx,1)
        n=(q&~p)[1:-1,1:-1];d[n]=i;p=q
    d[m&(d==0)]=k+1;return d
def fit(t,f,W,H,maxsx=1.25,gap=0):
    """크게 그린 뒤 원본 글자 상자 크기(W×H)에 맞춰 축소"""
    b=ink(t,f,96,gap=gap);h,w=b.shape;nw=min(W,round(w*H/h*maxsx))
    return np.array(Image.fromarray((b*255).astype(np.uint8)).resize((nw,H),Image.LANCZOS))/255.
def restyle(v,p,box,a,k,ringcol=None,grad=None,pos=None,shift=(0,0),font=None,maxsx=1.25,th=.45):
    """투명 바탕의 테두리 글자. a=배열 또는 문자열(원본 상자에 맞춤). grad=[(위치0~1,RGB)…]"""
    x0,y0,x1,y1=box;o=v[y0:y1,x0:x1];d=rings(o,k);H,W=o.shape
    yy,xx=np.nonzero(o);X0,X1,Y0,Y1=xx.min()+k,xx.max()+1-k,yy.min()+k,yy.max()+1-k
    if isinstance(a,str):a=fit(a,font,X1-X0,Y1-Y0,maxsx)
    if ringcol is None:ringcol=[p[collections.Counter(o[d==i].tolist()).most_common(1)[0][0]] for i in range(1,k+1)]
    h,w=a.shape
    if pos is None:pos=((X0+X1-w)//2+shift[0],(Y0+Y1-h)//2+shift[1])
    if grad is None:
        c=[]
        for y in range(Y0,Y1):
            z=o[y][d[y]>k]
            if len(z)>2:z=sorted(z,key=lambda q:lum(p[q]));c.append(((y-Y0)/max(1,Y1-Y0-1),p[z[int(len(z)*.7)]]))
        grad=c
    A=place((H,W),a,*pos);m=A>th;M=[m]
    for i in range(k):M.append(dil(M[-1],diag=(i%2==0)))
    img=np.zeros((H,W,3))
    for i in range(k,0,-1):img[M[i]]=ringcol[k-i]
    gx=[g[0] for g in grad]
    for y in range(H):
        t=(y-pos[1])/max(1,h-1);c=np.array([np.interp(t,gx,[float(g[1][j]) for g in grad]) for j in range(3)])
        img[y]=img[y]*(1-A[y][:,None])+c*A[y][:,None]
    ok=sorted(set(o[o!=0].tolist()));q=near(img,p,ok);q[~M[k]]=0
    v=v.copy();v[y0:y1,x0:x1]=q;return v
def colmode(v,box,allow):
    """세로로 같은 바탕: 열마다 바탕색 중 가장 많은 색으로 메움"""
    x0,y0,x1,y1=box;v=v.copy()
    for x in range(x0,x1):
        c=[i for i in v[y0:y1,x].tolist() if i in allow]
        if not c:c=[i for i in v[y0:y1,max(x0,x-1)].tolist() if i in allow]
        v[y0:y1,x]=collections.Counter(c).most_common(1)[0][0] if c else v[y0,x-1]
    return v
def draw(v,p,a,x,y,col,out=None,outn=1,shadow=None,skip0=True,diag=True,ok=None,grad=None):
    '''불투명 바탕 위 글자'''
    A=place(v.shape,a,x,y);img=p[v].astype(float);t=np.zeros(v.shape,bool)
    if shadow:
        dx,dy,c,al=shadow;S=np.roll(np.roll(A,dy,0),dx,1)*al;img=img*(1-S[...,None])+np.array(c)*S[...,None];t|=S>0
    if out is not None:
        m=A>.35
        for i in range(outn):m=dil(m,diag)
        img[m]=out;t|=m
    C=np.zeros(v.shape+(3,));C[:]=col
    if grad:
        for r in range(a.shape[0]):
            if 0<=y+r<v.shape[0]:C[y+r]=np.array(grad[0])+(np.array(grad[1],float)-grad[0])*r/max(1,a.shape[0]-1)
    img=img*(1-A[...,None])+C*A[...,None];t|=A>0
    q=near(img,p,ok or list(range(1 if skip0 else 0,len(p))));v=v.copy();v[t]=q[t];return v
def colfill(v,box,rows):
    '''세로로 같은 바탕: 깨끗한 줄(rows)을 번갈아 복사'''
    x0,y0,x1,y1=box;v=v.copy()
    for i,y in enumerate(range(y0,y1)):v[y,x0:x1]=v[rows[(y)%len(rows)],x0:x1]
    return v
def colsmooth(v,p,box):
    """열마다 채도 있는 바탕색을 고르고, 없으면 가로로 보간"""
    x0,y0,x1,y1=box;v=v.copy();S=p.max(1).astype(int)-p.min(1);L=lum(p);X=[];C=[]
    for x in range(x0-4,x1+4):
        z=[i for i in v[y0+1:y1-1,x].tolist() if S[i]>70]
        if len(z)>4:
            z=sorted(z,key=lambda i:S[i]);X.append(x);C.append(p[z[int(len(z)*.8)]].astype(float))
    C=np.array(C);K=[np.median(C[max(0,i-3):i+4],0) for i in range(len(C))];K=np.array(K)
    for x in range(x0,x1):
        c=np.array([np.interp(x,X,K[:,j]) for j in range(3)]);v[y0:y1,x]=near(c.reshape(1,1,3),p,list(range(1,len(p))))[0,0]
    return v
