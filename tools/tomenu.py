# 출격 메뉴까지: python tomenu.py 롬 시작상태 끝상태
import sys
from emu import *
import numpy as np
M=np.asarray(Image.open('menu.png').convert('L')).astype(int);opn(sys.argv[1]);emu.savestate.load_file(f'st/{sys.argv[2]}.dst');run(3)
for i in range(1200):
    if i%14==13:
        press('B',4,45);L=np.asarray(grab().convert('L')).astype(int)
        if abs(L[226:239,66:190]-M).mean()<25:break
    press('A',3,4);run(11)
run(30);grab().save('shots/menu.png');emu.savestate.save_file(f'st/{sys.argv[3]}.dst');print('OK',i)
