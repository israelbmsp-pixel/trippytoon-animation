import sys; sys.path[:0]=["../../scripts","."]
import toon; from toon import *; from timing import *
from cast import *
# ---------------- sets
def surf(w,h,ox,oy,f):
    s=cairo.ImageSurface(0,w,h); c=cairo.Context(s); c.translate(ox,oy); f(c); s.flush(); return s
def plant(c,x,y,s=1,tag=True,droop=0):
    c.save(); c.translate(x,y); c.scale(s,s); el(c,0,4,80,14); fl(c,'#000000',.15)
    for a,l in((-.95,190),(-.55,250),(-.18,290),(.2,280),(.6,245),(1.0,185)):
        c.save(); c.translate(0,-120); c.rotate(a*(1+droop)); path(c,f'M0 0Q-46 {-l*.5} 0 {-l}Q46 {-l*.5} 0 0Z'); fl(c,'#3E9A5B' if droop<.4 else '#A08A45',1,'#246B3B' if droop<.4 else '#6E5C28',4); c.move_to(0,-10); c.line_to(0,-l*.85); st(c,'#246B3B' if droop<.4 else '#6E5C28',3); c.restore()
    path(c,'M-66 -140H66L48 0H-48Z'); fl(c,'#E9694E',1,'#A83E29',5); rr(c,-74,-152,148,28,8); fl(c,'#EF7F63',1,'#A83E29',5)
    if tag: c.save(); c.translate(96,-250); c.rotate(.18); rr(c,-50,-30,120,62,8); fl(c,'#FFFFFF',1,'#14141A',4); txt(c,'$9.99',10,13,34,'#D8402F'); c.restore()
    c.restore()
def pchair(c,x,y,s=1,col='#F2A93B',dk='#B87413'):
    c.save(); c.translate(x,y); c.scale(s,s)
    for g in(-1,1): c.move_to(g*92,0); c.line_to(g*104,232); st(c,'#7B8292',13)
    rr(c,-118,-330,236,290,46); fl(c,col,1,dk,7); rr(c,-84,-298,168,150,30); fl(c,'#FFFFFF',.2); rr(c,-128,-40,256,56,24); fl(c,col,1,dk,7); c.restore()
def waitbg(c):
    g=cairo.LinearGradient(0,-300,0,1250); g.add_color_stop_rgb(0,*hx('#B9A7E8')); g.add_color_stop_rgb(1,*hx('#DDD2F7')); c.set_source(g); c.paint()
    for x in range(-900,2900,120): c.rectangle(x,-400,60,1700); fl(c,'#FFFFFF',.09)
    c.rectangle(-900,1230,3900,1400); fl(c,'#E7CFAE'); c.rectangle(-900,1218,3900,26); fl(c,'#8D78C4')
    for i in range(-8,30):
        for j in range(6):
            if (i+j)%2: el(c,i*110,1310+j*120,16,9); fl(c,'#D4B68E')
    for x,y,w,h,k in((420,190,240,300,0),(760,230,220,220,1),(120,230,220,220,2)):
        rr(c,x+8,y+10,w,h,8); fl(c,'#6B57A3',.3); rr(c,x,y,w,h,8); fl(c,'#4A3B78'); rr(c,x+14,y+14,w-28,h-28,4); fl(c,'#FFF4DC'); X,Y=x+w/2,y+h/2
        if k==0: path(c,f'M{X-80} {Y+90}L{X-10} {Y-40}L{X+24} {Y+14}L{X+48} {Y-20}L{X+84} {Y+90}Z'); fl(c,'#7FA6D8'); path(c,f'M{X-34} {Y+4}L{X-10} {Y-40}L{X+12} {Y-6}L{X-8} {Y+8}Z'); fl(c,'#FFFFFF'); el(c,X+48,Y-76,24,24); fl(c,'#F9C93A')
        if k==1:
            for q in range(3): c.move_to(X-60,Y-34+q*34); c.line_to(X+(60 if q<2 else 14),Y-34+q*34); st(c,'#B9A7E8',10)
        if k==2: el(c,X,Y,54,54); fl(c,'#EF7F63'); path(c,f'M{X-22} {Y+2}L{X-4} {Y+20}L{X+26} {Y-18}'); st(c,'#FFFFFF',12)
    # reception
    rr(c,1380,120,820,700,20); fl(c,'#8D78C4'); rr(c,1404,144,772,652,12); fl(c,'#A892DE'); txt(c,'RECEPTION',1840,250,70,'#FFF4DC')
def counter(c):
    rr(c,1330,1090,920,620,16); fl(c,'#C98553',1,'#74421F',7); rr(c,1290,1050,1000,66,16); fl(c,'#E3A46C',1,'#74421F',7)
    for x in range(1390,2200,150): rr(c,x,1160,110,480,10); st(c,'#A9683C',6)
    rr(c,1960,900,210,150,12); fl(c,'#3B3F4C'); rr(c,1974,914,182,122,6); fl(c,'#8FD0E8'); rr(c,2040,1040,50,20,4); fl(c,'#3B3F4C'); el(c,1450,1042,46,14); fl(c,'#B5831B'); path(c,'M1410 1040Q1412 996 1450 994Q1488 996 1490 1040Z'); fl(c,'#F0C04A',1,'#B5831B',4); el(c,1450,990,9,9); fl(c,'#B5831B')
def clock(c,x,y,r,h):
    el(c,x,y,r,r); fl(c,'#FFFFFF',1,'#3B2E66',12)
    for k in range(12): a=k*math.pi/6; c.move_to(x+math.cos(a)*r*.78,y+math.sin(a)*r*.78); c.line_to(x+math.cos(a)*r*.88,y+math.sin(a)*r*.88); st(c,'#3B2E66',6)
    for a,l,w in((h*math.pi/6-math.pi/2,.45,12),(h*2*math.pi-math.pi/2,.72,8)): c.move_to(x,y); c.line_to(x+math.cos(a)*r*l,y+math.sin(a)*r*l); st(c,'#D8402F' if w==8 else '#3B2E66',w)
def door(c,op,x=-330):
    rr(c,x-26,300,392,944,10); fl(c,'#5D4A94'); c.rectangle(x,326,340,904); fl(c,'#FFE9B8'); glow(c,x+170,700,420,'#FFFFFF',.6)
def doorleaf(c,op,x=-330):
    w=340*(1-.82*op); c.save(); c.translate(x,0); path(c,f'M0 326L{w} {326-26*op}L{w} {1230+40*op}L0 1230Z'); fl(c,'#E3A46C',1,'#74421F',7); el(c,w-26*(1-op*.7),800,13*(1-.6*op),13); fl(c,'#F0C04A',1,'#B5831B',3); c.restore()
def offbg(c):
    g=cairo.LinearGradient(0,-300,0,1300); g.add_color_stop_rgb(0,*hx('#F4B58E')); g.add_color_stop_rgb(1,*hx('#FBD9B8')); c.set_source(g); c.paint()
    for x in range(-900,2900,110): c.rectangle(x,-400,4,1700); fl(c,'#FFFFFF',.35)
    c.rectangle(-900,1130,3900,1200); fl(c,'#C98A66'); c.rectangle(-900,1110,3900,28); fl(c,'#A9653F')
    for x,y in((790,250),(935,250),(790,440),(935,440)):
        rr(c,x,y,124,160,6); fl(c,'#8A4A2C'); rr(c,x+10,y+10,104,140,3); fl(c,'#FFF9EC')
        for q in range(4): c.move_to(x+26,y+44+q*22); c.line_to(x+(98 if q<3 else 64),y+44+q*22); st(c,'#D9B79A',6)
        el(c,x+88,y+128,11,11); fl(c,'#F0C04A')
def sky(c,k,t):  # office window, k 0 day 1 night
    x,y,w,h=110,170,560,430; rr(c,x-24,y-24,w+48,h+48,18); fl(c,'#8A4A2C'); c.save(); c.rectangle(x,y,w,h); c.clip()
    a,b=hx('#A9E0F2'),hx('#1C2350'); c.set_source_rgb(*[lp(a[i],b[i],k) for i in range(3)]); c.paint()
    el(c,x+120,y+110+420*k,52,52); fl(c,'#FFE27A'); el(c,x+420,y+110+420*(1-k),44,44); fl(c,'#F5F0DA')
    if k>.5:
        for q in range(16): el(c,x+(q*97)%w,y+(q*61)%240,3,3); fl(c,'#FFFFFF',.9*(k-.5)*2)
    for q,hh in enumerate((180,250,150,220,280,170)):
        c.rectangle(x+q*98-10,y+h-hh,90,hh); a,b=hx('#7FB7A6'),hx('#2B3868'); c.set_source_rgb(*[lp(a[i],b[i],k) for i in range(3)]); c.fill()
        for r in range(2):
            for s in range(int(hh/46)-1): c.rectangle(x+q*98+6+r*34,y+h-hh+22+s*46,16,22); fl(c,'#FFE9A0',.35+.6*k)
    c.restore(); c.rectangle(x+w/2-8,y,16,h); fl(c,'#8A4A2C'); c.rectangle(x,y+h*.55,w,14); fl(c,'#8A4A2C')
WB=surf(4000,2900,900,500,waitbg); OB=surf(4000,2900,900,500,offbg)
TY=1270
def desk(c):
    c.rectangle(-900,TY+20,3900,1300); fl(c,'#8A5534')
    for x in range(-880,2900,250): rr(c,x,TY+110,220,900,14); fl(c,'#9C6440',1,'#6E4126',6)
    rr(c,-900,TY-26,3900,96,20); fl(c,'#B9774A',1,'#6E4126',6); c.rectangle(-900,TY-18,3900,16); fl(c,'#D69A6A')
    rr(c,470,TY-54,150,40,6); fl(c,'#FFFFFF',1,'#C9CEDA',4); rr(c,462,TY-44,150,40,6); fl(c,'#FFF9EC',1,'#C9CEDA',4)
def legs(c,x,y,s,k=0):
    for g in(-1,1):
        kx,ky=x+g*27*s,y+14*s; c.move_to(x+g*15*s,y-6*s); c.line_to(kx,ky); st(c,'#1A1A22',28*s); c.move_to(x+g*15*s,y-6*s); c.line_to(kx,ky); st(c,'#2E2E3B',25*s)
        c.move_to(kx,ky); c.line_to(kx,y+58*s); st(c,'#1A1A22',23*s); c.move_to(kx,ky); c.line_to(kx,y+58*s); st(c,'#2E2E3B',20*s); el(c,kx+g*4*s,y+66*s,17*s,9*s); fl(c,'#FFFFFF',1,'#C9CEDA',1.4*s)
def meerkat(c,x,y,s,t,ph):
    c.save(); c.translate(x,y); c.scale(s,s); turn=math.sin(t*2.2+ph); turn=max(-1,min(1,turn*3))
    path(c,'M-34 0Q-42 -120 -26 -190Q0 -214 26 -190Q42 -120 34 0Z'); fl(c,'#C99A62',1,'#8A6233',4); path(c,'M-17 -6Q-24 -110 -12 -168Q0 -178 12 -168Q24 -110 17 -6Z'); fl(c,'#F0D5AA')
    for g in(-1,1): c.move_to(g*24,-150); c.curve_to(g*34,-118,g*18,-108,g*8,-112); st(c,'#8A6233',13); c.move_to(g*24,-150); c.curve_to(g*34,-118,g*18,-108,g*8,-112); st(c,'#B9864E',9)
    c.translate(0,-214); 
    for g in(-1,1): el(c,g*27,-8,9,11); fl(c,'#6E4A24')
    el(c,0,0,31,33); fl(c,'#C99A62',1,'#8A6233',4); 
    for g in(-1,1): el(c,g*12+turn*6,-4,10,11); fl(c,'#5A3C1E'); el(c,g*12+turn*8,-4,5,6); fl(c,'#0F0A08'); el(c,g*12+turn*8+2,-7,2,2); fl(c,'#FFFFFF')
    el(c,turn*11,13,12,9); fl(c,'#F0D5AA'); el(c,turn*15,9,5,4); fl(c,'#2A1A10'); c.restore()
def brain(c,x,y,s,t,walk=1):
    c.save(); c.translate(x,y+abs(math.sin(t*9))*-10*walk); c.scale(s,s)
    for g in(-1,1): q=math.sin(t*9+(g>0)*math.pi)*16*walk; c.move_to(g*16,20); c.line_to(g*16+q,58); st(c,'#A8486A',8); el(c,g*16+q+6,60,12,6); fl(c,'#3B3F4C')
    for bx,by,r in((-36,-6,28),(-14,-24,30),(16,-24,30),(38,-4,27),(0,8,34)): el(c,bx,by,r+3,r*.9+3); fl(c,'#A8486A')
    for bx,by,r in((-36,-6,28),(-14,-24,30),(16,-24,30),(38,-4,27),(0,8,34)): el(c,bx,by,r,r*.9); fl(c,'#F59AB5')
    path(c,'M-50 -14Q-34 -30 -26 -10M-20 -44Q-4 -34 -14 -18M12 -46Q26 -34 12 -22M30 -18Q50 -20 50 0'); st(c,'#D0668A',5)
    for g in(-1,1): el(c,g*13+4,-2,8,9); fl(c,'#FFFFFF',1,'#5A2338',2); el(c,g*13+7,0,4,4); fl(c,'#14141A')
    c.move_to(-6,18); c.curve_to(0,24,10,24,16,18); st(c,'#5A2338',4)
    path(c,'M-26 -54H26V-60H16V-86H-16V-60H-26Z'); fl(c,'#3B3F4C',1,'#14141A',3); c.move_to(52,6); c.curve_to(66,14,66,24,66,30); st(c,'#A8486A',7); rr(c,44,30,46,34,6); fl(c,'#8A5534',1,'#4E2E19',3); c.move_to(58,30); c.line_to(58,24); c.line_to(76,24); c.line_to(76,30); st(c,'#4E2E19',4)
    a=-1.1+.5*math.sin(t*14); c.move_to(-54,0); c.line_to(-54-34*math.cos(a),34*math.sin(a)); st(c,'#A8486A',7); c.restore()
def hat_hard(c): path(c,'M22 118Q22 66 72 62Q122 66 122 118Z'); fl(c,'#F6C12F',1,'#B5831B',2.5); rr(c,14,112,116,11,5); fl(c,'#FFD54F',1,'#B5831B',2.5); rr(c,66,58,12,56,5); fl(c,'#FFD54F',1,'#B5831B',2)
def hat_cafe(c): rr(c,24,84,96,40,12); fl(c,'#3E7A4E',1,'#234A2E',2.5); path(c,'M20 122Q72 108 124 122Q126 134 116 132Q72 120 28 132Q18 134 20 122Z'); fl(c,'#2E5E3B',1,'#234A2E',2); el(c,72,102,12,12); fl(c,'#FFF4DC'); rr(c,66,97,10,9,2); fl(c,'#8A5534')
def hat_dent(c): path(c,'M28 124Q72 108 116 124'); st(c,'#7B8292',8); el(c,72,112,17,17); fl(c,'#DDE6F0',1,'#7B8292',3); el(c,72,112,9,9); fl(c,'#FFFBD0'); path(c,'M44 172Q72 162 100 172L98 194Q72 206 46 194Z'); fl(c,'#BFE6F2',1,'#6FAFC4',2.2); path(c,'M52 180H92M54 188H90'); st(c,'#8CCBE0',2)
def hat_det(c): path(c,'M24 120Q26 70 72 66Q118 70 120 120Q72 104 24 120Z'); fl(c,'#A8764A',1,'#6B4426',2.5); path(c,'M10 126Q30 104 72 106Q114 104 134 126Q104 118 72 119Q40 118 10 126Z'); fl(c,'#8F6038',1,'#6B4426',2.5); path(c,'M44 74L52 108M72 66V104M100 74L92 108M30 94Q72 80 114 94'); st(c,'#6B4426',2)
def standing(c,it,t):
    for g in(-1,1): c.move_to(-150+g*48,1040); c.line_to(-150+g*50,1215); st(c,'#1B1830',78); c.move_to(-150+g*48,1040); c.line_to(-150+g*50,1215); st(c,'#2E2A4A',68); el(c,-150+g*56,1232,50,22); fl(c,'#14141A')
    c.save(); c.rectangle(-900,-600,2000,1690); c.clip(); char(c,'int',-150,1185,4.0,it,t); c.restore(); rr(c,-264,1060,228,44,18); fl(c,'#7A2F68',1,'#4E1B42',5)
    for sd,g in((0,-1),(1,1)): arm(c,'int',-150,1185,4.0,it,sd,(-150+g*112,1090))
def tk(t,a,b): return abs(math.sin(t*19)*math.sin(t*7.3+1))*.8+.2 if a<=t<b else 0
def bl(t,s): return 1 if (t+s)%2.9<.11 else 0
def hold_(c,x,y,s,t):
    c.save(); c.translate(x,y); c.rotate(.25); c.scale(s,s); rr(c,-9,40,18,80,8); fl(c,'#6B3A20',1,'#3E1F0F',3); el(c,0,0,50,50); fl(c,'#F6C7A0'); el(c,0,0,43,45); fl(c,'#FFDCD6'); [(c.move_to(q*42,j*16),c.curve_to(q*34,j*16+4,q*32,j*14-4,q*24,j*10),st(c,'#E4574A',2.6)) for q in(-1,1) for j in(-1,0,1)]; el(c,11*math.sin(t*2.6),2,19,19); fl(c,'#3A2418'); el(c,11*math.sin(t*2.6),2,10,10); fl(c,'#0F0A08'); el(c,11*math.sin(t*2.6)+7,-7,6,6); fl(c,'#FFFFFF'); el(c,0,0,50,50); fl(c,'#DDF3FA',.18); el(c,0,0,50,50); st(c,'#D49A2A',10); path(c,'M-28 -18Q-18 -34 0 -36'); st(c,'#FFFFFF',6); c.restore()
CX,SEAT=540,1130; LX,LY,IX=800,1375,275
nod=lambda u:math.sin(u*3.3)
SH=[(wa(3,'Shit'),16),(wa(4,'straight',1),12),(T[5][0]+.1,10),(wa(7,'leaves')+.1,8),(wa(8,'fuck,'),18),(T[9][0],8),(wa(9,'A'),8),(wa(9,'Are'),8),(wa(14,'Fuck'),18),(wa(15,'shake')+.05,12)]
def scene(c,t):
    i=max(k for k in range(18) if t>=T[k][0] or k==0); a,b,e=T[i]; u=t-a; n=cl((t-a)/(e-a)); h=t<b+.05
    lz=P(red=1,lid=.36,mouth='flat',blink=bl(t,.4)); it=P(blink=bl(t,1.3),look=(.6,.1)); rc=P(blink=bl(t,2)); cam=(540,960,1); rot=0; dark=0; room='wait' if i<=6 else 'off'
    lx,ly,s=CX,SEAT,4.0; sway=.02*math.sin(t*1.1); hands=None; op=0; night=0; iy=1416+3*math.sin(t*1.9); ix=IX; hold=None; meer=0; front=None; clk=10.2+t*.03; ih=[(ix-95,TY-4),(ix+110,TY-4)]; lh=[(LX-150,TY-4),(LX+165,TY-2)]; loff=LX; lofy=LY+3*math.sin(t*2.2); trip=0; showint=True
    if i==0:
        k=wa(0,'trying'); lz.update(lid=.5-.06*math.sin(t*1.3),look=(.25*math.sin(t*.8),.1),tilt=sway*3,mouth='smirk' if t<k else 'grin',brow=.5 if t>k else 0); trip=1
        if t>k: lz.update(lid=.3,wide=1.08,look=(.9*math.sin((t-k)*3),0),sweat=.4)
        cam=(540,lp(930,860,sm(n)),lp(.98,1.32,sm(n))); rot=.018*math.sin(t*1.2)
        if u<.9: cam=(540,760,lp(2.1,1.9,u/.9))
    elif i==1:
        q=(u%1.9)/1.9; l1=.35+.65*sm(math.sin(math.pi*cl(q*1.5))*1.2); l2=.35+.65*sm(math.sin(math.pi*cl(q*1.5-.42))*1.2); lz.update(lid=(l1,l2),blink=0,mouth='smile',tilt=.05*math.sin(t*1.3),look=(0,.2)); cam=(540,700,lp(2.2,2.5,n)); rot=.03*math.sin(t*1.1); trip=1
    elif i==2:
        y=wa(2,'or'); clk=10.2+(t-y)*3.2*sm((t-y)*2) if t>y else 10.2
        rc.update(mouth='talk' if .2<u<1.6 else 'flat',mo=tk(t,a+.2,a+1.6),look=(-.9,0),brow=-.4,bang=-.7,lid=.22); k=sm(u/.5); cam=(lp(1100,1760,k),lp(900,840,k),1.0+.05*n)
        if t>y: cam=(1480,560,lp(1.5,1.9,sm((t-y)/.8)))
    elif i==3:
        ac=wa(3,'Act'); lz.update(lid=0 if t<ac else .15,wide=1.27 if t<ac else 1.12,mouth='teeth' if t<ac else 'grin',brow=1.2 if t<ac else .8,look=(0,0),blink=0,sweat=.5,tense=1); cam=(540,730,2.0+.15*eo(u/.2)); 
    elif i==4:
        no=wa(4,'No'); st1=wa(4,'straight.') ; k=bk((t-a)/.35); k2=bk((t-wa(4,'too'))/.25); lz.update(sq=1+.08*k+.16*k2,mouth='grin' if t<no else 'teeth',lid=.1,wide=1.1+.1*k2,brow=.9,look=(0,0) if t<no else (.8*math.sin(t*9),0),blink=0,sweat=.6); cam=(540,850,lp(1.2,1.1,n))
    elif i==5:
        meer=bk((t-wa(5,'fucking'))/.35); lz.update(sq=1.26,lid=.05,wide=1.2,mouth='flat',brow=1,look=(max(-1,min(1,3*math.sin(t*2.2+1))),0),tilt=.05*max(-1,min(1,3*math.sin(t*2.2+1))),blink=0); hands=[(CX-42,SEAT-250),(CX+42,SEAT-250)]; cam=(540,lp(820,840,n),lp(1.12,1.0,sm(n)))
    elif i==6:
        d=wa(6,'opens'); so=wa(6,'so'); op=sm((t-d+.1)/.45); lz.update(look=(-1,-.1),lid=.2,wide=1.15,brow=.8,mouth='teeth' if op>.5 else 'flat',tilt=-.06*op,sweat=.6); it.update(mouth='talk' if t>=so else 'grin',mo=tk(t,so,b),look=(.8,.3) if t>so-.2 else (.2,0),brow=.6,tilt=.05*math.sin(u*2.5)); cam=(lp(200,170,n),lp(900,880,n),lp(.98,1.02,n))
        if t>so-.05: cam=(-130,lp(720,700,n),1.65)
    elif i==7:
        lv=wa(7,'leaves'); em=wa(7,'Completely'); lz.update(mouth='smile',lid=.3,look=(0,-.8) if t<em else (0,0),wide=1.05); cam=(700,850,1.25)
        if t>em: lz.update(mouth='flat',lid=0,wide=1.12,brow=.3,blink=0); cam=(LX-20,830,lp(1.75,2.05,sm((t-em)/1.6)))
    elif i==8:
        lz.update(mouth='wob',lid=.1,wide=1.15,look=(-.3,-.7) if t<wa(8,'oh') else (0,0),brow=.9,sweat=.7,tense=.6,blink=0); lz['mouth']='frown' if t<wa(8,'oh') else 'teeth'; cam=(LX,890,1.5+.12*n)
        if wa(8,'oh')<=t<wa(8,'you',1) if len([q for q in WORDS[8] if q[0]=='you'])>1 else 0: lz.update(wide=1.27)
    elif i==9:
        room='fan'; q=0 if t<wa(9,'A') else 1 if t<wa(9,'Are') else 2
    elif i==10:
        bt=wa(10,'but')
        if t<bt: lz.update(hat=hat_det,mouth='smirk',onebrow=1,lid=(.3,0),wide=1.0,look=(math.sin(t*2.6),.1),brow=.5,tilt=.06*math.sin(t*2.6),blink=0); cam=(LX-40,900,1.45); hold='mag'; lh=[(LX-150,TY-4),(LX+70,1010)]
        else: k=sm((t-bt)/(b-bt-.35)); cam=(lp(1350,2560,k),880,1.0)
    elif i==11: w=wa(11,'why'); it.update(mouth='talk' if t>=w else 'smile',mo=tk(t,w,b),look=(.8,0),brow=.6,tilt=.04*math.sin(u*2)); cam=(IX+40,lp(850,830,n),lp(1.5,1.6,n))
    elif i==12: w=wa(12,'because'); lz.update(mouth='talk' if t>=w else 'grin',mo=tk(t,w,b),look=(-.8,0),lid=.25,brow=.7,tilt=-.05*math.sin(u*3)); cam=(LX-30,880,lp(1.5,1.58,n)); lh=[(LX-190,1120+10*math.sin(t*6)),(LX+165,TY-2)]
    elif i==13:
        g1=wa(13,'That'); on=t<wa(13,'job.')+.3 or g1<=t<b; lz.update(mouth='talk' if on else 'teeth',mo=tk(t,a,b) if on else 0,look=((-.9,0) if t<g1 else (.9,-.3)) if t<b else (-.8,0),lid=.05,wide=1.2,brow=.9,sweat=.75,tense=1,blink=0); it.update(mouth='flat',onebrow=1,look=(.9,0),lid=.2)
        cam=(LX-20,880,1.7) if t<b else (540,900,1.02)
    elif i==14:
        f=wa(14,'Fuck'); f2=wa(14,'She',0) if t<f else wa(14,'absolutely')
        it.update(mouth='flat',look=(.7,.1),lid=.3+.18*sm((t-f)*3),brow=-.4,bang=-.9*sm((t-f)*3),onebrow=1,tilt=0,blink=0); it['dy']=10*nod(u); cam=(IX+30,840+0*nod(u),lp(1.6,1.75,n)+.35*eo((t-f)/.2)*(t>f)); dark=.45*sm((t-f)*4)
        if t>wa(14,'absolutely')-.05: lz.update(mouth='teeth',lid=0,wide=1.27,look=(-.6,0),brow=1.2,sweat=.9,tense=1,blink=0); cam=(LX,850,2.1+.2*(t-f2)); dark=.45
    else:
        su=wa(15,'stands'); sk=wa(15,'shake'); k=sm((t-su+.1)/.5); iy=lp(1416,1235,k); ix=lp(IX,265,k)
        it.update(mouth='smile',look=(.8,.4),brow=.4); lz.update(mouth='grin',look=(-.8,-.2),lid=.25,brow=.6)
        am=70*sm((t-sk)/.2); sp=13 if i==15 else 17 if i==16 else 21; hy=1010+am*math.sin(t*sp); r1=bk((t-wa(15,'puts'))/.35); r2=sm((t-wa(15,'you')) /.3)
        ih=[(ix-95,TY-4) if k<.5 else (ix-150,1190),(lp(ix+130,528,r1),lp(1150,hy,r1))]; lh=[(lp(LX-150,548,r2),lp(TY-4,hy,r2)),(LX+165,TY-2)]; cam=(540,lp(920,890,k),lp(1.0,1.06,n))
        if i==16: it.update(mouth='flat',look=(.6,.9),brow=.7,onebrow=1); lz.update(mouth='teeth',look=(-.6,.9),lid=.05,wide=1.15,sweat=.4,brow=.8); cam=(540,lp(960,940,n),lp(1.35,1.5,n))
        if i==17:
            y=wa(17,'because'); d=max(0,t-y); night=.5-.5*math.cos(d*3.1) if t<b+.35 else lp(.5-.5*math.cos((b+.35-y)*3.1),1,sm((t-b-.35)/.4))
            it.update(mouth='flat',lid=.35+.2*cl(d/3),look=(.2,.3),brow=-.2,tilt=.03*math.sin(t*sp),blink=0); lz.update(mouth='frown' if t<b else 'flat',lid=.1 if t<b else .45,wide=1.18 if t<b else 1,look=(-.5,.6) if t<b else (0,.05),brow=.8 if t<b else -.3,bang=1.2 if t<b else 0,sweat=.6,blink=0); z2=sm((t-b-.7)/1.2); cam=(lp(540,LX-60,z2),lp(890,890,z2),lp(1.0,1.55,z2)); dark=.3*night*(t>b)
    sh=sum(am*math.exp(-(t-th)*11)*math.sin((t-th)*70) for th,am in SH if 0<=t-th<.5)
    cx,cy,z=cam; cy-=60*cl((1.35-z)/.2)
    def C_(d=1): c.identity_matrix(); c.translate(540+sh*d,960+sh*.6*d); c.rotate(rot*d); zz=1+(z-1)*d; c.scale(zz,zz); c.translate(-(540+(cx-540)*d),-(960+(cy-960)*d))
    if room=='fan': fantasy(c,t,q,sh)
    elif room=='wait':
        C_(); c.set_source_surface(WB,-900,-500); c.paint(); clock(c,1440,400,112,clk)
        if trip:
            for q in range(5): r=((t*.22+q/5)%1); el(c,540,700,120+900*r,120+900*r); st(c,('#F59AB5','#7FD3F2','#F9C93A','#8FE0B0','#EF7F63')[q],40,.3*math.sin(math.pi*r))
        if i==6: door(c,op); (standing(c,it,t) if op>.02 else None)
        if i==6:
            c.save(); c.rectangle(-330,1050,340,190); c.new_path(); c.restore()
        for x in(180,540,900): pchair(c,x,SEAT+34,1.05)
        if i==6:
            c.rectangle(-300,1050,200,1) ; c.new_path(); doorleaf(c,op)
        plant(c,1130,1330,.95); 
        if i==2: char(c,'rec',1760,1130,4.0,rc,t); counter(c); arm(c,'rec',1760,1130,4.0,rc,0,(1640,1046)); arm(c,'rec',1760,1130,4.0,rc,1,(1880,1046))
        if meer>0:
            for x,p in((180,0),(900,2)): meerkat(c,x,SEAT+20+260*(1-meer),2.0,t,p) if meer>.05 else None
        legs(c,lx,ly,4.0); char(c,'lazy',lx,ly,4.0,lz,t)
        rr(c,lx-112,ly-26,224,60,26); fl(c,'#2E2E3B')
        for sd in(0,1):
            g=-1 if sd==0 else 1; arm(c,'lazy',lx,ly,4.0,lz,sd,hands[sd] if hands else (lx+g*108,ly+44))
    else:
        C_(.9); c.set_source_surface(OB,-900,-500); c.paint(); sky(c,night,t); C_()
        if i==10 and t>=wa(10,'but'):
            for x in(1350,1640,1930): pchair(c,x,1190,1.15,'#E9694E','#A83E29')
            plant(c,2520,1450,1.5)
        pan=i==10 and t>=wa(10,'but')
        if not pan: chair(c,ix if i<15 else IX,1330,1); chair(c,LX,1330,1); plant(c,30,1290,.8,True,cl((t-wa(17,'because'))/3) if i==17 else 0)
        yy=iy+it.get('dy',0)
        if not pan: char(c,'int',ix,yy,4.2,it,t); char(c,'lazy',LX,lofy,4.6,lz,t); desk(c)
        for sd in(0,1) if not pan else (): arm(c,'int',ix,yy,4.2,it,sd,ih[sd],bend=.25 if i<15 or sd==0 else .1)
        for sd in(0,1) if not pan else (): arm(c,'lazy',LX,lofy,4.6,lz,sd,lh[sd],bend=.25 if i<15 or sd==1 else .1)
        if hold=='mag': hold_(c,LX+78,890,2.0,t)
        if i==17 and t>wa(17,'nobody'):
            k=cl((t-wa(17,'nobody'))/1.2)
            for ox,oy,g in((40,TY-26,1),(1040,TY-26,-1)):
                for q in range(5): an=-math.pi/2+g*q*math.pi/8; c.move_to(ox,oy); c.line_to(ox+math.cos(an)*150*k,oy+math.sin(an)*150*k); st(c,'#FFFFFF',3,.8)
                for r in(50,90,130): c.move_to(ox,oy-r*k); [c.line_to(ox+math.cos(-math.pi/2+g*q*math.pi/8)*r*k,oy+math.sin(-math.pi/2+g*q*math.pi/8)*r*k) for q in range(5)]; st(c,'#FFFFFF',3,.8)
        if i==7:
            lv=wa(7,'brain'); d=t-lv
            if 0<d<2.6: pp=bk(d/.4); wk=max(0,d-.55); brain(c,LX-15-wk*330,lp(620,500,pp)+ (0 if wk<=0 else min(wk*500,60)),1.7*min(1,pp),t,1 if wk>0 else 0)
    c.identity_matrix()
    if i==7 and t>wa(7,'Completely')+.1:
        k=bk((t-wa(7,'Completely')-.1)/.3); c.save(); c.translate(540,300); c.scale(k,k)
        for x,y,r in((-250,0,130),(-90,-60,150),(110,-55,150),(260,5,125),(0,60,170)): el(c,x,y,r,r*.8); fl(c,'#FFFFFF')
        el(c,120,235,30,26); fl(c,'#FFFFFF'); el(c,150,290,16,14); fl(c,'#FFFFFF'); d=t-wa(7,'Completely'); x=-280+d*240; c.move_to(-280,110); c.line_to(280,110); st(c,'#D9B98C',8); c.translate(x,58-abs(math.sin(d*6))*46); c.rotate(d*7)
        for q in range(7): c.rotate(math.pi/3.5); el(c,8,0,42,24); st(c,'#A8793F',5)
        c.restore()
    if dark>0: g=cairo.RadialGradient(540,860,300,540,900,1200); g.add_color_stop_rgba(0,.03,.05,.18,dark*.2); g.add_color_stop_rgba(1,.03,.05,.18,min(1,dark*2)); c.set_source(g); c.paint()
    if i==8:
        k=bk(u/.35); c.save(); c.translate(540,300); c.rotate(-.03); c.scale(k,k); rr(c,-400,-170,800,360,30); fl(c,'#14141A',.25); rr(c,-400,-182,800,360,30); fl(c,'#FFF9EC',1,'#14141A',8); rr(c,-400,-182,800,70,30); fl(c,'#7A2F68'); txt(c,'APPLICATION',0,-128,46)
        for q,(nm,w) in enumerate((('NAME',wa(8,'name')),('AGE',wa(8,'age')),('JOB',wa(8,'job')))):
            yy=-50+q*84; c.select_font_face('Inter Black',0,0); txt(c,nm,-280,yy,50,'#14141A'); c.move_to(-170,yy+8); c.line_to(350,yy+8); st(c,'#D9B79A',5); kk=bk((t-w)/.25)
            if kk>0: c.save(); c.translate(90,yy-14); c.scale(kk,kk); txt(c,'???',0,20,70,'#D8402F'); c.restore()
        c.restore()
    if i==10 and t>=wa(10,'but'):
        for q,(nm,w,x) in enumerate((('CHAIR',wa(10,'but')+.15,1350),('CHAIR',wa(10,'everything')+.2,1640),('CHAIR',wa(10,'just'),1930),('FAKE PLANT',wa(10,'fake'),2520))):
            k=bk((t-w)/.25); sx=x-cx+540
            if k>0 and -300<sx<1400: c.save(); c.translate(sx,610 if q<3 else 480); c.rotate((-.05,.04,-.03,.03)[q]); c.scale(k,k); w2=150 if q<3 else 270; rr(c,-w2,-56,2*w2,104,22); fl(c,'#FFFFFF' if q<3 else '#FFD93B',1,'#14141A',7); txt(c,nm,0,20,62,'#14141A'); c.restore()
    cens=lambda w:w.replace("fuck","f*ck").replace("Fuck","F*ck").replace("Shit","Sh*t")
    for li,ws,s0,s1 in CH:
        if s0<=t<s1:
            W_=[cens(w[0]).upper() for w in ws]; W_[-1]=W_[-1].rstrip(',.:'); full=' '.join(W_); k=.82+.18*bk((t-s0)/.13); c.select_font_face('Inter Black',0,0); size=104; c.set_font_size(size); wd=c.text_extents(full).x_advance
            if wd>900: size*=900/wd; c.set_font_size(size); wd=c.text_extents(full).x_advance
            c.save(); c.translate(540,1500); c.scale(k,k); sw=c.text_extents('a a').x_advance-c.text_extents('aa').x_advance; c.set_line_join(1)
            for pas in(0,1):
                x=-wd/2
                for w,s in zip(ws,W_):
                    c.move_to(x,0); c.text_path(s); aw=c.text_extents(s).x_advance
                    if pas==0: c.set_source_rgb(*hx('#14141A')); c.set_line_width(26); c.stroke()
                    else: c.set_source_rgb(*hx('#FFD93B' if w[0] in Y else '#FFFFFF')); c.fill()
                    x+=aw+sw
            c.restore()
def fantasy(c,t,q,sh):
    w=[T[9][0],wa(9,'A'),wa(9,'Are')][q]; d=t-w; a,b=(('#F7B84A','#F2A32C'),('#B98A64','#A87850'),('#A9E4F0','#8FD6E6'))[q]; c.set_source_rgb(*hx(a)); c.paint(); c.save(); c.translate(540+sh,820); c.rotate(t*.25)
    for k in range(12): c.rotate(math.pi/6); c.move_to(0,0); c.line_to(1700,-220); c.line_to(1700,220); c.close_path(); fl(c,b)
    c.restore(); p=P(red=1,lid=.2,wide=1.12,brow=.8,look=(math.sin(t*3),0),mouth='teeth' if q<2 else 'smile',hat=(hat_hard,hat_cafe,hat_dent)[q],sweat=.4,blink=0); k=bk(d/.3); x,y,s=540+sh,1500+400*(1-k),5.4
    if q==0:
        for bx,by,bw in((40,1130,260),(90,890,230),(790,1130,270),(830,880,220)): rr(c,bx,by+300*(1-k),bw,250,8); fl(c,'#C98553',1,'#74421F',7); c.rectangle(bx+bw/2-22,by+300*(1-k),44,250); fl(c,'#E3B98C')
    if q==2:
        c.save(); c.translate(180,760+300*(1-k)); c.rotate(-.12+.04*math.sin(t*5)); path(c,'M-120 -110Q-60 -160 0 -120Q60 -160 120 -110Q150 -20 90 60Q80 190 44 190Q22 190 0 90Q-22 190 -44 190Q-80 190 -90 60Q-150 -20 -120 -110Z'); fl(c,'#FFFFFF',1,'#7FB4C4',9)
        for g in(-1,1): el(c,g*36,-40,13,16); fl(c,'#14141A')
        c.move_to(-26,4); c.curve_to(-10,30,10,30,26,4); st(c,'#14141A',8); c.restore()
    char(c,'lazy',x,y,s,p,t); rr(c,-50,1640,1200,400,10); fl(c,('#8A5534','#6B3A20','#5FAFC4')[q]); h=[(230,1330),(850,1330)]
    if q==0: rr(c,300,1240,480,330,8); fl(c,'#E3A46C',1,'#74421F',8); c.rectangle(512,1240,56,330); fl(c,'#F3CBA0'); h=[(290,1400),(790,1400)]
    if q==1: 
        c.save(); c.translate(830,1240); path(c,'M-80 -120H80L58 110H-58Z'); fl(c,'#FFF9EC',1,'#8A5534',7); rr(c,-92,-150,184,40,12); fl(c,'#3E7A4E',1,'#234A2E',6); c.rectangle(-68,-40,136,76); fl(c,'#C98553'); txt(c,'???',0,18,54,'#FFFFFF'); c.restore(); h=[(230,1420),(760,1280)]
    if q==2: c.move_to(850,1300); c.line_to(930,1040); st(c,'#7B8292',18); el(c,940,1010,46,46); fl(c,'#DDE6F0',1,'#7B8292',9)
    if q!=2: h=h
    else: h=[(260,1410),(850,1300)]
    for sd in(0,1): arm(c,'lazy',x,y,s,p,sd,h[sd])
    c.identity_matrix()
def frame(t): s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); scene(c,t); s.flush(); return s
if __name__=='__main__':
    if sys.argv[1]=='s':
        from PIL import Image
        ims=[Image.frombuffer('RGBX',(W,H),bytes(frame(float(x)).get_data()),'raw','BGRX',0,1).convert('RGB').resize((324,576)) for x in sys.argv[3:]]; n=min(6,len(ims)); r=-(-len(ims)//n); o=Image.new('RGB',(324*n,576*r))
        for k,m in enumerate(ims): o.paste(m,((k%n)*324,(k//n)*576))
        o.save(sys.argv[2],quality=88)
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for k in range(int(sys.argv[2]),int(sys.argv[3])): p.stdin.write(bytes(frame(k/FPS).get_data()))
        p.stdin.close(); p.wait()
