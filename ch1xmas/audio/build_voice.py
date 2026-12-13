"""Split Joanna's Chapter 1 recording into lines, add the Maya Christmas end lines, write timeline.json + captions.js."""
import json, shutil, soundfile as sf, numpy as np
W = [("Nine",0,.32),("forty-three,",.4,1.44),("Sunday",1.6,1.76),("evening.",1.84,2.72),("The",2.76,2.8),("idea",2.88,3.28),("that",3.36,3.44),("could",3.52,3.6),("change",3.68,3.92),("everything",4.16,4.8),("is",4.92,5.04),("finally",5.12,5.6),("on",5.68,5.76),("paper.",5.84,6.72),
("For",6.8,6.88),("two",6.96,7.2),("hours,",7.28,7.92),("the",8,8.08),("future",8.16,8.56),("feels",8.64,8.96),("possible.",9.24,10.08),("Then",10.24,10.4),("Monday",10.64,10.96),("arrives.",11.08,11.84),
("Work",11.96,12.08),("runs",12.16,12.4),("late.",12.48,13.2),("By",13.24,13.28),("Thursday,",13.44,14.16),("there's",14.2,14.32),("a",14.373,14.427),("newer",14.48,14.72),("idea.",14.92,15.6),
("Thinking",15.8,16),("explores",16.08,16.64),("what",16.76,16.88),("might",16.96,17.2),("happen.",17.28,18),("A",18.08,18.16),("well-chosen",18.24,18.8),("action",19.04,19.28),("helps",19.36,19.52),("reveal",19.6,20),("what",20.16,20.32),("actually",20.6,20.88),("happens.",20.92,21.84),
("Chapter",22,22.16),("one",22.32,22.64),("of",22.72,22.96),("The",23.12,23.2),("Life",23.28,23.52),("You",23.6,23.68),("Keep",23.76,23.92),("Planning.",24,24.72)]
cuts = [(0,14,0.4),(14,24,7.25),(24,33,12.4),(33,46,16.25),(46,54,22.7)]   # word range, start in video
a, sr = sf.read('voice-joanna/full.wav')
TL = []
for n,(i,j,at) in enumerate(cuts, 1):
    s0 = max(0, W[i][1]-.06); s1 = min(len(a)/sr, W[j-1][2]+.12)
    sf.write(f'voice-joanna/l{n}.wav', a[int(s0*sr):int(s1*sr)], sr)
    TL.append({"id":f"l{n}","text":" ".join(w for w,_,_ in W[i:j]),"start":at,"dur":round(s1-s0,3),
               "words":[{"w":w,"t":round(at+(st-s0),3)} for w,st,_ in W[i:j]]})
M = json.load(open('../../trailer3/audio/voice-joanna-xmas/timeline.json'))
src = {x['id']:x for x in M}
for n,(mid,at) in enumerate([("l7",26.2),("l8",29.1),("l9",32.8),("l10",35.8),("l11",39.6),("l12",45.2)], 6):
    m = src[mid]; shutil.copy(f'../../trailer3/audio/voice-joanna-xmas/{mid}.wav', f'voice-joanna/l{n}.wav')
    TL.append({"id":f"l{n}","text":m['text'],"start":at,"dur":m['dur'],"words":[{"w":w['w'],"t":round(at+w['t']-m['start'],3)} for w in m['words']]})
json.dump(TL, open('voice-joanna/timeline.json','w'), indent=1)
# captions: phrases split at sentence/comma breaks, max ~7 words; l11 (tap the link in bio) is the on-screen button
PH = {"l1":[4],"l2":[7],"l3":[3],"l4":[5],"l5":[],"l6":[],"l7":[4],"l8":[4],"l9":[],"l10":[3,8,12]}
caps = []
for L in TL:
    if L['id'] not in PH: continue
    ws = L['words']; prev = 0
    for b in PH[L['id']] + [len(ws)]:
        b = min(b, len(ws)); chunk = ws[prev:b]
        if not chunk: continue
        end = ws[b]['t']-.02 if b < len(ws) else L['start']+L['dur']+.15
        txt = " ".join(w['w'] for w in chunk).replace("Nine forty-three,","9:43,").replace("Chapter one","Chapter 1").replace("three pounds ninety-nine","£3.99").replace("nine ninety-nine","£9.99").replace("It's out on the twenty-third of January, twenty twenty-seven.","Out 23 January 2027.").replace("'","’")
        caps.append({"text":txt,"s":round(chunk[0]['t']-.05,3),"e":round(end,3)}); prev = b
open('captions.js','w').write('window.CAPS_DATA = '+json.dumps(caps, indent=1, ensure_ascii=False)+';\n')
for c in caps: print(c)
