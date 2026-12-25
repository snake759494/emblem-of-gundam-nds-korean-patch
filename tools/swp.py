# 시험용 롬: 파일 내용을 바꿔 끼워 아카이브 전체를 다시 묶음
import ndspy.rom,struct
def swap(src,out,mp):
    r=ndspy.rom.NintendoDSRom.fromFile(src);d,t=r.files[0],bytearray(r.files[1]);nb=struct.unpack_from('<I',d,12)[0]
    c=struct.unpack_from('<16I',t,12);go=struct.unpack_from('<16I',t,76);E={};L=[]
    for g in range(14):
        for i in range(c[g]):
            p=go[g]+12*i;s,z,n=struct.unpack_from('<3I',t,p);e=struct.unpack_from('<I',t,p+12)[0];nm=d[nb+n:d.index(b'\0',nb+n)].decode()
            E[g,nm]=(z,s,e);L.append((g,i,nm))
    o=bytearray(d[:16])
    for g,i,nm in L:
        v=mp.get(nm,nm)
        if isinstance(v,bytes):z,s,e,D=len(v),0,len(v),v
        else:z,s,e=E.get((g,v))or E[g,nm];D=d
        while len(o)%4:o+=b'\0'
        struct.pack_into('<2I',t,go[g]+12*i,len(o),z);o+=D[s:e]
        if i==c[g]-1:
            while len(o)%4:o+=b'\0'
            for j in(0,1):struct.pack_into('<I',t,go[g]+12*(c[g]+j),len(o))
    struct.pack_into('<I',o,12,len(o));p=go[13]+12*(c[13]+2)
    while p+12<=len(t):
        if struct.unpack_from('<I',t,p)[0]==nb:struct.pack_into('<I',t,p,len(o))
        p+=12
    o+=d[nb:];r.files[0]=bytes(o);r.files[1]=bytes(t);open(out,'wb').write(r.save(updateDeviceCapacity=True))
