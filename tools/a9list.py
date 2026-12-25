import re,sys
sys.stdout.reconfigure(encoding='utf8')
a=open('arm9.bin','rb').read()
def L():
    o=[]
    for m in re.finditer(rb'(?:[\x81-\x9f\xe0-\xea][\x40-\x7e\x80-\xfc]|[\xa1-\xdf\x20-\x7e\n\r]){2,}\0',a[0x71fe0:0x77200]):
        s=m.group()[:-1];p=0x71fe0+m.start();t=s.decode('cp932','replace')
        if re.search('[ぁ-んァ-ヶ一-龥Ａ-Ｚｦ-ﾟ０-９]',t):
            e=p+len(s)
            while a[e]==0 and e%4 or (a[e]==0 and e==p+len(s)):e+=1
            o.append((p,t,e-p-1))
    return o
if __name__=='__main__':
    for i,(p,t,n) in enumerate(L()):print(f'{p:x}|{n}|{t!r}')
