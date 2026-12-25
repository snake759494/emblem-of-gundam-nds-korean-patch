import sys
from emu import *
# python con.py 롬 세이브 끝상태 "명령"
opn(sys.argv[1]);emu.backup.import_file(sys.argv[2]);emu.reset();run(900)
press('START');run(60);I=[grab()]
for k in sys.argv[4].split():
    if k=='G':I.append(grab())
    elif k[0]=='W':run(int(k[1:]))
    else:press({'U':'UP','D':'DOWN','L':'LEFT','R':'RIGHT','S':'START'}.get(k,k),5,30)
I.append(grab());emu.savestate.save_file(f'st/{sys.argv[3]}.dst');sheet(I,'shots/p1.png',6)
