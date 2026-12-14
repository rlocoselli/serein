"""Original, silent nature illustrations animated into seamless offline loops."""
import math, os, shutil, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'static/videos';OUT.mkdir(exist_ok=True)
W,H,FPS,SECONDS=960,540,20,12
runtime=Path('/home/locoselli/.local/share/flatpak/runtime/org.kde.Platform/x86_64/6.11/active/files')
ff=[shutil.which('ffmpeg')] if shutil.which('ffmpeg') else [str(runtime/'lib64/ld-linux-x86-64.so.2'),'--library-path',f'{runtime}/lib/x86_64-linux-gnu:{runtime}/lib/x86_64-linux-gnu/pulseaudio',str(runtime/'bin/ffmpeg')]

def gradient(top,bottom):
 c=np.linspace(top,bottom,H).astype('uint8')
 return Image.fromarray(np.repeat(c[:,None,:],W,axis=1),'RGB')

def frame(scene,n):
 a=2*math.pi*n/(FPS*SECONDS)
 if scene=='coast':
  im=gradient((213,229,224),(130,174,177));d=ImageDraw.Draw(im,'RGBA')
  for r in range(84,39,-4):d.ellipse((704-r,138-r,704+r,138+r),fill=(250,232,186,8))
  d.ellipse((661,95,747,181),fill=(249,229,185,235))
  d.polygon([(0,266),(160,244),(315,268),(490,237),(690,269),(960,254),(960,540),(0,540)],fill=(109,152,155,255))
  for k in range(7):
   y=295+k*34
   points=[(x,y+8*math.sin(x/170+a+k*.7)) for x in range(-10,W+20,10)]
   d.line(points,fill=(230,241,222,70+k*13),width=2+k//2)
  d.polygon([(0,468),(190,480),(390,510),(680,524),(960,515),(960,540),(0,540)],fill=(220,212,179,255))
 elif scene=='forest':
  im=gradient((207,224,198),(104,145,124));d=ImageDraw.Draw(im,'RGBA')
  d.ellipse((-100,334,1050,760),fill=(87,128,108,255))
  for layer,color in [(0,(127,164,139,220)),(1,(69,118,98,245)),(2,(43,87,74,255))]:
   for i in range(7):
    x=i*177-60+layer*31; y=220+layer*40; sway=4*math.sin(a+i*.6);height=150+layer*65+(i%3)*16
    d.line([(x,y+130),(x,y-height)],fill=color,width=7+layer*3)
    for k in range(3):
     yy=y-height+k*55
     d.polygon([(x+sway,yy-48),(x-63-layer*9,yy+81),(x+63+layer*9,yy+81)],fill=color)
  for k in range(3):
   y=380+k*42;shift=30*math.sin(a+k)
   d.ellipse((-170+shift,y,1150+shift,y+95),fill=(223,235,211,18))
 else:
  im=gradient((35,53,78),(105,133,145));d=ImageDraw.Draw(im,'RGBA')
  d.ellipse((688,70,782,164),fill=(236,232,203,255));d.ellipse((714,54,799,140),fill=(45,65,89,255))
  for i in range(32):
   x=(i*173+43)%W;y=(i*83+21)%280;r=1+i%2
   d.ellipse((x-r,y-r,x+r,y+r),fill=(234,235,215,160))
  d.polygon([(0,340),(155,245),(310,341),(500,274),(750,355),(960,280),(960,540),(0,540)],fill=(57,90,111,255))
  d.polygon([(0,388),(230,327),(443,382),(690,322),(960,390),(960,540),(0,540)],fill=(38,74,93,255))
  for k in range(5):
   y=435+k*22
   d.line([(x,y+3*math.sin(a+x/130+k)) for x in range(0,W+1,12)],fill=(146,177,179,70),width=2)
 return im

if __name__=='__main__':
 for scene in ['coast','forest','night']:
  frame(scene,0).save(OUT/f'{scene}-relax.jpg',quality=90)
  p=subprocess.Popen(ff+['-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-pix_fmt','yuv420p','-c:v','libvpx-vp9','-crf','34','-b:v','0','-deadline','realtime','-cpu-used','6',str(OUT/f'{scene}-relax.webm')],stdin=subprocess.PIPE,stderr=subprocess.PIPE)
  for n in range(FPS*SECONDS):p.stdin.write(frame(scene,n).tobytes())
  p.stdin.close();err=p.stderr.read();assert p.wait()==0,err.decode()
  print(scene,(OUT/f'{scene}-relax.webm').stat().st_size,flush=True)
