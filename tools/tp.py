# 순회 진행: python tp.py 롬 시작상태|- 이름 초 씨앗
import sys,time,random
T0=time.time()
from emu import *
import numpy as np
rom,st,out,lim,seed=sys.argv[1:6];lim=float(lim);random.seed(int(seed));M=np.asarray(Image.open('menu.png').convert('L')).astype(int)
opn(rom)
if st=='-':run(900);press('START');run(60);press('A');run(200)
else:emu.savestate.load_file(f'st/{st}.dst');run(3)
I=[];S=[];i=men=0;last=None;same=0;sv=0;pt0=None;L0=None;V=np.asarray(Image.open('save.png').convert('L')).astype(int)
while time.time()-T0<lim:
    i+=1
    if i%23==22:
        press('B',4,40);g=grab();L=np.asarray(g.convert('L')).astype(int);D=abs(L[226:239,66:190]-M).mean()
        if D<25:men+=1;print('전투메뉴',men,i,flush=True);I.append(g);S.append(L[::6,::6]);press('UP',4,20);press('A',4,100);same=0
    if L0 is not None and abs(L0[193:206,114:142]-V).mean()<12:
        if random.random()<.5:press('A',3,40)
        press('B',5,60);press('LEFT',5,10);press('A',5,60);g=grab();L=np.asarray(g.convert('L')).astype(int);L0=L;s=L[::6,::6];last=s
        if all(abs(s-q).mean()>1.6 for q in S[-40:]):I.append(g);S.append(s)
        continue
    if same>6 and i%4==0:
        k=random.choice(['LEFT','LEFT','RIGHT','DOWN','UP','UP']);press(k,4,16)
    if same and same%30==0:press('START',4,30)
    press('A',3,4);run(11);g=grab();L=np.asarray(g.convert('L')).astype(int);s=L[::6,::6];L0=L
    same=same+1 if last is not None and abs(s-last).mean()<.4 else 0
    last=s
    if L.mean()>4 and (same or i%8==0) and all(abs(s-q)[:].mean()>1.6 for q in S[-40:]) and all(abs(s-q)[32:].mean()>1.2 for q in S[-3:]):I.append(g);S.append(s)
    if i%10==0 and L[0:192].mean()>3:
        t=L[60:135:2,20:236:2]
        if pt0 is None or (abs(t-pt0).mean()>6 and L[137:180,190:250].mean()>30):print('제목',i,flush=True)
        pt0=t
    if same>200:print('멈춤');break
emu.savestate.save_file(f'st/{out}.dst')
print(out,i,len(I),'메뉴',men)
J=[];pt=None
for g in I:
    t=np.asarray(g.crop((0,0,256,130)).convert('L').resize((32,16))).astype(int)
    if pt is None or abs(t-pt).mean()>4:J.append(g.crop((0,0,256,192)))
    pt=t;J.append(g.crop((0,192,256,384)))
J=[x.resize((200,150)) for x in J]
for k in range(0,len(J),130):sheet(J[k:k+130],f'shots/{out}_{k//130}.png',13)
