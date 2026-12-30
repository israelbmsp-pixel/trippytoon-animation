"""Timing for one episode. Reads two files from the current folder:
script.json : {"lines":["..."], "pause":[extra seconds of silence after each line], "yellow":["words","to","highlight"], "lead":0.08, "hold":2.35}
words.json  : [{"text","start","end"}, ...] exact word timings of the voice-over (optional; estimated when missing)
Gives: T[i]=(start, speech end, scene end), WORDS[i]=[(word,start,end)], CH=caption chunks, OFF/CUT for the voice edit, END, wa(line, word, nth)."""
import json, os
_s=json.load(open('script.json')); L=_s['lines']; EX=_s.get('pause') or [.2]*len(L); EX=(EX+[.2]*len(L))[:len(L)]
Y=set(_s.get('yellow',[])); LEAD=_s.get('lead',.08); HOLD=_s.get('hold',2.35)
def _w(w): return max(2,len(w.strip('.,:?!')))+(2.2 if w[-1] in '.,:?!' else 0)+1.2
HAS_VOICE=os.path.exists('words.json')
if HAS_VOICE:
    _r=[w for w in json.load(open('words.json')) if w.get('type','word')=='word']; RAW=[(w['start'],w['end']) for w in _r]
    n=sum(len(s.split()) for s in L)
    if n!=len(RAW): raise SystemExit(f'script has {n} words but the voice has {len(RAW)}: make script.json match what was spoken')
else:
    RAW=[]; t=0
    for s in L:
        for w in s.split(): d=.0465*_w(w); RAW.append((t,t+d)); t+=d
        t+=.3
WORDS=[];T=[];OFF=[];CUT=[];_p=0;_o=LEAD
for i,s in enumerate(L):
    ws=s.split(); WORDS.append([(w,RAW[_p+k][0]+_o,RAW[_p+k][1]+_o) for k,w in enumerate(ws)]); _p+=len(ws); OFF.append(_o); _o+=EX[i]
    CUT.append((RAW[_p-1][1]+RAW[_p][0])/2 if _p<len(RAW) else 9999)
for i,r in enumerate(WORDS): T.append((r[0][1],r[-1][2],WORDS[i+1][0][1] if i<len(L)-1 else r[-1][2]+HOLD))
END=round(T[-1][2],2)
CH=[]
for i,row in enumerate(WORDS):
    cur=[]
    for k,w in enumerate(row):
        if cur and sum(len(q[0]) for q in cur)+len(w[0])>17: CH.append([i,cur,cur[0][1],cur[-1][2]]); cur=[]
        cur.append(w)
        if len(cur)==3 or w[0][-1] in '.,:?!' or k==len(row)-1 or sum(len(q[0]) for q in cur)>13: CH.append([i,cur,cur[0][1],cur[-1][2]]); cur=[]
for a,b in zip(CH,CH[1:]): a[3]=b[2] if b[0]==a[0] else min(b[2],a[3]+.45)
CH[-1][3]+=.6
def wa(i,word,n=0): return [q for q in WORDS[i] if q[0].startswith(word)][n][1]
