// Composites the Christmas overlay (overlay.html, transparent) onto the Storify video.
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const path = require('path');
const IN = process.argv[2], OUT = process.argv[3], FPS = 30;
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 720, height: 1280 } });
  await p.goto('file://' + path.join(__dirname, 'overlay.html')); await p.evaluate(() => window.READY);
  const D = await p.evaluate(() => window.DURATION);
  const ff = spawn('ffmpeg', ['-y','-loglevel','error','-i',IN,'-f','image2pipe','-framerate',String(FPS),'-c:v','png','-i','-',
    '-filter_complex','[0:v]fps=30,scale=1080:1920:flags=lanczos[b];[1:v]scale=1080:1920[o];[b][o]overlay=0:0:shortest=1[v]',
    '-map','[v]','-map','0:a','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT], { stdio: ['pipe','inherit','inherit'] });
  const N = Math.round(D * FPS);
  for (let f = 0; f < N; f++) { await p.evaluate(t => window.seek(t), f / FPS);
    const buf = await p.screenshot({ type: 'png', omitBackground: true });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('wrote', OUT);
})();
