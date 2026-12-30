import sys; sys.path[:0]=["../../scripts","."]
from toon import *; from timing import *
def tk(t,a,b): return abs(math.sin(t*19)*math.sin(t*7.3+1))*.8+.2 if a<=t<b else 0
def bl(t,s): return 1 if (t+s)%2.9<.11 else 0
BG=cairo.ImageSurface(0,2100,2500); _c=cairo.Context(BG); _c.translate(500,300); bgdraw(_c); BG.flush()
LX,LY,WX,WY,WS=790,1375,290,1416,1185
FR_=[30]
def scene(c,t):
    i=max(k for k in range(12) if t>=T[k][0] or k==0); a,b,e=T[i]; u=t-a; n=(t-a)/(e-a)
    look=lambda x,y:(x,y)
    lz=P(blink=bl(t,.4)); wtr=P(blink=bl(t,1.7),look=(.5,.2)); mg=P(blink=bl(t,1.2)); lx,ly=LX,LY+3*math.sin(t*2.2); wx,wy=WX,WS+3*math.sin(t*1.9+1)
    man=None; fries=30; cam=(540,960,1); LA=[None,None]; WA=[None,None]; MA=[None,None]; plx,ply=LX-30,TY-2; dark=0; seat=False; heaven=0; front=None
    LA=[(lx-150,TY-6),(lx+165,TY-2)]
    if i==0:
        k=eo(u/1.05); plx,ply=lp(120,LX-30,k),lp(820,TY-2,sm(u/1.05)) ; put=u<1.3
        m=wa(0,'enjoy'); wtr.update(mouth='talk' if t>=m else 'smile',mo=tk(t,m,b),look=(.8,.4),tilt=.05*math.sin(u*2),bodytilt=.16*k*(1-sm((u-1.3)/.5)))
        WA=[(wx-165,wy+30),(plx-190,ply+4) if put else (lp(plx-190,wx+190,sm((u-1.3)/.5)),lp(ply,TY-40,sm((u-1.3)/.5)))]
        lz.update(look=(-.2,.9) if u<1.7 else (-.8,-.5),mouth='smile' if u<.9 else 'grin',brow=.8,wide=1.08,tilt=-.04)
        LA=[(lx-190,TY-6),(lx+190,TY-2)]; cam=(lp(560,540,sm(n)),lp(930,960,sm(n)),lp(1.12,1.0,sm(n)))
    elif i==1:
        y2=wa(1,'you',1); lz.update(mouth='talk' if t>=y2 else 'grin',mo=tk(t,y2,b),look=(-.6,-.35),brow=.9,tilt=-.07*sm(u*3),wide=1.05); th=bk(u/.35)
        LA=[(lx-150,lerp(TY,1105,th)),(lx+190,TY-2)]; front='thumb'; wtr.update(mouth='smile'); cam=(735,lp(930,915,n),lp(1.62,1.75,sm(n)))
    elif i==2:
        z=eo(max(0,t-wa(2,'have'))/.18); lz.update(mouth='teeth',wide=1.0+.27*z,look=(-.15*math.sin(u*31)*z*.3,0),brow=.4+.8*z,sweat=max(.01,sm((u-.9)/1.5)),tense=1,blink=0)
        cam=(LX,lp(905,860,z),lp(1.7,2.35,z)+.12*n); dark=.42*z; wtr.update(mouth='flat',brow=.8)
        LA=[(lx-190,TY-6),(lx+190,TY-2)]
    elif i==3:
        lz.update(mouth='teeth' if u<1.4 else 'frown',look=(.95 if int(u/.42)%2 else -.95,-.1),wide=1.15,brow=.6,sweat=.5,tense=.7); wtr.update(mouth='flat',tilt=.1,brow=.7,onebrow=1,look=(.8,.3)); cam=(560,945,lp(1.08,1.15,n))
        LA=[(lx-190,TY-6),(lx+190,TY-2)]
    elif i==4:
        cm=wa(4,'commit'); f=eo((t-cm)/.25); lz.update(mouth='smirk' if t>cm else 'flat',onebrow=1 if t>cm else 0,lid=.3*f,look=(-.5*f,-.8*(1-f)),brow=.4,bang=.8*f,tilt=-.08*f)
        cam=(lp(760,790,n),lp(870,900,n),1.42+.28*f+.06*n); wtr.update(mouth='flat'); LA=[(lx-190,TY-6),(lx+190,TY-2)]
    elif i==5:
        k=bk((u-.35)/.4); s1=wa(5,'Sit'); lz.update(mouth='talk' if t>=s1 else 'smirk',mo=tk(t,s1,b),onebrow=1,lid=.22,look=(-.95,.25),brow=.5,tilt=-.05,bodytilt=-.06*k)
        LA=[(lp(lx-190,470,k),lp(TY-6,1120+6*math.sin(t*9),k)),(lx+190,TY-2)]; front='point'
        q=sm((u-1.0)/.4); wtr.update(mouth='flat',look=(lp(.8,-.2,q),lp(.1,1,q)),brow=.9,wide=1.1,tilt=.06*q); wx=lp(WX,215,sm((u-.3)/.5)); cam=(lp(560,500,sm(n)),970,lp(1.0,1.1,sm(n)))
    elif i==6:
        d=bk(u/.38); wy=lp(WS,WY,d); seat=True; wtr.update(mouth='smile',look=(.9,.1),brow=.7,sq=1-.1*math.exp(-u*7)*math.sin(u*22),wide=1.06); lz.update(mouth='flat',look=(-.95,0) if u<.9 else (0,.05),wide=1.14,brow=.3,lid=.0 if u<.9 else .35,tense=.6)
        WA=[(wx-80,TY-4),(wx+100,TY-4)]; LA=[(lx-190,TY-6),(lx+190,TY-2)]; cam=(540,lp(950,960,n),lp(1.02,1.07,n))
    elif i==7:
        seat=True; wy=WY; fries=int(lp(28,14,sm(n))); ph=(u*1.55)%1; r=sm(ph*2) if ph<.5 else 1-sm((ph-.5)*2); hx_,hy_=lp(wx+45,LX+10,r),lp(wy-420,TY-95,r)
        wtr.update(mouth='chew',look=(.8,.6),blink=1 if ph>.8 else 0,tilt=.05*math.sin(u*9),cheek=1); WA=[(wx-110,TY-4),(hx_,hy_)]; front='fries' if ph>.45 else None
        lz.update(mouth='frown',look=(-.55,1),brow=-.4,bang=-1,wide=1.1,tilt=.05); LA=[(lx+60,TY-2),(lx+190,TY-2)]; cam=(lp(560,530,n),lp(960,980,n),lp(1.16,1.24,n))
    elif i==8:
        seat=True; wy=WY+5*math.sin(t*15); fries=14; wtr.update(mouth='cry',tears=1,blink=1 if (u%.9)<.35 else 0,look=(.4,-.4),brow=.7,bang=1.5,tilt=-.12+.03*math.sin(t*13),tense=1)
        WA=[(wx-125,wy-430+18*math.sin(t*5)),(wx+130,TY-4)]; front='napkin'; pt=abs(math.sin(t*7)); LA=[(wx+175,wy-330-46*pt),(lx+190,TY-2)]; lz.update(mouth='flat',lid=.46,look=(0,.05),brow=-.3,tilt=.03); cam=(lp(500,540,n),lp(925,945,n),lp(1.22,1.14,n))
    elif i==9:
        seat=True; wy=WY; fries=13; k=sm(u/1.9); heaven=sm((u-.5)/.8); man=(lp(1500,560,k),905-abs(math.sin(u*6))*22*(1-k)); mg.update(mouth='smile',look=(0,.6),tilt=.05*math.sin(u*3))
        lz.update(look=(.9,-.7) if u<1.3 else (-.75,-1),mouth='grin' if u>1.2 else 'flat',wide=1.2,brow=1,star=bk((u-1.5)/.35) if u>1.5 else 0,tilt=.1 if u<1.3 else -.1); wtr.update(mouth='frown',look=(.9,-.5),brow=.6,bang=1.2); WA=[(wx-90,TY-4),(wx+120,TY-4)]; LA=[(lx-190,TY-6),(lx+190,TY-2)]
        if u>1.7: LA=[(lx-65,TY-140),(lx+35,TY-140)]
        cam=(lp(640,560,k),lp(930,860,k),lp(1.05,1.12,k))
    elif i==10:
        seat=True; wy=WY; fries=13; heaven=1; m=wa(10,'enjoy'); man=(560,905); mg.update(mouth='talk' if t>=m else 'smile',mo=tk(t,m,b),look=(.35,.45),brow=.6,tilt=.07*math.sin(u*2.4)); lz.update(mouth='grin',star=1,look=(-.7,-1),brow=1,wide=1.15)
        cam=(555,lp(600,585,n),lp(1.62,1.74,n)); LA=[(lx-65,TY-140),(lx+35,TY-140)]; WA=[(wx-90,TY-4),(wx+120,TY-4)]
    else:
        seat=True; fries=13; wy=WY; y2=wa(11,'you',1); k=sm((t-b)/.45); man=(lp(560,545,k),lp(905,1230,bk((t-b)/.5) if t>b else 0)); sp=sm((t-b)/.4); wx=lp(WX,205,sp); lx=lp(LX,885,sp)
        real=t>b-.1; heaven=1-sm((t-b)/.2); mg.update(mouth='smile' if t<b+.1 else 'grin',look=(.7,.1) if t<b+.9 else (0,0),brow=.8,wide=1.08); wtr.update(mouth='smile',look=(.8,-.1),brow=.6)
        if not real: lz.update(mouth='talk' if t>=y2 else 'grin',mo=tk(t,y2,b),look=(-.6,-.7),brow=.9)
        elif t<b+.55: lz.update(mouth='teeth',wide=1.27,look=(-.4,-.2),brow=1.2,tense=1,blink=0)
        else: lz.update(mouth='flat',lid=.47,look=(0,.05),brow=-.35,blink=0)
        LA=[(lx-205,TY-4),(lx+170,TY-2)]; WA=[(wx-60,TY-4),(wx+110,TY-4)]
        if k>.9: MA=[(man[0]-70,TY-4),(man[0]+60,TY-4)]
        z2=sm((t-b-.9)/1.3)
        cam=(LX-25,905,lp(1.5,1.56,n)) if t<b else (lp(545,lx-20,z2),lp(960,870,z2),lp(.98,1.75,z2))
        plx=lp(plx,875,sp)
    sh=0
    for th,am in SH:
        if 0<=t-th<.5: sh+=am*math.exp(-(t-th)*11)*math.sin((t-th)*70)
    cx,cy,z=cam; cy-=60*cl((1.35-z)/.2); 
    def C_(d=1): c.identity_matrix(); c.translate(540+sh*d,960+sh*.6*d); zz=1+(z-1)*d; c.scale(zz,zz); c.translate(-(540+(cx-540)*d),-(960+(cy-960)*d))
    C_(.86); c.set_source_surface(BG,-500,-300); c.paint()
    lamp(c,560,t,0); lamp(c,1180,t,2); lamp(c,-80,t,4)
    if heaven>0:
        c.save(); c.translate(560,380); c.rotate(t*.12)
        for k in range(14): c.rotate(math.pi/7); c.move_to(0,0); c.line_to(1700,-150); c.line_to(1700,150); c.close_path(); fl(c,'#FFFBE0',.33*heaven)
        c.restore(); glow(c,560,420,900,'#FFF6C4',.75*heaven)
    C_()
    if man: 
        if i==11: chair(c,man[0],min(man[1]+30,1290),.95)
        char(c,'manager',man[0],man[1],4.2,mg,t)
    chair(c,wx if seat else WX-20,1330,1); chair(c,lx,1330,1)
    if seat: char(c,'waiter',wx,wy,4.2,wtr,t); char(c,'lazy',lx,ly,4.6,lz,t)
    else: 
        if 0<=i<=5: c.save(); char(c,'waiter',wx,wy,4.2,wtr,t); c.restore(); chair(c,WX-70+0,1400,.8) if False else None
        char(c,'lazy',lx,ly,4.6,lz,t)
    table(c)
    pl=lambda:(plate(c,plx,ply,fries,t,0,1.0),steam(c,plx-70,ply-150,t) if i<1 else None)
    if i!=0: pl()
    if i in(1,2,3,4,5): WA=[(wx-150,wy+40),(wx+150,wy+40)] if i!=5 else [(wx-140,wy+45),(wx+130,wy+45)]
    for sd in (0,1):
        if WA[sd]: arm(c,'waiter',wx,wy,4.2,wtr,sd,WA[sd],front if (i==7 and sd==1) or (i==8 and sd==0) else None,t=t)
    if i==0: pl()
    for sd in (0,1):
        if MA[sd]: arm(c,'manager',man[0],man[1],4.2,mg,sd,MA[sd])
        if LA[sd]: arm(c,'lazy',lx,ly,4.6,lz,sd,LA[sd],front if i in(1,5) and sd==0 else None,bend=.25 if i not in(5,8) else .08)
    if i==8:  # memory bubble
        k=bk((u-.2)/.35); 
        if k>0:
            c.save(); c.translate(745,400); c.scale(k,k); el(c,-190,200,16,16); fl(c,'#FFFFFF'); el(c,-150,160,28,26); fl(c,'#FFFFFF')
            for x,y,r in((-110,0,105),(0,-50,130),(115,-5,110),(0,60,125)): el(c,x,y,r,r*.85); fl(c,'#FFFFFF')
            tr=sm((u-.9)/.5)
            for g in(-1,1): c.save(); c.translate(g*22*tr,8*tr); c.rotate(g*.2*tr); path(c,f'M0 70L{12*1} 40L-10 10L10 -18L0 -36Q{g*22} -78 {g*62} -58Q{g*96} -30 {g*66} 14Q{g*40} 46 0 70Z'); fl(c,'#E4405A',1,'#A81F38',4); c.restore()
            c.restore()
    c.identity_matrix()
    if dark>0:
        g=cairo.RadialGradient(540,860,300,540,900,1200); g.add_color_stop_rgba(0,0.03,0.05,.18,0); g.add_color_stop_rgba(1,.03,.05,.18,min(1,dark*2)); c.set_source(g); c.paint()
    if i in(3,4):   # option cards
        tl=wa(3,'laugh'); ts=wa(3,'sorry'); tc=wa(4,'option'); cm=wa(4,'commit')
        for j,(nm,t0,col) in enumerate((('LAUGH',tl-.1,'#22A7A7'),('SAY SORRY',ts-.25,'#22A7A7'),('COMMIT',tc,'#E4533C'))):
            k=bk((t-t0)/.32)
            if k<=0: continue
            out=sm((t-cm)/.3); y=[250,390,530][j]; off=0
            if j<2: off=-1200*out
            sc=k*(1+.28*out*(j==2)); yy=lp(y,400,out) if j==2 else y
            c.save(); c.translate(540+off,yy); c.rotate((-.03,.025,-.02)[j]); c.scale(sc,sc); rr(c,-330,-58,660,116,30); fl(c,'#14141A',.25); rr(c,-330,-66,660,116,30); fl(c,'#FFFFFF' if j<2 or out==0 else '#FFD93B',1,'#14141A',7); el(c,-262,-8,38,38); fl(c,col); txt(c,str(j+1),-262,10,50); txt(c,nm,35,16,64,'#14141A'); c.restore()
    # captions
    for li,ws,s0,s1 in CH:
        if s0<=t<s1:
            k=.82+.18*bk((t-s0)/.13); full=' '.join(w[0] for w in ws).upper().strip(',.:'); c.select_font_face('Inter Black',0,0); size=104; c.set_font_size(size); wd=c.text_extents(full).x_advance
            if wd>900: size*=900/wd; c.set_font_size(size); wd=c.text_extents(full).x_advance
            c.save(); c.translate(540,1500); c.scale(k,k); x=-wd/2; sw=c.text_extents('a a').x_advance-c.text_extents('aa').x_advance; c.set_line_join(1)
            for pas in(0,1):
                x=-wd/2
                for q,w in enumerate(ws):
                    s=w[0].upper(); s=s.strip(',.:') if q==len(ws)-1 else s; c.move_to(x,0); c.text_path(s); aw=c.text_extents(s).x_advance
                    if pas==0: c.set_source_rgb(*hx('#14141A')); c.set_line_width(26); c.stroke()
                    else: c.set_source_rgb(*hx('#FFD93B' if w[0] in Y else '#FFFFFF')); c.fill()
                    x+=aw+sw
            c.restore()
lerp=lp
SH=[(T[2][0]+.55,16),(wa(4,'commit'),18),(T[6][0]+.3,20),(T[11][1]+.42,24)]
def frame(t):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); scene(c,t); s.flush(); return s
if __name__=='__main__':
    if sys.argv[1]=='s':
        from PIL import Image
        ts=[float(x) for x in sys.argv[3:]]; ims=[]
        for t in ts:
            s=frame(t); ims.append(Image.frombuffer('RGBX',(W,H),bytes(s.get_data()),'raw','BGRX',0,1).convert('RGB').resize((432,768)))
        n=min(4,len(ims)); r=-(-len(ims)//n); o=Image.new('RGB',(432*n,768*r))
        for k,m in enumerate(ims): o.paste(m,((k%n)*432,(k//n)*768))
        o.save(sys.argv[2],quality=88)
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3])
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for k in range(a,b): p.stdin.write(bytes(frame(k/FPS).get_data()))
        p.stdin.close(); p.wait()
