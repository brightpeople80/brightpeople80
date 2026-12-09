# The Imagined Self: visual preview (Option C), 9 Dec 2026, 34 s, 1080x1920

- Narration: Belinda's approved script, shown as on-screen subtitles (no voice yet).
- Picture: real-time 3D (Three.js), rendered frame by frame.
  - Imagined: a launch-night event. Her own photo (author-new.png, cut out with person segmentation, pixels unchanged) seated at a signing table with the real book covers, gold bokeh, camera flashes and confetti.
  - The cut: the dream overexposes to white, then black.
  - Reality: a desk lamp clicks on at 11:47 pm on a real desk. A laptop with "Chapter One", a sentence typed, deleted and retyped, crumpled paper rolling in.
  - Distance: the laptop screen shows the launch night, and the camera pulls back across the dark room.
  - Keep: "Day 1. Not perfect. But started." is typed and saved, and the lamp warms.
  - Close: the 3D book in a spotlight, then "Available from 23 January 2027" and "Pre-order on Amazon UK".
- Music: original score composed in code (music.py), no samples, free for commercial use.
- Files: scene.html, render.js, music.py, score.wav.
- QA notes:
  - The black beat at about 13 s is intentional (before the lamp clicks on).
  - The "safe zone" flag at 10.5 s is printed book covers in the scene, not overlay text.

## v2 (9 Dec): viewer dreams, not launch night
- `scene2.html`: three viewer dreams (shop sign flips to OPEN, finished book on a shelf, stepping into a spotlight), then the desk at 11:47 PM with "Untitled.docx", the typing and deleting, the dreams playing on the laptop, "Day 1. Not perfect. But started." with "✓ Saved", and a close of the real cover next to Belinda's unaltered photo.
- Render: `SCENE=scene2.html node render.js frames 0 870`, then `python3 music.py` (29 s), then a +3 dB limiter and mux.
- `imagined-self-v2-29s.mp4` (4.4 MB). Drive: 1myVKfVgx7JgcVbp4ThI_WtHPrGNYjPVs. No credits spent. Not published.
- QA: the black segment at 10.7–11.15 s is the intended cut to darkness. The safe-zone flag is the desk edge, not text.
