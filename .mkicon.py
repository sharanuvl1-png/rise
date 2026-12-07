from PIL import Image, ImageDraw
import sys
def icon(size, pad_frac, path):
    S=size*4
    im=Image.new("RGB",(S,S),"#171513"); d=ImageDraw.Draw(im)
    p=int(S*pad_frac); w=S-2*p
    y=p+int(w*0.58); x0=p+int(w*0.12); x1=p+int(w*0.88)
    lw=int(w*0.09)
    d.line([(x0,y),(x1,y)],fill="#4a443e",width=lw)
    xm=x0+int((x1-x0)*0.55)
    d.line([(x0,y),(xm,y)],fill="#c8371e",width=lw)
    for i,x in enumerate([x0,x0+(x1-x0)//3,x0+2*(x1-x0)//3,x1]):
        r=int(w*0.085)
        fill="#c8371e" if x<=xm else "#171513"
        out="#c8371e" if x<=xm else "#e7e4df"
        d.ellipse([x-r,y-r,x+r,y+r],fill=fill,outline=out,width=int(w*0.03))
    # flag above last station
    fx=x1; ft=p+int(w*0.18)
    d.line([(fx,ft),(fx,y-int(w*0.09))],fill="#e7e4df",width=int(w*0.025))
    d.polygon([(fx,ft),(fx-int(w*0.2),ft+int(w*0.07)),(fx,ft+int(w*0.14))],fill="#e7e4df")
    im=im.resize((size,size),Image.LANCZOS); im.save(path)
out=sys.argv[1]
icon(192,0.06,out+"/icon-192.png"); icon(512,0.06,out+"/icon-512.png")
icon(512,0.18,out+"/icon-maskable-512.png"); icon(180,0.08,out+"/apple-touch-icon.png")
