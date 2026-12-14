// Composites overlay2.html (hook card, snow, lights, end card) over her trimmed video and muxes tmp/soundtrack2.wav.
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const path = require('path');
const OUT = process.argv[2] || 'out/recut-christmas-21s-onscreen-9x16.mp4', FPS = 30;
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'overlay2.html')); await p.evaluate(() => window.READY);
  const D = await p.evaluate(() => window.DURATION), N = +process.env.NF || Math.round(D * FPS);
  const ff = spawn('ffmpeg', ['-y','-loglevel','warning','-i','tmp/middle2.mov','-f','image2pipe','-framerate',String(FPS),'-c:v','png','-i','-','-i','tmp/soundtrack2.wav',
    '-f','lavfi','-i',`color=c=0x0A223C:s=1080x1920:r=30:d=${(N/FPS).toFixed(3)}`,
    '-filter_complex',`[0:v]setpts=PTS-STARTPTS,scale=w='trunc(1080*(1+between(t\,0\,4.0)*(0.08+0.06*t/4.0)+between(t\,8.48\,11.70)*(0.08+0.06*(t-8.48)/3.22))/2)*2':h='trunc(1920*(1+between(t\,0\,4.0)*(0.08+0.06*t/4.0)+between(t\,8.48\,11.70)*(0.08+0.06*(t-8.48)/3.22))/2)*2':eval=frame,crop=1080:1920:(iw-1080)/2:(ih-1920)*0.75[m];[3:v][m]overlay=0:0:eof_action=pass[b];[b][1:v]overlay=0:0[v]`,
    '-map','[v]','-map','2:a','-af','apad','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',(N/FPS).toFixed(3),OUT], { stdio: ['pipe','inherit','inherit'] });
  for (let f = 0; f < N; f++) { await p.evaluate(t => window.seek(t), f / FPS);
    const buf = await p.screenshot({ type: 'png', omitBackground: true });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('wrote', OUT);
})();
