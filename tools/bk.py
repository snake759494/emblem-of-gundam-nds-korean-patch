import sys
from emu import *
# python bk.py 롬 상태 저장파일
opn(sys.argv[1]);emu.savestate.load_file(f'st/{sys.argv[2]}.dst');run(3);print(emu.backup.export_file(sys.argv[3]) if hasattr(emu.backup,'export_file') else [x for x in dir(emu.backup)])
