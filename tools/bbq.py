import struct
def secs(b):
    n=struct.unpack_from('<I',b,0x14)[0]
    return [(0x18+20*i,)+struct.unpack_from('<5I',b,0x18+20*i) for i in range(n)]
def strs(b):
    p,ty,o,c,q,s=secs(b)[-1]
    if ty!=7:return None
    P=struct.unpack_from(f'<{c}I',b,p+o);d=p+q
    return [b[d+x:b.index(b'\0',d+x)] for x in P]
def rebuild(b,S):
    b=bytearray(b);p,ty,o,c,q,s=secs(b)[-1];assert len(S)==c
    out=bytearray();P=[]
    for x in S:P.append(len(out));out+=x+b'\0'
    struct.pack_into(f'<{c}I',b,p+o,*P);struct.pack_into('<I',b,p+16,len(out))
    r=b[:p+q]+out
    return bytes(r+b'\0'*(-len(r)%16))
def code(b):
    x=[y for y in secs(b) if y[1]==6]
    if not x:return []
    p,ty,o,c,q,s=x[0];W=struct.unpack_from(f'<{s//4}i',b,p+q);i=0;out=[]
    while i<len(W):
        n=(W[i]>>16)&0xffff;out.append((i,W[i]&0xffff,W[i+1],W[i+2:i+2+n]));i+=2+n
    return out
