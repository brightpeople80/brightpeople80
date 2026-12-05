# "What's my niche?" faceless Reel (21 s, 1080×1920, silent)

**Idea (Belinda's):** her real photo with the ideas from the book floating over her head as icons, set to the trending sound "Original audio" by @farinafraatz (same sound as @ruby_and_frank_studio, 947,870 plays, and @nazminsdailybook, 48,346 plays, 868 saves, 476 shares).

**Assets:** signature pointing image (AI-generated pose and outfit from her prompt, with her REAL face from the official author portrait put back by `author-photo/face_swap_real.py`; switch on Instagram's AI label); icons drawn as vector graphics; real cover. Ideas named on the icons come from the book's introduction (notebook, business, course, a plan for more freedom, saved screenshots) plus "new idea" and "new Monday".

**Timeline:** 0–3.4 s "WHAT'S MY NICHE?" · 3.4–8 s seven ideas pop up around her head · 8–11 s "I hated being boxed in." · 11–14.4 s "Then I noticed I wasn't finishing any of it." (ideas fall away, one stays) · 14.4–17.6 s "How you do anything is how you do everything." · 17.6–21 s cover, "OUT 23 JANUARY 2027", "Comment PLAN".

**Sound:** none in the file. Add it on the phone: open the reference Reel → Use Audio → upload this video. Credit "Audio by @farinafraatz" in the caption.

**QA:** text between 220 and 1429 px (inside the safe zone); end-card button bottom 1429 px.

## Draft caption (for approval)
Someone asked me what my niche was.

Business ideas, online courses, new notebooks, a folder full of saved screenshots… I had a plan for everything.

The problem was never too many ideas. It was finishing none of them.

How you do anything is how you do everything.

Out 23 January 2027.
Comment PLAN and I'll send you the link.

Audio by @farinafraatz

#overthinking #booksuk #thelifeyoukeepplanning

Build: `node render.js` → frames → ffmpeg (see git history).

## v2: 3D "idea storm" (30 Nov), look B, 30 s
Files: `storm-silent-9x16.mp4` (post this with Use Audio), `storm-PREVIEW-with-song.mp4` (preview only, song from author's screen recording; do not post), QA sheet `storm-qa.jpg`.
Acceptance check (12 criteria):
1 motion every beat: PASS (longest still 0.43 s) · 2 on-beat: built on a 0.585 s grid (103 BPM); final alignment depends on where the sound starts in Instagram: author to check by ear · 3 depth: PASS (arch, author, cards switching in front/behind) · 4/11 first frame: PASS (face, question and cards at frame 0) · 5 real face: PASS (signature image) · 6 text: safe zone PASS (lowest 1320 px); word count: 3 lines exceed 6 words (her approved story lines and the share line) · 7 brand/facts: PASS · 8 Museum-level: author to judge; lip-sync still to add · 9 length 30 s: PASS · 10 format: PASS · 12 one share CTA: PASS.

### v2.1 (30 Nov): "What's my niche?" stays as a header throughout; no bounce on her photo (only a slow push-in); cards truly pass in front of and behind her; overlaps fixed. CTA changed to the share line. Caption draft with "niche" for search:
What's my niche? I used to hate that question. / Business ideas, online courses, new notebooks, a folder full of saved screenshots… I never had a niche problem. I had a finishing problem. / How you do anything is how you do everything. / That's what my book is about. The Life You Keep Planning, out 23 January 2027. / Send this to the friend with a new business idea every week. / Audio by @farinafraatz / #niche #multipassionate #overthinking #booksuk #thelifeyoukeepplanning

## v3 (30 Nov): official portrait, hips-up, camera framings
Files: `storm2-silent-9x16.mp4` (post with Use Audio), `storm2-PREVIEW-with-song.mp4` (preview only), `storm2-qa.jpg`.
Changes: photo = official author portrait (background removed, real face, no AI face); larger, face in the upper half; camera framings cut on beats (medium 0 s, wide 2.3 s, close-up 8.2 s, wide 12.1 s, medium 15.2 s, close 19.2 s); persistent "What's my niche?" header; no bounce; cards pass in front/behind; share CTA.
QA: format PASS · safe zone PASS (lowest 1384 px) · loudness PASS · longest still 0.43 s PASS · face vs official (normalised crops) cheek 0.0%, jaw +0.5%, length 0.0% PASS · framings 6 PASS.
Still open: real hand/body movement and lip-sync (criterion 14) need ElevenLabs paid plan (still free) or HeyGen after 26 Dec; beat alignment to be checked by ear.

## v3.1 (30 Nov): beat-snapped with HyperFrames beat detection
Beats: `hyperframes beats` on the author's recording → 100.9 BPM, beat every 0.59 s, first beat 0.49 s (`ref/beats.json`). Every designed event moved onto the beat grid and the render time-warped so design beats land on measured beats (`WARP=ref/beats.json`).
Files: `storm3-silent-9x16.mp4` (post with Use Audio; set the sound to start at its beginning), `storm3-PREVIEW-with-song.mp4`, `storm3-qa.jpg`.
QA: all automatic checks PASS (safe zone 1384 px, longest still 0.47 s). Beat check: shatter and book reveal within 15 ms of the beat; camera moves start on the beat and peak ~0.12 s later (0.3 s ease).
