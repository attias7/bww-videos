// Frame-by-frame phone screen recorder: node record.js shots.json outdir
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const fs = require('fs');
const spec = JSON.parse(fs.readFileSync(process.argv[2])); const out = process.argv[3]; fs.mkdirSync(out, {recursive:true});
const ease = x => x<0?0:x>1?1:x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const only = process.argv[4] ? process.argv[4].split(',') : null;
(async () => {
  const b = await chromium.launch();
  for (const s of spec.shots) {
    if (only && !only.includes(s.id)) continue;
    const ctx = await b.newContext({viewport:{width:432,height:768}, deviceScaleFactor:2.5, isMobile:true, hasTouch:true});
    const p = await ctx.newPage();
    await p.goto(/^(https?|file):/.test(s.url) ? s.url : spec.base + s.url, {waitUntil:'networkidle', timeout:90000});
    await p.addStyleTag({content:`html{scroll-behavior:auto!important} *{caret-color:#222}
      [class*=chat i],[id*=chat i],[class*=widget i] iframe,[aria-label*=chat i],#sup,#sup-panel{display:none!important}`});
    for (const st of s.setup||[]) { await p.click(st.click); await p.waitForTimeout(700); }
    await p.waitForTimeout(1200);
    const resolveY = async (a) => {
      if (a.toSel) { const y = await p.locator(a.toSel).first().evaluate(e=>e.getBoundingClientRect().top + window.scrollY); return Math.max(0, y + (a.off||0)); }
      return a.to||0; };
    if (s.path) s._P = await Promise.all(s.path.map(async ([t, y]) => [t, typeof y === 'string' ? await resolveY({toSel: y.split('@')[0], off: +(y.split('@')[1]||-120)}) : y]));
    const acts = [];
    for (const a of s.acts||[]) { const c = {...a}; if (a.do==='scroll') c.Y = await resolveY(a); acts.push(c); }
    const dur = (s.t1 - s.t0) / spec.tempo, n = Math.round(dur * spec.fps);
    const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-framerate',String(spec.fps),'-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-vf','scale=1080:1920',`${out}/${s.id}.mp4`]);
    const clicked = new Set(), typed = {};
    for (let f = 0; f < n; f++) {
      const frac = f / Math.max(1, n-1), t = s.t0 + (f / spec.fps) * spec.tempo;
      if (s.path) {   // [[voiceTime, y], ...] eased between keyframes; y may be a selector string
        const P = s._P; let y = P[0][1];
        for (let k = 0; k + 1 < P.length; k++) if (t >= P[k][0] && t <= P[k+1][0]) { const u = ease((t - P[k][0]) / Math.max(1e-6, P[k+1][0] - P[k][0])); y = P[k][1] + (P[k+1][1] - P[k][1]) * u; }
        if (t > P[P.length-1][0]) y = P[P.length-1][1];
        await p.evaluate(y => window.scrollTo(0, y), y);
        await p.waitForTimeout(s.settle || 0);
      }
      for (const [i,a] of acts.entries()) {
        if (a.do==='scroll') {
          let y = a.Y;
          if ('from' in a) { const k = ease(((frac) - (a.a||0)) / ((a.b??1) - (a.a||0))); y = a.from + (a.Y - a.from) * k; }
          if (a.drift) y += a.drift * frac;
          await p.evaluate(y => window.scrollTo(0, y), y);
        } else if (a.do==='type') {
          const k = Math.max(0, Math.min(1, (t - a.at) / (a.until - a.at))); const m = Math.round(k * a.text.length);
          if (typed[i] !== m) { await p.locator(a.sel).first().fill(a.text.slice(0, m)); typed[i] = m; if (m>0 && m<a.text.length) await p.locator(a.sel).first().evaluate(e=>e.focus({preventScroll:true})); }
        } else if (a.do==='click' && t >= a.at && !clicked.has(i)) {
          clicked.add(i); const y0 = await p.evaluate(()=>window.scrollY); await p.locator(a.sel).first().click({force:true}); await p.evaluate(y=>window.scrollTo(0,y), y0);
        }
      }
      const buf = await p.screenshot({type:'jpeg', quality:92});
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
    console.log(s.id, n, 'frames'); await ctx.close();
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
