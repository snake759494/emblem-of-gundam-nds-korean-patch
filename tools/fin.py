# 전투 자동 진행: A 연타, 멈추면 턴 종료. python fin.py 롬 시작 결과 단계 끝
import sys
from emu import *
import numpy as np
rom,st,out,n,en=sys.argv[1:6];opn(rom);emu.savestate.load_file(f'st/{st}.dst');run(3);I=[];S=[]
def sig(g):return np.asarray(g.convert('L').resize((32,48))).astype(int)
same=0;last=None
for i in range(int(n)):
    press('A',5,45);g=grab();s=sig(g)
    if s.mean()>12 and all(abs(s-q).mean()>8 for q in S[-200:]):I.append(g);S.append(s);same=0
    else:same+=1
    if same>=8:
        for k in('B','B','B','UP','UP','UP','A','A','LEFT','A'):press(k,5,30)
        same=0
emu.savestate.save_file(f'st/{en}.dst');I=I[-60:];sheet(I,f'shots/{out}.png',10)
