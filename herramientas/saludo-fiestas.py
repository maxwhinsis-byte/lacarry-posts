#!/usr/bin/env python3
"""Historia extra diaria 'Les deseamos muy felices fiestas' (1080x1920). Uso: saludo-fiestas.py <salida.jpg> [indice_paleta 0-3]"""
import sys, math, random
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]; k=int(sys.argv[2]) if len(sys.argv)>2 else 0
PAL=[((8,21,56),(29,63,143)),((14,60,48),(30,110,84)),((120,16,28),(190,40,48)),((40,20,70),(90,45,130))]
c1,c2=PAL[k%4]
W,H=1080,1920
im=Image.new("RGB",(W,H),c1); d=ImageDraw.Draw(im)
for y in range(H):
    t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(c1[i]*(1-t)+c2[i]*t*0.6+c1[i]*0*t) for i in range(3)))
rnd=random.Random(k+7)
gold=(245,197,66)
def ok(x,y): return not(100<x<980 and 730<y<1760) and not(280<x<800 and 150<y<650)
for _ in range(120):
    x,y,r=rnd.randint(30,W-30),rnd.randint(30,H-30),rnd.randint(3,9)
    if not ok(x,y): continue
    d.ellipse([x-r,y-r,x+r,y+r],fill=gold)
for _ in range(40):
    x,y,s=rnd.randint(80,W-80),rnd.randint(80,H-80),rnd.randint(18,34)
    if not ok(x,y): continue
    d.polygon([(x,y-s),(x+s*.25,y-s*.25),(x+s,y),(x+s*.25,y+s*.25),(x,y+s),(x-s*.25,y+s*.25),(x-s,y),(x-s*.25,y-s*.25)],fill=gold)
d.rectangle([30,30,W-31,H-31],outline=gold,width=8)
logo=Image.open("assets/logo.png").convert("RGBA").resize((460,460),Image.LANCZOS)
im.paste(logo,((W-460)//2,170),logo)
F=lambda n,s:ImageFont.truetype(f"/usr/share/fonts/truetype/google-fonts/Poppins-{n}.ttf",s)
def ctr(t,y,f,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
ctr("Les deseamos",760,F("Bold",100),(255,243,214))
ctr("muy felices",900,F("Bold",120),gold)
ctr("fiestas",1040,F("Bold",150),gold)
d.line([(240,1250),(840,1250)],fill=gold,width=6)
ctr("Gracias por elegirnos",1300,F("Medium",58),(255,243,214))
ctr("todo el año",1380,F("Medium",58),(255,243,214))
ctr("Lacarry Market",1560,F("Bold",64),(255,243,214))
ctr("Parque de Solymar",1650,F("Medium",44),gold)
av=Image.open("assets/logo-avance.png").convert("RGBA"); av=av.resize((300,int(300*av.height/av.width)),Image.LANCZOS)
im.paste(av,((W-300)//2,1715),av)
im.save(out,quality=92)
