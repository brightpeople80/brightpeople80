"""Writes audio/captions.js (short caption phrases) from audio/timeline.json.
Christmas version (12 Dec 2026), Joanna voice. Run from the project root: python3 tools/build_captions.py"""
import json
TL = {l['id']: l for l in json.load(open('audio/timeline.json'))}
# (line id, first word, last word, display text). l12 ("Tap the link in bio.") is shown as the end-card button instead.
P = [('l1', 0, 4, 'Everyone at Christmas dinner said,'), ('l1', 5, 8, '“You should sell this.”'), ('l2', 0, 4, 'Would they pay for it?'),
     ('l3', 0, 3, 'The price didn’t work.'), ('l4', 0, 3, 'But two guests asked,'), ('l4', 4, 7, '“Could you teach us?”'),
     ('l5', 0, 5, 'So instead of waiting for January,'), ('l5', 6, 9, 'Maya set a test:'), ('l5', 10, 12, 'eight paid bookings'), ('l5', 13, 15, 'for one workshop.'),
     ('l6', 0, 4, 'The Life You Keep Planning'), ('l6', 5, 11, 'shows you how to test an idea,'), ('l6', 12, 15, 'move one project forward'),
     ('l6', 16, 18, 'over 30 days,'), ('l6', 19, 23, 'and learn as you go.'),
     ('l7', 0, 4, 'This Christmas, test one idea.'),
     ('l8', 0, 6, 'The Kindle edition is £3.99'), ('l8', 7, 9, 'to pre-order now.'),
     ('l9', 0, 3, 'The paperback, £9.99,'), ('l9', 4, 6, 'is coming soon.'),
     ('l10', 0, 8, 'Out 23 January 2027.'),
     ('l11', 0, 2, 'On the website,'), ('l11', 3, 7, 'take the free self-reflection quiz'), ('l11', 8, 15, 'to find the pattern that keeps you stuck.')]
out = []
for lid, a, b, text in P:
    l = TL[lid]; w = l['words']
    assert b < len(w), (lid, b, len(w))
    s = w[a]['t']; end = w[b + 1]['t'] if b + 1 < len(w) else l['start'] + l['dur'] + .35
    out.append({'text': text, 's': round(s - .05, 3), 'e': round(end, 3)})
for i in range(len(out) - 1): out[i]['e'] = round(min(out[i]['e'], out[i + 1]['s'] - .02), 3)
open('audio/captions.js', 'w').write('window.CAPS_DATA = ' + json.dumps(out, ensure_ascii=False, indent=1) + ';\n')
print(len(out), 'captions')
