import cairo, math, re, sys, subprocess, random
W,H,FPS=1080,1920,30
def hx(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def cl(x,a=0,b=1): return max(a,min(b,x))
def sm(x): x=cl(x); return x*x*(3-2*x)
def eo(x): x=cl(x); return 1-(1-x)**3
def bk(x): x=cl(x); k=1.7; return 1+(k+1)*(x-1)**3+k*(x-1)**2
def lp(a,b,k): return a+(b-a)*k
_pc={}
def path(c,d):
    if d not in _pc:
        out=[]
        for cmd,args in re.findall(r'([MLHVCQZ])([^MLHVCQZ]*)',d):
            n=[float(v) for v in re.findall(r'-?\d*\.?\d+',args)]; out.append((cmd,n))
        _pc[d]=out
    x=y=0
    for cmd,n in _pc[d]:
        if cmd=='M':
            c.move_to(n[0],n[1]); x,y=n[0],n[1]
            for i in range(2,len(n),2): c.line_to(n[i],n[i+1]); x,y=n[i],n[i+1]
        elif cmd=='L':
            for i in range(0,len(n),2): c.line_to(n[i],n[i+1]); x,y=n[i],n[i+1]
        elif cmd=='H': x=n[0]; c.line_to(x,y)
        elif cmd=='V': y=n[0]; c.line_to(x,y)
        elif cmd=='C':
            for i in range(0,len(n),6): c.curve_to(*n[i:i+6]); x,y=n[i+4],n[i+5]
        elif cmd=='Q':
            for i in range(0,len(n),4):
                a,b,e,f=n[i:i+4]; c.curve_to(x+2/3*(a-x),y+2/3*(b-y),e+2/3*(a-e),f+2/3*(b-f),e,f); x,y=e,f
        elif cmd=='Z': c.close_path()
def fl(c,col,a=1,ol=None,lw=1.6):
    c.set_source_rgba(*hx(col),a)
    if ol: c.fill_preserve(); c.set_source_rgba(*hx(ol),a); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    else: c.fill()
def st(c,col,w,a=1): c.set_source_rgba(*hx(col),a); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.stroke()
def el(c,x,y,rx,ry): c.save(); c.translate(x,y); c.scale(max(rx,.01),max(ry,.01)); c.new_sub_path(); c.arc(0,0,1,0,7); c.restore()
def rr(c,x,y,w,h,r):
    r=min(r,w/2,h/2); c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def glow(c,x,y,r,col,a):
    g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*hx(col),a); g.add_color_stop_rgba(1,*hx(col),0); c.set_source(g); c.rectangle(x-r,y-r,2*r,2*r); c.fill()
def txt(c,s,x,y,size,col='#FFFFFF',ol='#14141A',lw=0,font='Inter Black'):
    c.select_font_face(font,0,0); c.set_font_size(size); e=c.text_extents(s); c.move_to(x-e.x_advance/2,y); c.text_path(s)
    if lw: c.set_source_rgb(*hx(ol)); c.set_line_width(lw); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*hx(col)); c.fill()

C={
 'lazy':dict(o=(72,264),neck=(72,198),sh=((49,212),(95,212)),sleeve='#1FA5A5',dark='#0E6B6B',skin='#F6C7A0',sk2='#D9966B',iris='#3A2418',eyes=((55,156),(89,156)),er=(13,15),pr=8,brow=138,browc='#1C1C24',mouth=(72,181),mw=13,cheek=((44,172),(100,172)),aw=17),
 'waiter':dict(o=(190,248),neck=(190,158),sh=((171,176),(209,176)),sleeve='#FFFFFF',dark='#C9CEDA',skin='#F1C19A',sk2='#CF8F63',iris='#33512F',eyes=((176,106),(204,106)),er=(11,13),pr=7,brow=89,browc='#4E2E19',mouth=(190,141),mw=10,cheek=((163,124),(217,124)),aw=14),
 'manager':dict(o=(308,276),neck=(308,220),sh=((276,234),(340,234)),sleeve='#2A4182',dark='#1B2A52',skin='#F5C9A6',sk2='#D59A72',iris='#355C8A',eyes=((292,178),(324,178)),er=(11,13),pr=7,brow=158,browc='#A7ACB8',mouth=(308,206),mw=13,cheek=((276,196),(340,196)),aw=17)}
def P(**k):
    d=dict(look=(0,0),blink=0,lid=0,wide=1,brow=0,bang=0,mouth='smile',mo=0,tilt=0,sq=1,sweat=0,tears=0,tense=0,star=0,bodytilt=0); d.update(k); return d
def tf(c,n,x,y,s,p):
    ox,oy=C[n]['o']; c.translate(x,y); c.rotate(p['bodytilt']); c.scale(s/math.sqrt(p['sq']),s*p['sq']); c.translate(-ox,-oy)
def mouth(c,n,p,t):
    x,y=C[n]['mouth']; w=C[n]['mw']; m=p['mouth']; L=C[n].get('lip','#7A3526')
    if m=='talk' and p['mo']<.12: m='smile'
    if m=='smile': c.move_to(x-w,y-2); c.curve_to(x-w/2,y+7,x+w/2,y+7,x+w,y-2); st(c,L,3)
    elif m=='talk':
        el(c,x,y+2,w*.72,3+9*p['mo']); c.save(); c.clip_preserve(); fl(c,'#6B1F26'); el(c,x,y+6+9*p['mo'],w*.6,6); fl(c,'#E8747C'); c.rectangle(x-w,y-14,2*w,8); fl(c,'#FFFFFF'); c.restore()
    elif m=='grin':
        path(c,f'M{x-w*1.15} {y-4}Q{x} {y} {x+w*1.15} {y-4}Q{x+w} {y+13} {x} {y+13}Q{x-w} {y+13} {x-w*1.15} {y-4}Z'); fl(c,'#FFFFFF',1,L,2.2); c.move_to(x-w*.95,y+4); c.line_to(x+w*.95,y+4); st(c,'#D8D8E0',1.2)
    elif m=='teeth':
        rr(c,x-w*1.25,y-5,w*2.5,13,5); fl(c,'#FFFFFF',1,L,2.4)
        for i in range(-2,3): c.move_to(x+i*w*.45,y-5); c.line_to(x+i*w*.45,y+8)
        c.move_to(x-w*1.2,y+1.5); c.line_to(x+w*1.2,y+1.5); st(c,'#C9C9D4',1.1)
    elif m=='flat': c.move_to(x-w*.8,y+2); c.line_to(x+w*.8,y+2); st(c,L,3)
    elif m=='frown': c.move_to(x-w*.9,y+6); c.curve_to(x-w/2,y-4,x+w/2,y-4,x+w*.9,y+6); st(c,L,3)
    elif m=='smirk': c.move_to(x-w*.8,y+4); c.curve_to(x-2,y+7,x+w*.6,y+3,x+w,y-6); st(c,L,3)
    elif m=='chew':
        k=math.sin(t*17); el(c,x+3*k,y+3,w*.62,3.2+1.8*abs(k)); fl(c,'#8C3B2C')
    elif m=='cry':
        k=.5+.5*math.sin(t*14); path(c,f'M{x-w} {y+10}Q{x-w} {y-7} {x} {y-7}Q{x+w} {y-7} {x+w} {y+10}Q{x} {y+3-3*k} {x-w} {y+10}Z'); fl(c,'#6B1F26',1,L,2)
def head(c,n,p,t):
    d=C[n]; sk,s2=d['skin'],d['sk2']
    if n=='lazy':
        for ex in (27,117): el(c,ex,158,8,9); fl(c,'#E9AF85',1,s2)
        el(c,72,152,45,47); fl(c,sk,1,s2); c.save(); el(c,72,152,45,47); c.clip(); el(c,60,144,50,52); c.rectangle(0,60,150,170); c.set_fill_rule(1); fl(c,s2,.22); c.set_fill_rule(0); c.restore()
    elif n=='waiter':
        for ex in (152,228): el(c,ex,112,7,9); fl(c,'#DDA57D',1,s2)
        el(c,190,106,38,50); fl(c,sk,1,s2); c.save(); el(c,190,106,38,50); c.clip(); el(c,179,98,42,56); c.rectangle(130,30,130,150); c.set_fill_rule(1); fl(c,s2,.22); c.set_fill_rule(0); c.restore()
        path(c,'M152 100Q146 50 192 48Q236 48 228 100Q224 80 208 72Q190 84 164 78Q156 84 152 100Z'); fl(c,'#6B4226',1,'#4E2E19'); c.move_to(208,72); c.curve_to(200,62,188,59,176,58); st(c,'#8C5A36',3)
    elif 'hair' in d:
        d['hairback'](c); hxx,hyy,hrx,hry=d['head']
        for g in(-1,1): el(c,hxx+g*(hrx-1),hyy+6,7,9); fl(c,sk,1,s2)
        el(c,hxx,hyy,hrx,hry); fl(c,sk,1,s2); c.save(); el(c,hxx,hyy,hrx,hry); c.clip(); el(c,hxx-11,hyy-8,hrx+4,hry+6); c.rectangle(hxx-60,hyy-80,130,160); c.set_fill_rule(1); fl(c,s2,.3); c.set_fill_rule(0); c.restore(); d['hair'](c)
    else:
        el(c,308,118,19,18); fl(c,'#B9BEC9',1,'#8E94A3'); path(c,'M296 114Q308 106 320 114'); st(c,'#949AA8',2)
        el(c,308,176,45,45); fl(c,sk,1,s2); c.save(); el(c,308,176,45,45); c.clip(); el(c,296,168,50,50); c.rectangle(240,100,140,140); c.set_fill_rule(1); fl(c,s2,.2); c.set_fill_rule(0); c.restore()
        path(c,'M263 174Q260 130 308 128Q356 130 353 174Q344 146 308 146Q272 146 263 174Z'); fl(c,'#CDD1DA',1,'#9AA0AE')
    for q in d['cheek']: el(c,q[0],q[1],6.5,4.5); fl(c,'#F0886F',.38+.3*p['tense'])
    # eyes
    for i,(ex,ey) in enumerate(d['eyes']):
        rx,ry=d['er'][0]*p['wide'],d['er'][1]*p['wide']; b=max(p['blink'],0)
        _l=p['lid'][i] if isinstance(p['lid'],(tuple,list)) else p['lid']
        if b>.7 or _l>.9: c.move_to(ex-rx*.8,ey+2); c.curve_to(ex-4,ey+6,ex+4,ey+6,ex+rx*.8,ey+2); st(c,'#2A1A14',3); continue
        c.save(); el(c,ex,ey,rx,ry); c.clip_preserve(); fl(c,'#FFFFFF' if not p.get('red') else '#FFAE9E')
        if p.get('red'):
            for q in(-1,1):
                for j in(-2,-1,0,1,2): c.move_to(ex+q*rx,ey+j*5); c.curve_to(ex+q*rx*.8,ey+j*5+2,ex+q*rx*.7,ey+j*4-2,ex+q*rx*.42,ey+j*3.4); st(c,'#D92B1F',1.5,.95)
        pr=d['pr']*(1 if p['wide']<1.12 else .72); px,py=ex+(2 if i==0 else -2)+p['look'][0]*5,ey+2+p['look'][1]*5
        if p['star']>0:
            c.new_path()
            for k in range(10):
                a=-math.pi/2+k*math.pi/5+.15*math.sin(t*5); r=(pr*1.45 if k%2==0 else pr*.65)*p['star']; c.line_to(px+math.cos(a)*r,py+math.sin(a)*r)
            c.close_path(); fl(c,'#F5B51E',1,'#B97E0B',1)
        else: el(c,px,py,pr,pr); fl(c,d['iris']); el(c,px,py,pr*.55,pr*.55); fl(c,'#0F0A08'); el(c,px+3,py-4,pr*.36,pr*.36); fl(c,'#FFFFFF')
        LD=p['lid'][i] if isinstance(p['lid'],(tuple,list)) else p['lid']
        if LD>0: c.rectangle(ex-rx-2,ey-ry-2,2*rx+4,2*ry*LD+2); fl(c,sk); c.move_to(ex-rx,ey-ry+2*ry*LD); c.line_to(ex+rx,ey-ry+2*ry*LD); st(c,s2,2)
        c.restore(); el(c,ex,ey,rx,ry); st(c,'#5A3A2A',1.3,.55)
    if n=='manager':
        for ex,ey in d['eyes']: el(c,ex,ey,15.5,15.5); st(c,'#D49A2A',3)
        c.move_to(307,176); c.line_to(309,176); st(c,'#D49A2A',3)
    for i,(ex,ey) in enumerate(d['eyes']):
        by=d['brow']-p['brow']*7; g=-1 if i==0 else 1; one=p['bang']
        if p.get('onebrow') and i==1: by-=8
        a=one*g*4; c.move_to(ex-11,by+(a if i==1 else -a)*(-1 if i==1 else 1)*1); c.line_to(ex+11,by+(-a if i==1 else a)*(-1 if i==1 else 1)*1)
        st(c,d['browc'],4)
    nx,ny={'lazy':(72,168),'waiter':(190,121),'manager':(308,192)}.get(n) or d['nose']; el(c,nx,ny,5,4.5); fl(c,s2,.75)
    mouth(c,n,p,t)
    if n=='waiter':
        dy=-2*p['mo']+(1.5*math.sin(t*17) if p['mouth']=='chew' else 0); path(c,f'M170 {135+dy}Q182 {123+dy} 190 {129+dy}Q198 {123+dy} 210 {135+dy}Q198 {134+dy} 190 {133+dy}Q182 {134+dy} 170 {135+dy}Z'); fl(c,'#4E2E19')
    if n=='lazy':
        path(c,'M27 146L20 116L36 122L34 92L54 108L64 78L78 104L98 84L100 110L122 104L114 126L118 146Q104 124 86 126Q60 124 27 146Z'); fl(c,'#1C1C24',1,'#08080C')
        path(c,'M64 78L78 104L74 128L60 126Z'); fl(c,'#22C3C0'); path(c,'M100 112L112 110M40 124L48 114'); st(c,'#3A3A48',2.4)
    if p.get('hat'): p['hat'](c)
    if p['sweat']>0:
        k=p['sweat']; yy=128+34*k; c.move_to(112,yy-9); c.curve_to(119,yy+2,117,yy+8,112,yy+8); c.curve_to(107,yy+8,105,yy+2,112,yy-9); fl(c,'#7FD3F2',.95,'#3C9CC4',1.2)
    if p['tears']>0:
        for (ex,ey),g in zip(d['eyes'],(-1,1)):
            for k in range(4):
                u=(t*1.5+k/4+(.12 if g>0 else 0))%1; el(c,ex+g*(4+14*u),ey+10+44*u,3.2,4.6); fl(c,'#7FD3F2',(1-u)*p['tears'],'#3C9CC4',.8)
def body(c,n):
    if 'bodyfn' in C[n]: C[n]['bodyfn'](c)
    elif n=='lazy':
        rr(c,44,196,56,90,16); fl(c,'#1FA5A5',1,'#0E6B6B'); path(c,'M61 196H83L78 286H66Z'); fl(c,'#FFFFFF'); path(c,'M61 197L66 286M83 197L78 286'); st(c,'#0E6B6B',1.6); path(c,'M56 196L64 214L68 196Z'); fl(c,'#0E6B6B'); path(c,'M88 196L80 214L76 196Z'); fl(c,'#0E6B6B'); rr(c,88,232,8,3,1); fl(c,'#0E6B6B')
    elif n=='waiter':
        rr(c,166,160,48,170,12); fl(c,'#8C2440',1,'#5E142A'); path(c,'M178 160H202L190 196Z'); fl(c,'#FFFFFF'); path(c,'M190 169L177 162V176ZM190 169L203 162V176Z'); fl(c,'#17171D')
        for y in (210,224,238,252): el(c,190,y,2.5,2.5); fl(c,'#F0C36A')
    else:
        rr(c,270,216,76,220,24); fl(c,'#2A4182',1,'#1B2A52'); path(c,'M294 216H322L308 256Z'); fl(c,'#FFF3D9'); path(c,'M294 217L308 257L322 217'); st(c,'#1B2A52',2); el(c,308,266,3,3); fl(c,'#F0C36A')
def char(c,n,x,y,s,p,t):
    c.save(); tf(c,n,x,y,s,p); body(c,n); nx,ny=C[n]['neck']; c.translate(nx,ny); c.rotate(p['tilt']); c.translate(-nx,-ny); head(c,n,p,t); c.restore()
def arm(c,n,x,y,s,p,side,hand,hold=None,bend=.25,t=0):
    d=C[n]; c.save(); tf(c,n,x,y,s,p); a,b=c.user_to_device(*d['sh'][side]); m=c.get_matrix(); c.restore(); a,b=c.device_to_user(a,b)
    hx_,hy_=hand; dx,dy=hx_-a,hy_-b; g=1 if side else -1; mx,my=(a+hx_)/2+g*abs(dy)*bend, (b+hy_)/2+abs(dx)*bend*.7
    w=d['aw']*s
    for col,ww in ((d['dark'],w+3*s),(d['sleeve'],w)):
        c.move_to(a,b); c.curve_to(lp(a,mx,.8),lp(b,my,.8),lp(hx_,mx,.6),lp(hy_,my,.6),hx_,hy_); st(c,col,ww)
    ang=math.atan2(hy_-my,hx_-mx); c.save(); c.translate(hx_,hy_); c.rotate(ang); c.scale(s,s)
    if hold=='fries':
        c.save(); c.rotate(-ang-math.pi/2)
        for i in range(6): c.save(); c.rotate(-.5+i*.2); rr(c,4,-2.6,27,5.2,1.5); fl(c,'#F6C445',1,'#C98A1B',1); c.restore()
        c.restore()
    if hold=='napkin':
        c.save(); c.rotate(-ang); path(c,'M-16 -20Q0 -28 16 -18Q22 0 14 20Q0 14 -14 22Q-22 0 -16 -20Z'); fl(c,'#FFFFFF',1,'#C9CEDA',1.4); c.restore()
    if hold=='point': rr(c,4,-3.6,18,7.2,3.6); fl(c,d['skin'],1,d['sk2'],1.4)
    if hold=='thumb': c.save(); c.rotate(-ang-math.pi/2); rr(c,3,-3.8,17,7.6,3.8); fl(c,d['skin'],1,d['sk2'],1.4); c.restore()
    el(c,3,0,9.5,9); fl(c,d['skin'],1,d['sk2'],1.5); c.restore()

def bgdraw(c):
    g=cairo.LinearGradient(0,-300,0,1300); g.add_color_stop_rgb(0,*hx('#F7C763')); g.add_color_stop_rgb(1,*hx('#FCE2A0')); c.set_source(g); c.paint()
    for x in range(-500,1700,90): c.rectangle(x,-400,45,1900); fl(c,'#FFFFFF',.07)
    c.rectangle(-600,1010,2400,500); fl(c,'#E9876B'); c.rectangle(-600,1000,2400,22); fl(c,'#C9654C')
    for x in range(-560,1800,190): rr(c,x,1050,150,300,10); st(c,'#D4735A',6)
    # window left
    rr(c,-90,150,500,640,26); fl(c,'#8A5534'); rr(c,-62,178,444,584,14); c.save(); c.clip_preserve(); fl(c,'#A9E0F2'); glow(c,60,300,420,'#FFF3B0',.95); el(c,60,300,64,64); fl(c,'#FFE27A')
    for x,y,r in ((250,330,46),(300,320,60),(352,338,44)): el(c,x,y,r,r*.62); fl(c,'#FFFFFF',.95)
    for x,h,cc in ((-70,250,'#7FB7A6'),(50,330,'#6CA593'),(180,220,'#7FB7A6'),(290,290,'#5F9685')): c.rectangle(x,762-h,118,h); fl(c,cc); [ (c.rectangle(x+18+i*34,762-h+26+j*52,16,24),fl(c,'#FCEBB0',.8)) for i in range(3) for j in range(int(h/52)-1)]
    el(c,120,800,340,90); fl(c,'#74B86A'); c.restore(); c.rectangle(150,178,20,584); fl(c,'#8A5534'); c.rectangle(-62,450,444,18); fl(c,'#8A5534'); rr(c,-120,780,560,34,10); fl(c,'#6E4126')
    # pictures
    for x,y,w,h,k in ((560,300,190,230,0),(820,240,230,180,1),(840,470,190,220,2),(1140,300,220,260,0),(-380,300,210,260,2)):
        rr(c,x+8,y+10,w,h,8); fl(c,'#C99A3E',.35); rr(c,x,y,w,h,8); fl(c,'#1E6F72'); rr(c,x+16,y+16,w-32,h-32,4); fl(c,'#FFF4DC'); X,Y=x+w/2,y+h/2
        if k==0: el(c,X,Y+14,46,46); fl(c,'#E4533C'); path(c,f'M{X} {Y-30}Q{X+20} {Y-66} {X+44} {Y-52}Q{X+26} {Y-28} {X} {Y-30}Z'); fl(c,'#4E9A4A')
        if k==1: el(c,X,Y+4,70,40); fl(c,'#F2B632'); el(c,X,Y+4,44,22); fl(c,'#FFF4DC')
        if k==2: c.move_to(X-34,Y-50); c.line_to(X+34,Y-50); c.line_to(X,Y+6); c.close_path(); fl(c,'#8C2440'); c.move_to(X,Y); c.line_to(X,Y+56); c.move_to(X-28,Y+58); c.line_to(X+28,Y+58); st(c,'#8C2440',7)
    c.save(); el(c,540,1250,900,260); c.restore(); c.new_path()
def lamp(c,x,t,ph):
    c.save(); c.translate(x,-420); c.rotate(.025*math.sin(t*1.4+ph)); c.move_to(0,0); c.line_to(0,520); st(c,'#4A3226',7); glow(c,0,600,260,'#FFF0B8',.55); path(c,'M-88 600Q-80 510 0 505Q80 510 88 600Z'); fl(c,'#1E8F8F',1,'#0E6B6B',5); el(c,0,602,34,20); fl(c,'#FFF6CF'); c.restore()
def chair(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-150,-470,300,640,70); fl(c,'#D9593F',1,'#A83E29',8); rr(c,-104,-420,208,330,46); fl(c,'#EF7F63'); el(c,0,-262,13,13); fl(c,'#A83E29'); c.restore()
TY=1270
def table(c):
    c.rectangle(-700,TY+14,2500,1200); fl(c,'#FFF6E6')
    for i in range(-8,20):
        for j in range(0,8):
            if (i+j)%2==0: c.rectangle(i*120-20,TY+70+j*120,120,120); fl(c,'#E9694E',.92)
    c.rectangle(-700,TY+60,2500,34); fl(c,'#7A2E1E',.18)
    rr(c,-700,TY-26,2500,92,20); fl(c,'#A9683C',1,'#74421F',6); c.rectangle(-700,TY-18,2500,16); fl(c,'#C98553')
FR=random.Random(5); FRI=[(FR.uniform(-92,92),FR.uniform(-.55,.55),FR.uniform(80,128),FR.choice(['#F6C445','#F9D163','#EFB52F'])) for _ in range(30)]
def plate(c,x,y,fries,t,bite=0,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); el(c,0,12,196,26); fl(c,'#5B3016',.35); el(c,0,0,190,32); fl(c,'#FFFFFF',1,'#C9CEDA',4); el(c,0,-4,150,20); fl(c,'#EEF1F6')
    for i,(fx,a,l,col) in enumerate(FRI[:fries]): c.save(); c.translate(66+fx*.72,-4); c.rotate(a); rr(c,-9,-l*(.7+.3*fries/30),18,l,5); fl(c,col,1,'#C98A1B',2.5); c.restore()
    c.translate(-78,0); rr(c,-74,-34,148,34,14); fl(c,'#D88A3C',1,'#9A5A1E',3.5); rr(c,-80,-58,160,26,10); fl(c,'#6B3A20',1,'#46240F',3); path(c,'M-84 -58Q-60 -40 -40 -58Q-18 -38 4 -58Q30 -40 48 -58Q66 -42 84 -58L84 -68L-84 -68Z'); fl(c,'#6FB64B'); path(c,'M-76 -70H76L52 -52L30 -70Z'); fl(c,'#F9C93A'); path(c,'M-78 -70Q-76 -140 0 -142Q76 -140 78 -70Z'); fl(c,'#E09A48',1,'#9A5A1E',3.5)
    for q,r in ((-40,-108),(-10,-122),(22,-112),(46,-94),(-22,-96)): el(c,q,r,6,3.6); fl(c,'#FFF0C9')
    c.restore()
def steam(c,x,y,t):
    for j in range(3):
        u=(t*.45+j/3)%1; c.move_to(x+(j-1)*50,y-u*150)
        c.curve_to(x+(j-1)*50+26,y-u*150-40,x+(j-1)*50-26,y-u*150-80,x+(j-1)*50,y-u*150-120); st(c,'#FFFFFF',12,.45*math.sin(math.pi*u))
