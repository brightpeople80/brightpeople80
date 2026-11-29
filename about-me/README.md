# About me (feed post, 1080×1350)

- **Photo:** Belinda's real photo (`belinda-original.jpg`), background removed with rembg BiRefNet-portrait (local, non-generative: no face or body changes). No AI label needed for the photo itself.
- **Layout:** editorial "about me." page inspired by the structure of `layout-reference.jpg` (another creator's page; none of its text, name or branding is used). Brand colours: cream #f4eddc, navy #091d35, gold #b8902a. Fonts: Source Serif 4 + Montserrat.
- **Text:** Belinda's first-person bio from `../instagram-videos/AUTHOR-BIO.md`, word for word (checked by script), nothing added.
- **Build:** `node render.js` → `about-me-4x5.png`, saved as `about-me-4x5.jpg`.
- Hands: colour-corrected (warmth and chroma matched to the face, ashy highlights reduced), Lab adjustment on hand skin only; original kept as seated-34-before-hands.png.
- Layout: arch aligned to the text block (arch top = top of 'about', arch bottom = last text line, measured by script).
