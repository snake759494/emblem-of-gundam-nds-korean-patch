import numpy as np
from PIL import Image,ImageFont,ImageDraw
_c={}
def gl(ch,font='Galmuri11.ttf',size=12,cv=(24,24)):
    f=_c.setdefault((font,size),ImageFont.truetype(font,size));i=Image.new('1',cv);ImageDraw.Draw(i).text((2,2),ch,font=f,fill=1)
    return np.array(i).astype(np.uint8)
def box(a):
    y,x=np.nonzero(a);return x.min(),y.min(),x.max()+1,y.max()+1
