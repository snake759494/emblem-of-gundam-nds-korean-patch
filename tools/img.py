# 이미지 렌더: NCGR/NCLR/NSCR, AGL/GLD
from cm import *
import struct,numpy as np
from PIL import Image
def pal(b):
    p=b.index(b'TTLP');z=struct.unpack_from('<I',b,p+4)[0];n=struct.unpack_from('<I',b,p+16)[0];o=struct.unpack_from('<I',b,p+20)[0]
    d=np.frombuffer(b[p+8+o:p+z],'<u2');d=d.astype(int)
    return np.stack([(d&31)*255//31,(d>>5&31)*255//31,(d>>10&31)*255//31],1).astype(np.uint8)
def chars(b):
    p=b.index(b'RAHC');bpp=struct.unpack_from('<I',b,p+12)[0];n=struct.unpack_from('<I',b,p+24)[0];o=struct.unpack_from('<I',b,p+28)[0]
    d=np.frombuffer(b[p+8+o:p+8+o+n],np.uint8)
    if bpp==3:d=np.stack([d&15,d>>4],1).reshape(-1)
    return d.reshape(-1,8,8),bpp
def scr(b):
    p=b.index(b'NRCS');w,h=struct.unpack_from('<HH',b,p+8);n=struct.unpack_from('<I',b,p+16)[0]
    return np.frombuffer(b[p+20:p+20+n],'<u2'),w,h
def bg(g,n):
    c,bpp=chars(F[g,n+'.NCGR']);P=pal(F[g,n+'.NCLR']);m,w,h=scr(F[g,n+'.NSCR'])
    W=w//8;H=h//8;o=np.zeros((h,w),int)
    for i,e in enumerate(m[:W*H]):
        t=c[e&1023] if (e&1023)<len(c) else np.zeros((8,8),np.uint8)
        if e&1024:t=t[:,::-1]
        if e&2048:t=t[::-1]
        o[i//W*8:i//W*8+8,i%W*8:i%W*8+8]=t.astype(int)+((e>>12)*(16 if bpp==3 else 256))
    return P[o%len(P)],o
def sheet(L,cols,name,lab=True):
    from PIL import ImageDraw
    w=max(i.width for _,i in L);h=max(i.height for _,i in L)+10;r=-(-len(L)//cols)
    S=Image.new('RGB',(cols*(w+2),r*(h+2)),(255,0,255));D=ImageDraw.Draw(S)
    for k,(n,i) in enumerate(L):
        x=k%cols*(w+2);y=k//cols*(h+2);S.paste(i,(x,y+10));D.text((x,y),n,fill=(255,255,255))
    S.save(name)
