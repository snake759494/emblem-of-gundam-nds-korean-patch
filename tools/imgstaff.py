from kit import *
R={0:{0:'- 엠블렘 오브 건담 -'},2:{0:'【각본】',6:'【게임 디자인】'},3:{0:'【개발 프로듀스】',1:'주식회사 마이크로비전',4:'【디렉터】'},4:{0:'【플래너】',3:'【스크립터】'},5:{0:'【메인 프로그래머】',2:'【프로그래머】',6:'【시스템 프로그래머】'},6:{0:'【메인 디자이너】',2:'【디자이너】',5:'【스페셜 땡스】'},7:{0:'【영상 제작 협력】',1:'그래픽 스튜디오 단부리'},8:{0:'【사운드 제작】',1:'주식회사 노이지크로크',3:'【사운드 프로듀서】',5:'【사운드 디렉터】'},9:{1:'【컴포저·사운드 이펙트】',3:'【캐릭터 그래픽】',5:'【아트 디렉터】'},10:{1:'【디자이너】',5:'【제작 프로듀스】',6:'주식회사 벡'},11:{4:'【디버그】',5:'주식회사 벡',6:'폴투윈 주식회사'},12:{0:'【프로모션】',4:'【세일즈】'},14:{2:'【협력】',3:'주식회사 소츠'},15:{0:'주식회사 선라이즈'},16:{0:'【스페셜 땡스】'},17:{0:'【프로듀서】',2:'【치프 프로듀서】'},18:{2:'【이그제큐티브 프로듀서】'}}
def make():
    N={}
    for n,L in R.items():
        t=Tex(13,f'STAFF_{n:02d}');v,p=t.get(0);r=np.nonzero(v.any(1))[0];o=[];s=q=r[0]
        for y in list(r[1:])+[999]:
            if y-q>1:x=np.nonzero(v[s:q+1].any(0))[0];o.append((s,q,x[0],x[-1]));s=y
            q=y
        for i,x in L.items():
            y0,y1,a0,a1=o[i];big=y1-y0>13;v[y0:y1+1]=0
            if '【' in x:
                b=ink(x[1:-1],'S',11);h,w=b.shape;f=ink('【','S',11);g=ink('】','S',11);W=w+f.shape[1]+g.shape[1]+4;H=max(h,f.shape[0]);a=np.zeros((H,W));a[(H-f.shape[0])//2:(H-f.shape[0])//2+f.shape[0],:f.shape[1]]=f;a[(H-g.shape[0])//2:(H-g.shape[0])//2+g.shape[0],W-g.shape[1]:]=g;a[(H-h)//2:(H-h)//2+h,f.shape[1]+2:f.shape[1]+2+w]=b
            else:a=ink(x,'S',14)
            A=place(v.shape,a,round((a0+a1+1-a.shape[1])/2),round((y0+y1+1-a.shape[0])/2));L_=np.array([lum(p[j:j+1])[0]/10. for j in range(len(p))]);
            m=A>.06;q_=np.abs(L_[None,None,2:]-(A*255)[...,None]).argmin(-1)+2;v[m]=q_[m]
        t.put(0,v);N.update(t.out())
    return N
if __name__=='__main__':
    F.update(make());I=[]
    for n in R:I.append((str(n),images(13,f'STAFF_{n:02d}')[0][1]))
    shelf(I,'st_',W=1560,H=1500)
