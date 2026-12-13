"""Chapter 1 v2 script: one Joanna take (sped 1.05x) + Maya end lines. Writes voice-joanna-v2/timeline.json and captions.js."""
import json, shutil
WS = "Don't 0|spend .32|another .64|Sunday 1.12|planning 1.68|a 2.04|life 2.16|you 2.48|won't 2.72|start 2.96|on 3.32|Monday. 3.44|At 4.48|nine 4.72|forty-three 4.96|on 5.6|Sunday 5.84|evening, 6.24|Maya 6.88|is 7.28|convinced 7.44|she 8.16|has 8.32|found 8.48|the 8.76|idea 8.88|that 9.36|could 9.56|change 9.84|her 10.08|life. 10.24|Three 11.16|ways 11.36|of 11.64|running 11.76|it. 12.12|Fifteen 12.64|saved 13.2|articles. 13.6|Four 14.68|logos. 14.88|Not 15.96|one 16.32|customer. 16.64|Then 17.84|Monday 18.24|arrives. 18.56|By 19.48|Thursday, 19.68|she's 20.32|reading 20.6|about 20.8|a 21.08|completely 21.24|different 21.84|way 22.24|to 22.48|earn 22.64|money. 22.8|\"I 23.6|always 23.84|do 24.32|this.\" 24.48|\"Maybe 25.2|I'm 25.44|just 25.6|not 25.76|disciplined.\" 26.04|Neither 27.12|of 27.44|those 27.6|explains 27.92|anything. 28.84|Planning 29.76|gives 30.08|you 30.32|direction. 30.72|Only 31.6|action 31.84|gives 32.4|you 32.6|information. 32.72|So 34|this 34.16|Christmas, 34.32|don't 35.12|draw 35.36|another 35.68|logo. 36.08|Price 37.16|one 37.52|ingredient. 38|Ask 38.72|one 39.2|customer. 39.44|Five 40.4|minutes. 40.72|Two 41.68|months 41.84|later, 42.28|Maya 42.72|is 43.04|standing 43.2|in 43.64|a 43.76|hired 43.88|kitchen 44.24|in 44.72|front 44.88|of 45.12|nine 45.36|strangers. 45.68|The 46.84|Life 46.96|You 47.36|Keep 47.52|Planning. 48"
AT, SP = 0.3, 1.05
W = [(w.rsplit(' ',1)[0], round(AT + float(w.rsplit(' ',1)[1]) / SP, 3)) for w in WS.split('|')]
TL = [{"id":"l1","text":" ".join(w for w,_ in W),"start":AT,"dur":46.17,"words":[{"w":w,"t":t} for w,t in W]}]
M = {x['id']:x for x in json.load(open('../../trailer3/audio/voice-joanna-xmas/timeline.json'))}
for n,(mid,at) in enumerate([("l8",46.75),("l9",50.38),("l10",53.3),("l11",56.9),("l12",62.35)], 2):
    m = M[mid]; shutil.copy(f'../../trailer3/audio/voice-joanna-xmas/{mid}.wav', f'voice-joanna-v2/l{n}.wav')
    TL.append({"id":f"l{n}","text":m['text'],"start":at,"dur":m['dur'],"words":[{"w":w['w'],"t":round(at+w['t']-m['start'],3)} for w in m['words']]})
json.dump(TL, open('voice-joanna-v2/timeline.json','w'), indent=1)
# captions: break after these word indexes (exclusive) for l1; l2..l5 by phrase; l6 (tap) is the button
def auto(ws):
    out, n = [], 0
    for i, w in enumerate(ws):
        n += 1; e = w['w'].rstrip('"')
        if e.endswith('.') or (e.endswith(',') and n >= 4) or n >= 8: out.append(i + 1); n = 0
    return out
BR = {"l1":auto(TL[0]['words']),
      "l2":[4,10],"l3":[4,8],"l4":[],"l5":[3,8,12],"l6":[]}
FIX = [("nine forty-three","9:43"),("three pounds ninety-nine","£3.99"),("nine ninety-nine","£9.99"),
       ("It's out on the twenty-third of January, twenty twenty-seven.","Out 23 January 2027."),("'","’"),('"','“')]
caps = []
for L in TL:
    if L['id'] == 'l6': continue
    ws = L['words']; prev = 0
    for b in BR[L['id']] + [len(ws)]:
        b = min(b, len(ws)); ch = ws[prev:b]
        if not ch: continue
        end = ws[b]['t'] - .02 if b < len(ws) else L['start'] + L['dur'] + .1
        txt = " ".join(w['w'] for w in ch)
        for a, r in FIX: txt = txt.replace(a, r)
        txt = txt.replace('“I', '“I').replace('this.“', 'this.”').replace('disciplined.“', 'disciplined.”')
        caps.append({"text": txt, "s": round(ch[0]['t'] - .05, 3), "e": round(end, 3)}); prev = b
open('captions.js','w').write('window.CAPS_DATA = ' + json.dumps(caps, indent=1, ensure_ascii=False) + ';\n')
for c in caps: print(c['s'], c['text'])
