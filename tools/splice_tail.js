// Re-renders only the part of a finished video where a given element is visible
// (e.g. the end card), then splices it onto the original, keeping the original audio.
// node tools/splice_tail.js <page.html> <query> <original.mp4> <selector> [--swiftshader]
const { chromium } = require('playwright'); const { spawn, execFileSync } = require('child_process');
const path = require('path'); const fs = require('fs');
const [html, query, orig, sel] = process.argv.slice(2); const ss = process.argv.includes('--swiftshader');
const FPS = 30;
(async () => {
  const args = ['--allow-file-access-from-files'].concat(ss ? ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] : []);
  const probe = JSON.parse(execFileSync('ffprobe', ['-v', 'error', '-select_streams', 'v:0', '-count_packets', '-show_entries', 'stream=width,height,nb_read_packets', '-of', 'json', orig]));
  const { width: W, height: H, nb_read_packets } = probe.streams[0]; const N = +nb_read_packets;
  const b = await chromium.launch({ args }); const p = await b.newPage({ viewport: { width: W, height: H } });
  p.on('pageerror', e => console.log('page exception:', e.message));
  await p.goto('file://' + path.resolve(html) + query); await p.waitForFunction(() => window.READY); await p.evaluate(() => window.READY);
  const vis = () => p.evaluate(sel => { let e = document.querySelector(sel); if (!e) return false; const r = e.getBoundingClientRect(); if (r.width === 0) return false;
    let o = 1; for (let x = e; x && x.nodeType === 1; x = x.parentElement) { const cs = getComputedStyle(x); if (cs.display === 'none' || cs.visibility === 'hidden') return false; o *= +cs.opacity; } return o > 0.005; }, sel);
  let first = N - 1;
  for (let f = N - 1; f >= 0; f -= 3) { await p.evaluate(t => window.seek(t), f / FPS); if (await vis()) first = f; else break; }
  const S = process.env.START ? Math.round(+process.env.START * FPS) : Math.max(0, first - 6); console.log(`${sel} visible from ${(first / FPS).toFixed(2)}s; re-rendering frames ${S}-${N - 1}`);
  const dir = path.dirname(orig); const tail = path.join(dir, '_tail.mp4'); const still = path.join(dir, 'still-endcard-check.png');
  await p.evaluate(t => window.seek(t), (N - 10) / FPS); await p.screenshot({ path: still });
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', tail], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = S; f < N; f++) { await p.evaluate(t => window.seek(t), f / FPS); const buf = await p.screenshot({ type: 'jpeg', quality: 95 }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
  const out = path.join(dir, '_spliced.mp4');
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', orig, '-i', tail, '-filter_complex', `[0:v]trim=end_frame=${S},setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0[v]`,
    '-map', '[v]', '-map', '0:a?', '-c:a', 'copy', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-maxrate', '14M', '-bufsize', '28M', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]);
  fs.renameSync(out, orig); fs.unlinkSync(tail); console.log('updated', orig, 'check', still);
})();
