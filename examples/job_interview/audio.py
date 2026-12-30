import sys; sys.path[:0]=["../../scripts","."]
from soundkit import *
W=wa
# lazy, wobbly groove for the waiting room; brighter when it gets worse; silent on the awkward beats
lazy=[(220,261.6,329.6),(174.6,220,261.6),(146.8,174.6,220),(164.8,207.7,246.9)]
tune([(0,T[3][0]-.05),(T[3][1]+.2,W(4,'No')),(T[5][0]+.25,W(6,'so')-.1)],bpm=96,chords=lazy,mel=(2,1,0,1,2,0,1,0))
tune([(T[8][0],T[10][1]),(T[12][0],T[13][0]),(W(15,'shake'),T[17][1])],bpm=132,chords=lazy)
def dream(a,b):
    x=tt(b-a); e=np.minimum(1,x/.6)*np.minimum(1,(b-a-x)/.4)
    for f in(110,164.8,220,277.2): add(M,a,np.sin(2*np.pi*f*x+2.2*np.sin(2*np.pi*.35*x+f))*e,.06)
dream(0,T[2][0]+.3)
def boing(): x=tt(.5); return np.sin(2*np.pi*(180*x+ (60/ (2*np.pi*7))*np.sin(2*np.pi*7*x)*3))*np.exp(-x*6)
def tick(): x=tt(.04); return np.sin(2*np.pi*2100*x)*np.exp(-x*120)
def squeak(): return sweep(1500,2600,.13,10)
def hb(): return np.concatenate([thud(),thud()*.7])[:int(.6*SR)]
def drone(a,b): x=tt(b-a); add(M,a,(np.sin(2*np.pi*55*x)+.6*np.sin(2*np.pi*58.3*x)+.4*np.sin(2*np.pi*82.4*x))*np.minimum(1,x/.3)*np.minimum(1,(b-a-x)/.1),.22)
add(X,W(0,'trying'),pop(),.5); add(X,T[1][0]+.35,sweep(500,220,.3,5),.3); add(X,T[1][0]+.8,sweep(420,190,.3,5),.3)
add(X,T[2][0],whoosh(.45),.5); add(X,T[2][0]+.45,ding(),.5); y=W(2,'or')
for j in range(18): add(X,y+j*.055,tick(),.5)
add(X,W(3,'Shit'),thud(),1); add(X,W(3,'Shit'),sweep(900,150,.35,4),.45); add(X,W(3,'normal'),ding(),.35)
add(X,T[4][0],sweep(300,620,.2,6),.5); add(X,W(4,'too'),sweep(420,1250,.28,5),.6); add(X,W(4,'straight',1)+.25,cricket(),.12)
add(X,W(5,'fucking'),pop(),.9); add(X,W(5,'fucking')+.12,pop(),.8)
for j in range(4): add(X,W(5,'meerkat')+.1+j*.23,squeak(),.22)
add(X,W(6,'opens')-.1,scrape(.5),.4); add(X,W(6,'opens')+.2,ding(),.35); add(X,W(6,'so')-.05,whoosh(.3),.5)
l=W(7,'brain'); add(X,l,pop(),1); add(X,l+.05,boing(),.35)
for j in range(8): add(X,l+.55+j*.17,pluck(520+(j%2)*140,.12),.25)
em=W(7,'Completely'); x=tt(1.9); add(X,em,lpf(nz(1.9),40)*(1+np.sin(2*np.pi*.8*x))*np.sin(np.pi*x/1.9),.9); add(X,T[7][1]+.1,cricket(),.14)
for w in('name','age','job'): add(X,W(8,w),thud(),.6); add(X,W(8,w),honk(150),.25)
add(X,W(8,'fuck,'),sweep(900,200,.3,5),.5)
for w,f in(('Is',523),('A',659),('Are',784)): add(X,W(9,w)-.03,whoosh(.25),.6); add(X,W(9,w),pluck(f,.5),.5); add(X,W(9,w)+.09,pluck(f*1.26,.5),.4)
add(X,T[10][0],pluck(220,.6),.4); add(X,T[10][0]+.25,pluck(233,.6),.4)
for t in(W(10,'but')+.15,W(10,'everything')+.2,W(10,'just')): add(X,t,pop(),.8)
add(X,W(10,'fake'),ding(),.6); add(X,W(10,'fake'),pop(),.8)
add(X,T[13][1]+.15,cricket(),.16); add(X,T[13][1]+.6,cricket(),.16)
drone(T[14][0],T[14][1]+.35); f=W(14,'Fuck'); add(X,f,thud(),1.1); 
for t in(f+.7,f+1.35,W(14,'absolutely'),W(14,'absolutely')+.6): add(X,t,hb(),.55)
add(X,W(15,'stands'),scrape(.4),.55); add(X,W(15,'puts'),whoosh(.25),.5); add(X,W(15,'shake'),thud(),.6)
t=W(15,'shake')+.2; k=0
while t<END-.4:
    sp=13 if t<T[16][0] else 17 if t<T[17][0] else 21; add(X,t,squeak()[::-1] if k%2 else squeak(),.10 if t<T[17][1] else .16); t+=math.pi/sp; k+=1
for q in range(3): add(X,W(17,'because')+.5+q,sweep(300,700,.5,3),.14)
sad_trombone(T[17][1]+.75)
finish(out='mix_full.wav')
finish(out='mix_bleep.wav',bleep=('fuck','shit'))
