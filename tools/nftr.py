import struct,numpy as np
class NFTR:
    def __init__(s,b):
        s.b=b;assert b[:4]==b'RTFN'
        s.hdr=b[:16];p=16;s.maps=[];s.wid={};s.cmap={}
        n=struct.unpack_from('<H',b,14)[0]
        while p<len(b)-8:
            m=b[p:p+4][::-1];z=struct.unpack_from('<I',b,p+4)[0]
            if z==0:break
            if m==b'FINF':s.finf=b[p:p+z]
            elif m==b'CGLP':
                s.w,s.h,s.sz,s.bl,s.mw,s.bpp,s.rot=struct.unpack_from('<BBHbBBB',b,p+8);g=b[p+16:p+z]
                s.n=len(g)//s.sz;s.g=[g[i*s.sz:(i+1)*s.sz] for i in range(s.n)]
            elif m==b'CWDH':
                a,c,_=struct.unpack_from('<HHI',b,p+8)
                for i in range(a,c+1):s.wid[i]=struct.unpack_from('<bBB',b,p+16+3*(i-a))
            elif m==b'CMAP':
                a,c,t,_=struct.unpack_from('<HHII',b,p+8);q=p+20;s.maps.append((hex(a),hex(c),t))
                if t==0:
                    k=struct.unpack_from('<H',b,q)[0]
                    for i in range(a,c+1):s.cmap[i]=k+i-a
                elif t==1:
                    for i in range(a,c+1):
                        k=struct.unpack_from('<H',b,q+2*(i-a))[0]
                        if k!=0xffff:s.cmap[i]=k
                else:
                    k=struct.unpack_from('<H',b,q)[0]
                    for i in range(k):
                        x,y=struct.unpack_from('<HH',b,q+2+4*i);s.cmap[x]=y
            p+=z
    def img(s,i):
        bits=np.unpackbits(np.frombuffer(s.g[i],np.uint8));k=s.w*s.h*s.bpp;v=bits[:k].reshape(-1,s.bpp)
        return (v*(1<<np.arange(s.bpp)[::-1])).sum(1).reshape(s.h,s.w)
    def width(s,t):
        x=0
        for c in t:
            e=c.encode('cp932');k=int.from_bytes(e,'big')
            x+=s.wid.get(s.cmap.get(k,0),(0,s.w,s.w))[2]
        return x
