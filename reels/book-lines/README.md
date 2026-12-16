# Book-line text Reels (15 Dec 2026)
Format copied from @i.m_an_overthinker (~41k views per reel, see instagram-videos/research/SWIPE-2026-12-15-text-reels.md):
one line in quotes, 10 s, faceless, no voice. Lines are verbatim from the ARC manuscript (Google Doc 1ot_dc2jOw92fMHAWh0v2HVqI7jYAynf3RSNgLhRaZw8).
Silent on purpose: add a trending sound in the Instagram app.
Build: node render.js <framesdir> "<line>" "<gold words>" "Chapter N" then ffmpeg -framerate 30.

| # | Line (verbatim) | Chapter |
|---|---|---|
| 1 | It’s full of potential because reality hasn’t touched it. | 3 |
| 2 | This book is for the person who is always almost ready. | Introduction |
| 3 | But effort and progress aren’t the same thing. | 2 |
| 4 | Forty minutes later the list is prettier and nothing has changed. | 4 |
| 5 | The action is technically simple and emotionally heavy. | 5 |
| 6 | Consistency is the ability to come back. | 6 |
| 7 | You’re not trying to become someone who never changes direction. You’re trying to become someone who knows why. | 7 |
Spare: A missed day is information, not failure. (Ch 8)

All 7 checked 15 Dec: 10.0 s, 1080x1920; content y 418-1347, x max 841 (safe zone pass); cover sits beside the title. qa_check.py stops on silent audio (expected).

## 02b (16 Dec): Reel 2 with B's AI clip
B's 5.2 s AI clip (saved-for-later folder overflowing) as the background: clear for 1 s, then darkened under the quote; last frame held with slow zoom to 10 s. Clip sound removed. AI label ON.

## 02c (16 Dec): 02b plus Joanna voiceover
ElevenLabs Joanna (eleven_v4, 53 credits). Voice starts at 1.5 s; each word appears as she says it (`times` param). AI label ON.

## 16 Dec rewrite: problem-first hooks
Reels 2–7 open with a 1.8 s hook card (HOOK env var in render.js / render-over.js), then the book line. Hooks scored 78–95 on hookscore.py (old covers 28–50). Covers 2–7 and caption first lines rewritten to match.
