"""Free word timings when the voice tool gives none: python3 align.py voice16k.wav -> words.json (needs: pip install pocketsphinx; 16 kHz mono wav; script.json here)"""
import json,re,sys,wave
from pocketsphinx import Decoder,get_model_path
L=json.load(open('script.json'))['lines']; toks=[w for s in L for w in s.split()]; norm=[re.sub(r"[^a-z']","",w.lower()) for w in toks]
d=Decoder(lm=None,loglevel='FATAL',beam=1e-80,wbeam=1e-60,pbeam=1e-80)
EXTRA={'fuck':'F AH K','fucking':'F AH K IH NG','shit':'SH IH T','meerkat':'M IH R K AE T'}
for w in set(norm):
    if d.lookup_word(w) is None:
        if w not in EXTRA: raise SystemExit('add a pronunciation for: '+w)
        d.add_word(w,EXTRA[w],True)
w=wave.open(sys.argv[1]); data=w.readframes(w.getnframes())
d.set_align_text(' '.join(norm)); d.start_utt(); d.process_raw(data,full_utt=True); d.end_utt()
r=[(re.sub(r'\(\d+\)','',s.word),s.start_frame/100,(s.end_frame+1)/100) for s in d.seg() if not s.word.startswith(('<','[','+'))]
if [x[0] for x in r]!=norm: raise SystemExit(f'alignment mismatch {len(r)} vs {len(norm)}')
json.dump([dict(text=t,type='word',start=a,end=b) for t,(_,a,b) in zip(toks,r)],open('words.json','w')); print('aligned',len(r))
