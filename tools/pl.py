# 대화식 조작: python pl.py 시작상태 끝상태 시트이름 "명령들"  (A B X Y U D L R S W숫자 T x,y G=화면담기)
import sys
from emu import *
rom=sys.argv[5] if len(sys.argv)>5 else 'kr.nds'
opn(rom);emu.savestate.load_file(f'st/{sys.argv[1]}.dst');run(3);I=[]
N={'U':'UP','D':'DOWN','L':'LEFT','R':'RIGHT','S':'START','A':'A','B':'B','X':'X','Y':'Y','E':'SELECT','l':'L','r':'R'}
for c in sys.argv[4].split():
    k=1
    if '*' in c:c,k=c.split('*');k=int(k)
    for _ in range(k):
        if c=='G':I.append(grab())
        elif c[0]=='W':run(int(c[1:]))
        elif c[0]=='T':touch(*map(int,c[1:].split(',')))
        else:press(N[c],5,18)
emu.savestate.save_file(f'st/{sys.argv[2]}.dst')
if not I:I=[grab()]
sheet(I,f'shots/{sys.argv[3]}.png',6)
