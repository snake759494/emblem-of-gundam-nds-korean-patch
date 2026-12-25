from kit import *
SZ={(0,0):(8,8),(0,1):(16,16),(0,2):(32,32),(0,3):(64,64),(1,0):(16,8),(1,1):(32,8),(1,2):(32,16),(1,3):(64,32),(2,0):(8,16),(2,1):(8,32),(2,2):(16,32),(2,3):(32,64)}
class OBJ:
    def __init__(s,n):
        s.n=n;s.b=bytearray(F[3,n+'.NCGR']);p=s.b.index(b'RAHC');s.bpp=struct.unpack_from('<I',s.b,p+12)[0];s.map=struct.unpack_from('<I',s.b,p+16)[0];s.sz=struct.unpack_from('<I',s.b,p+24)[0];s.co=p+8+struct.unpack_from('<I',s.b,p+28)[0]
        s.P=pal(F[3,n+'.NCLR']);c=F[3,n+'.NCER'];p=c.index(b'KBEC')+8;nc,at,off,mp=struct.unpack_from('<HHII',c,p);s.mp=mp;s.cells=[];base=p+off;w=16 if at&1 else 8
        for i in range(nc):
            k,_,o=struct.unpack_from('<HHI',c,base+w*i);L=[]
            for j in range(k):
                a0,a1,a2=struct.unpack_from('<3H',c,base+w*nc+o+6*j);W,H=SZ[a0>>14,a1>>14];y=a0&255;x=a1&511;y-=256*(y>127);x-=512*(x>255);L.append((x,y,W,H,(a2&1023),a2>>12,a1>>12&3 if not a0&256 else 0,a0>>13&1))
            s.cells.append(L)
    def off(s,t):return s.co+(t<<(5+(s.mp&7) if s.mp<8 else 5))
    def tile(s,o):
        x,y,W,H,t,pl,fl,c8=o;v=np.zeros((H,W),int);q=s.off(t)
        for r in range(H//8):
            for c in range(W//8):
                z=np.frombuffer(s.b[q:q+32],np.uint8);v[r*8:r*8+8,c*8:c*8+8]=np.stack([z&15,z>>4],1).reshape(8,8);q+=32
        return v,s.P[pl*16:pl*16+16]
    def put(s,o,v):
        x,y,W,H,t,pl,fl,c8=o;q=s.off(t)
        for r in range(H//8):
            for c in range(W//8):
                z=v[r*8:r*8+8,c*8:c*8+8].reshape(-1);s.b[q:q+32]=(z[::2]|z[1::2]<<4).astype(np.uint8).tobytes();q+=32
if __name__=='__main__':
    I=[]
    for n,ks in(('INFOOBJ',list(range(12,19))+list(range(110,115))),('BATTLE_OBJ_01',[10,11,12,25,26])):
        s=OBJ(n);print(n,s.bpp,hex(s.map),s.mp,s.sz)
        for k in ks:
            print(k,s.cells[k])
            for j,o in enumerate(s.cells[k]):
                v,p=s.tile(o);I.append((f'{n[:4]}{k}.{j}',Image.fromarray(p[v]).resize((o[2]*6,o[3]*6),0)))
        if n!='INFOOBJ':
            for k in(10,25):
                for r in s.tile(s.cells[k][0])[0]:print(''.join('%x'%c for c in r))
                print(s.tile(s.cells[k][0])[1].tolist())
    shelf(I,'ob_',W=1500,H=1500)
