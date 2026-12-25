# 사용: python chk.py P03   -> 빠진 줄, 폭 초과, 금지 문자 검사
import sys,re,glob
from wrap import *
sys.stdout.reconfigure(encoding='utf8')
for p in sys.argv[1:]:
    S={}
    for l in open(f'tr/src/{p}.txt',encoding='utf8'):
        if l[0]!='#' and l.strip():a=l.rstrip('\n').split('|',3);S[int(a[0])]=a
    T={};bad=0
    for f in sorted(glob.glob(f'tr/out/{p}*.txt')):
        for l in open(f,encoding='utf8'):
            l=l.rstrip('\n')
            if not l.strip() or l[0]=='#':continue
            i,_,t=l.partition('|')
            if not i.isdigit() or int(i) not in S:print('번호 오류',l[:60]);bad+=1;continue
            T[int(i)]=t.strip()
    miss=[i for i in S if i not in T];print(p,'전체',len(S),'완료',len(T),'누락',miss[:40]);n=0
    for i,t in T.items():
        a=S[i];ty=re.match('[a-z]+(201)?',a[1]).group();k=int(a[1][len(ty):]);e=[]
        if re.search('[぀-ヿ一-鿿ｦ-ﾟ、。]',t):e.append('일본어/한자 남음')
        if not re.fullmatch('[가-힣ㄱ-ㅎㅏ-ㅣ\\x20-\\x7e「」『』【】…·—~～ⅠⅡⅢⅣⅤαβγ×＋－％○●★☆♪→←↑↓“”‘’※]*',t):e.append('허용 안 되는 문자: '+''.join(sorted(set(re.sub('[가-힣ㄱ-ㅎㅏ-ㅣ\\x20-\\x7e「」『』【】…·—~～ⅠⅡⅢⅣⅤαβγ×＋－％○●★☆♪→←↑↓“”‘’※]','',t)))))
        if not wrap(t,ty,k):e.append(f'길이 초과({k}줄×{LIM[ty]}px, 현재 {w(t)}px)')
        if a[3][:1] in '「『' and t[:1]!=a[3][0]:e.append('여는 괄호 다름')
        if e:
            n+=1
            if n<=60:print(i,a[1],e,t)
    print(p,'오류',n)
