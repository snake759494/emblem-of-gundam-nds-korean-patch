import pickle,sys
sys.stdout.reconfigure(encoding='utf8')
R=pickle.load(open('res.pkl','rb'));F={(r[0],r[2]):r[5] for r in R}
def hd(b,s=0,n=256):
    for i in range(s,min(len(b),s+n),16):
        x=b[i:i+16];print(f'{i:05x}',x.hex(' ',4),x.decode('cp932','replace').translate({k:46 for k in range(32)}))
