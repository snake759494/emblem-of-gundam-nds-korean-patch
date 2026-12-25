from img import *
def tex(g,n,A=None,D=None):
    A=A or F[g,n+'.AGL'];D=D or F[g,n+'.GLD'];sz,nn,_,nt=struct.unpack_from('<4H',A,8)
    best=None
    for q in range(0x40,len(A)-16*nt+1,2):
        if A[q+4:q+6]!=b'\0\0' or A[q+6:q+8]!=b'\1\0':continue
        r=[struct.unpack_from('<6HI',A,q+16*i) for i in range(nt)]
        if all(x[2]==i and 0<x[1]<8 and x[4]<8 and x[5]<8 and x[3]==1 for i,x in enumerate(r)):best=(q,r)
    if not best:return None
    ts,ps=struct.unpack_from('<II',D,0x14);return best[1],D[28:28+ts],np.frombuffer(D[28+ts:28+ts+ps],'<u2').astype(int),best[0]
BPP={1:8,2:2,3:4,4:8,6:8,7:16}
def dims(r,ts):
    o=sorted({x[6] for x in r}|{ts});L=[]
    for x in r:
        nx=min([y for y in o if y>x[6]] or [ts]);w=8<<x[4];h=min(8<<x[5],(nx-x[6])*8//BPP[x[1]]//w);L.append((w,h))
    return L
def dec(x,T,P,w,h):
    f=x[1];b=np.frombuffer(T[x[6]:x[6]+w*h*BPP[f]//8],np.uint8);a=None
    if f==2:v=np.stack([b&3,b>>2&3,b>>4&3,b>>6],1).reshape(-1)
    elif f==3:v=np.stack([b&15,b>>4],1).reshape(-1)
    elif f==1:v=b&31;a=(b>>5)*36
    elif f==6:v=b&7;a=(b>>3)*8
    elif f==4:v=b
    else:v=np.zeros(w*h,int)
    return v.reshape(h,w).astype(int),a
def rgb(d): return np.stack([(d&31)*255//31,(d>>5&31)*255//31,(d>>10&31)*255//31],-1).astype(np.uint8)
def images(g,n):
    t=tex(g,n)
    if not t:return None
    r,T,P,q=t;L=[]
    for x,(w,h) in zip(r,dims(r,len(T))):
        if w*h==0:L.append((x,None));continue
        v,a=dec(x,T,P,w,h);c=rgb(P[np.minimum(x[0]*(8 if x[1]!=2 else 4)+v,len(P)-1)]) if len(P) else np.zeros((h,w,3),np.uint8)
        if a is not None:c=(c.astype(int)*a.reshape(h,w,1)//255).astype(np.uint8)
        L.append((x,Image.fromarray(c)))
    return L
def shelf(items,name,W=1500,H=1700,lab=14):
    from PIL import ImageDraw
    S=Image.new('RGB',(W,H),(70,0,70));D=ImageDraw.Draw(S);x=y=mh=0;pg=0
    for n,i in items:
        if i is None:continue
        if x+max(i.width,60)>W:x=0;y+=mh+12;mh=0
        if y+i.height+12>H:S.save(f'shots/{name}{pg}.png');pg+=1;S.paste((70,0,70),(0,0,W,H));x=y=mh=0
        D.text((x,y),n,fill=(255,255,0));S.paste(i,(x,y+11));x+=max(i.width,90)+4;mh=max(mh,i.height)
    S.crop((0,0,W,y+mh+14)).save(f'shots/{name}{pg}.png');print(name,pg)
