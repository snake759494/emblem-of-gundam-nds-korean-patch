# 그림 한글화 결과 모음(원본 도구가 바뀔 때만 다시 만듦)
import os,pickle,hashlib,glob
from concurrent.futures import ProcessPoolExecutor
def job(k):
    if k=='9':import img9 as m;return m.make()
    if k=='4':import imgbg as m;return m.four()
    if k=='6':import imgbg as m;return m.six()
    if k=='3':import imgobj as m;return m.make()
    if k=='s':import imgstaff as m;return m.make()
def make():
    h=hashlib.md5(b''.join(open(f,'rb').read() for f in ['kit.py','img9.py','imgbg.py','imgobj.py','obj.py','imgstaff.py'])).hexdigest()
    if os.path.exists('img.pkl'):
        o,N=pickle.load(open('img.pkl','rb'))
        if o==h:return N
    N={}
    with ProcessPoolExecutor(5) as e:
        for r in e.map(job,'94' '63s'):N.update(r)
    pickle.dump((h,N),open('img.pkl','wb'));return N
if __name__=='__main__':print(len(make()))
