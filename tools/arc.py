import struct,ndspy.lz10 as lz
def load(dat='dat.bin',tbl='tbl.bin'):
    d=open(dat,'rb').read();t=open(tbl,'rb').read()
    c=struct.unpack_from('<16I',t,12);o=struct.unpack_from('<16I',t,76)
    nb=struct.unpack_from('<I',d,12)[0]
    R=[]
    for g in range(14):
        e=[struct.unpack_from('<3I',t,o[g]+12*i) for i in range(c[g]+1)]
        for i in range(c[g]):
            s,z,n=e[i];nm=d[nb+n:d.index(b'\0',nb+n)].decode('cp932')
            R.append([g,i,nm,z>>28,z&0xfffffff,d[s:e[i+1][0]]])
    return R
def raw():
    d=open('dat.bin','rb').read();t=open('tbl.bin','rb').read()
    return d,t,struct.unpack_from('<16I',t,12),struct.unpack_from('<16I',t,76)
def dec(r):
    return bytes(lz.decompress(r[5])) if r[3] else r[5][:r[4]]
if __name__=='__main__':
    import pickle,collections
    R=load();L=[];S=set()
    for r in R:
        try:b=dec(r)
        except Exception as x:print('ERR',r[:5],x);b=b''
        if len(b)!=r[4]:S.add((r[0],len(b)-r[4]))
        r[5]=b;L.append(f'{r[0]}\t{r[1]}\t{r[2]}\t{r[4]}\t{r[3]}\t{b[:16]!r}')
    pickle.dump(R,open('res.pkl','wb'));open('res.txt','w',encoding='utf8').write('\n'.join(L));print(S)
    for g in range(14):
        q=[r for r in R if r[0]==g];print('##',g,len(q),collections.Counter(r[2].rsplit('.',1)[-1] for r in q).most_common(12))
        for r in q[:: max(1,len(q)//14)]:print('  ',r[1],r[2],r[4],r[5][:20])
