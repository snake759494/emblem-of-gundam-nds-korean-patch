import numpy as np,numba as nb,struct,hashlib,os
@nb.njit(cache=True)
def _c(d,out):
    n=len(d);H=np.full(65536,-1,np.int32);P=np.full(n+1,-1,np.int32);i=0;o=0
    while i<n:
        f=o;o+=1;fl=0
        for b in range(8):
            if i>=n:break
            bl=0;bd=0
            if i+2<n:
                h=((d[i]<<8|d[i+1])*31+d[i+2]*2459)&65535;j=H[h];t=0;m=min(18,n-i)
                while j>=0 and i-j<=4096 and t<256:
                    if i-j>1:
                        l=0
                        while l<m and d[j+l]==d[i+l]:l+=1
                        if l>bl:
                            bl=l;bd=i-j
                            if l==m:break
                    j=P[j];t+=1
            if bl>=3:
                fl|=128>>b;out[o]=(bl-3)<<4|(bd-1)>>8;out[o+1]=(bd-1)&255;o+=2;s=bl
            else:out[o]=d[i];o+=1;s=1
            for k in range(s):
                if i+2<n:
                    h=((d[i]<<8|d[i+1])*31+d[i+2]*2459)&65535;P[i]=H[h];H[h]=i
                i+=1
        out[f]=fl
    return o
def comp(b):
    a=np.frombuffer(bytes(b),np.uint8).astype(np.int64);out=np.zeros(len(a)*9//8+16,np.int64);n=_c(a,out)
    return struct.pack('<I',0x10|len(b)<<8)+out[:n].astype(np.uint8).tobytes()
