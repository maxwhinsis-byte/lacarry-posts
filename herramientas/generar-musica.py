#!/usr/bin/env python3
"""Genera assets/musica-fiestas.m4a: pista original (sintetizada, sin derechos) de 30 s, estilo cajita de música navideña.
Melodía tradicional de dominio público (Jingle Bells, estribillo) + base suave. Uso: python3 herramientas/generar-musica.py"""
import numpy as np, subprocess, os
SR=44100; BPM=132; B=60/BPM
def hz(n): return 440*2**((n-69)/12)
def bell(f,dur,vel=.5):
    t=np.arange(int(SR*dur))/SR
    s=np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-6*t)+.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-10*t)
    return vel*s*np.exp(-3.2*t)*np.minimum(1,t*400)
def pad(f,dur,vel=.12):
    t=np.arange(int(SR*dur))/SR
    s=sum(np.sin(2*np.pi*f*k*t+k) /k for k in (1,2,3))
    env=np.minimum(1,t*6)*np.minimum(1,(dur-t)*6)
    return vel*s*env
# notas MIDI en Do mayor; (nota, pulsos)
E,G,C,D,F,A=76,79,72,74,77,69
mel=[(E,1),(E,1),(E,2),(E,1),(E,1),(E,2),(E,1),(G,1),(C,1.5),(D,.5),(E,4),
     (F,1),(F,1),(F,1.5),(F,.5),(F,1),(E,1),(E,1),(E,.5),(E,.5),(E,1),(D,1),(D,1),(E,1),(D,2),(G,2)]
bars=[(48,[0,4,7]),(48,[0,4,7]),(53,[0,4,7]),(43,[0,4,7])]
total=30; buf=np.zeros(int(SR*(total+3)),dtype=np.float32)
def put(x,at):
    i=int(at*SR); buf[i:i+len(x)]+=x[:len(buf)-i]
t0=0.0
while t0<total-1:
    t=t0
    for n,d in mel:
        put(bell(hz(n),1.6),t); put(bell(hz(n+12),1.0,.12),t); t+=d*B
    t0=t+B
# acordes de fondo, un compás (4 pulsos) cada uno, y campanitas de trineo en corcheas
k=0.0;i=0
while k<total:
    r,iv=bars[i%4]
    for o in iv: put(pad(hz(r+12+o),4*B),k)
    k+=4*B;i+=1
rng=np.random.default_rng(7)
x=0.0
while x<total:
    n=rng.standard_normal(int(SR*.05))*np.exp(-np.arange(int(SR*.05))/(SR*.012))*.05
    put(np.convolve(n,[1,-.95],'same'),x); x+=B/2
out=buf[:int(SR*total)]
fade=int(SR*1.5); out[:int(SR*.3)]*=np.linspace(0,1,int(SR*.3)); out[-fade:]*=np.linspace(1,0,fade)
out=out/np.max(np.abs(out))*.8
st=np.stack([out,np.roll(out,int(SR*.012))],1)
raw=(st*32767).astype('<i2').tobytes()
dst=os.path.join(os.path.dirname(__file__),'..','assets','musica-fiestas.m4a')
subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','2','-i','-','-c:a','aac','-b:a','160k',dst],input=raw,check=True)
print('ok',dst)
