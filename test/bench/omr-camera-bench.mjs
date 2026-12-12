// قياس قراءة أوراق الإجابة في ظروف تصوير واقعية (منظور، انحناء، تمويه، ظل، خلفية مزدحمة، رصاص خفيف).
// التشغيل: NODE_PATH=$(npm root -g) PG_MODULE=<مجلد فيه qrcode-generator> CFG='{"cands":true,"kinds":["personal:a4","unified:quarter"],"trials":12,"frame":[720,1280],"rot":10,"fill":0.6,"blur":1.4,"pencil":[0.12,0.35],"shade":0.3,"paper":175,"noise":14,"persp":0.6,"curl":1.5}' node test/bench/omr-camera-bench.mjs
// قياس واقعي: أوراق مرسومة من SVG المطبوع فعلًا، تظليل رصاص حقيقي الشكل، وتصوير 720p بتمويه وإضاءة وضوضاء وJPEG
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
import { createRequire } from 'node:module';
const { chromium } = createRequire(process.env.NODE_PATH + '/')('playwright');
const ROOT = process.env.ROOT || new URL('../../public', import.meta.url).pathname;
const MIME = { '.js': 'text/javascript', '.css': 'text/css' };
const server = http.createServer((q, r) => { if (q.url === '/t.html') return r.end('<!doctype html><meta charset=utf-8><body>'); const f = path.join(ROOT, q.url.split('?')[0]); if (!fs.existsSync(f)) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', MIME[path.extname(f)] || 'text/plain'); r.end(fs.readFileSync(f)); }).listen(0);
const b = await chromium.launch(); const p = await b.newPage();
await p.route('https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.js', r => r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(process.env.PG_MODULE + '/node_modules/qrcode-generator/qrcode.js'), headers: { 'access-control-allow-origin': '*' } }));
p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => { if (m.type() === 'log') console.log(m.text()); });
await p.goto(`http://localhost:${server.address().port}/t.html`);
const res = await p.evaluate(async (cfg) => {
  const S = await import('/omr-sheets.js'), E = await import('/omr-engine.js'), T = await import('/omr-template.js'), Q = await import('/omr-qr.js');
  const qrcode = await Q.loadQrGenerator();
  const N = 20, exam = { id: 4321, title: 'اختبار تجريبي', header: {}, models: [1, 2].map(k => ({ index: k, label: ['أ', 'ب'][k - 1], items: Array.from({ length: N }, () => ({ n: 4 })) })) };
  let seed = 7; const rnd = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296);
  const out = [];
  for (const kind of cfg.kinds) for (let t = 0; t < cfg.trials; t++) {
    const [k, size] = kind.split(':');
    const sheet = { id: 5000 + t, model: 1 + (t % 2), token: 'Tk' + t };
    const svg = S.sheetSvg({ exam, kind: k, size, sheet, student: { name: 'طالب', username: 'st12345', code: '12345', section: '1' }, qrcode });
    const L = T.LAYOUTS[/data-layout="(\d)"/.exec(svg)[1]];
    const px = 8, c = Object.assign(document.createElement('canvas'), { width: L.page.w * px, height: L.page.h * px }), x = c.getContext('2d');
    x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height);
    const img = new Image(); img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg); await img.decode(); x.drawImage(img, 0, 0, c.width, c.height);
    // تظليل رصاص: رمادي متوسط مع خطوط متقاطعة وتغطية ناقصة أحيانًا
    const pencil = ([mx, my], r) => {
      const level = cfg.pencil[0] + rnd() * (cfg.pencil[1] - cfg.pencil[0]); // شفافية الرصاص
      const cover = 0.75 + rnd() * 0.3;
      x.save(); x.beginPath(); x.arc(mx * px, my * px, r * px * cover, 0, 7); x.clip();
      for (let s = 0; s < 40; s++) { x.strokeStyle = `rgba(40,40,45,${level})`; x.lineWidth = px * (0.25 + rnd() * 0.3); x.beginPath(); const a = rnd() * 0.6 - 0.3, yy = (my - r + (2 * r * s) / 40) * px; x.moveTo((mx - r) * px, yy - a * px); x.lineTo((mx + r) * px, yy + a * px); x.stroke(); }
      x.restore();
    };
    const answers = Array.from({ length: N }, (_, i) => (rnd() < 0.08 ? 0 : 1 + Math.floor(rnd() * 4)));
    answers.forEach((a, i) => { if (a) pencil(L.itemGeom(i + 1, N).bubbles[a - 1], L.bubbleR); });
    pencil(L.modelBubble(sheet.model), L.model.r);
    if (k === 'unified') [...'12345'].forEach((d, col) => pencil(L.idBubble(col, Number(d)), L.id.r));
    // التصوير: منظور حقيقي (هوموغرافي) + انحناء الورقة + خلفية مزدحمة + ظل يد/جوال
    const [W, H] = cfg.frame, ph = Object.assign(document.createElement('canvas'), { width: W, height: H }), y = ph.getContext('2d');
    y.fillStyle = '#6a5d50'; y.fillRect(0, 0, W, H);
    if (cfg.clutter) for (let k = 0; k < 14; k++) { y.fillStyle = rnd() < 0.5 ? '#1d1b1a' : '#3b352f'; const s0 = 10 + rnd() * 40; y.fillRect(rnd() * W, rnd() * H, s0 * (0.6 + rnd()), s0); }
    const pg = x.getImageData(0, 0, c.width, c.height).data, cw = c.width, ch = c.height;
    const sc = (H * cfg.fill * (0.9 + rnd() * 0.15)) / ch, ang = (rnd() - .5) * 2 * cfg.rot * Math.PI / 180, cx0 = W / 2 + (rnd() - .5) * W * 0.06, cy0 = H / 2 + (rnd() - .5) * H * 0.06;
    const cs = Math.cos(ang), sn = Math.sin(ang), kp = (rnd() - .3) * cfg.persp; // أعلى الورقة أبعد
    const corner = (u, v) => { const du = (u - 0.5) * cw * sc * (1 - kp * (0.5 - v)), dv = (v - 0.5) * ch * sc * (1 - kp * 0.25 * (0.5 - v)); return [cx0 + du * cs - dv * sn, cy0 + du * sn + dv * cs]; };
    const dstC = [corner(0, 0), corner(1, 0), corner(1, 1), corner(0, 1)];
    const Hm = E.homography(dstC, [[0, 0], [cw, 0], [cw, ch], [0, ch]]);
    const fr = y.getImageData(0, 0, W, H), fd = fr.data, curl = cfg.curl * (rnd() + 0.5);
    for (let py = 0; py < H; py++) for (let px2 = 0; px2 < W; px2++) {
      let [u, v] = E.project(Hm, px2, py);
      if (u < 0 || v < 0 || u >= cw - 1 || v >= ch - 1) continue;
      // انحناء: إزاحة عمودية تتغير جيبيًا عبر العرض (ورقة غير مستوية)
      v += curl * px * Math.sin(Math.PI * u / cw) * (v / ch);
      if (v < 0 || v >= ch - 1) continue;
      const i = ((v | 0) * cw + (u | 0)) * 4, o = (py * W + px2) * 4;
      fd[o] = pg[i]; fd[o + 1] = pg[i + 1]; fd[o + 2] = pg[i + 2];
    }
    y.putImageData(fr, 0, 0);
    if (cfg.blur) { y.filter = `blur(${cfg.blur}px)`; y.drawImage(ph, 0, 0); y.filter = 'none'; }
    if (cfg.handShadow) { const g2 = y.createRadialGradient(W * 0.85, H * 0.15, 10, W * 0.85, H * 0.15, W * 0.9); g2.addColorStop(0, 'rgba(0,0,0,0.45)'); g2.addColorStop(1, 'rgba(0,0,0,0)'); y.fillStyle = g2; y.fillRect(0, 0, W, H); }
    const gr = y.createLinearGradient(0, 0, W, H); gr.addColorStop(0, 'rgba(255,255,240,0.05)'); gr.addColorStop(1, `rgba(0,0,0,${cfg.shade})`); y.fillStyle = gr; y.fillRect(0, 0, W, H);
    y.globalCompositeOperation = 'multiply'; y.fillStyle = `rgb(${cfg.paper},${cfg.paper},${cfg.paper - 8})`; y.fillRect(0, 0, W, H); y.globalCompositeOperation = 'source-over';
    const jp = new Image(); jp.src = ph.toDataURL('image/jpeg', 0.75); await jp.decode(); y.drawImage(jp, 0, 0);
    const id = y.getImageData(0, 0, W, H);
    for (let i = 0; i < id.data.length; i += 4) { const n = (rnd() - .5) * cfg.noise; id.data[i] += n; id.data[i + 1] += n; id.data[i + 2] += n; }
    if (cfg.save && t === 0) { y.putImageData(id, 0, 0); window['shot_' + kind] = ph.toDataURL('image/jpeg', 0.85); }
    globalThis.__omrDebug = [];
    const t0 = performance.now();
    const r = E.readSheet(id, { items: s => (s.examId === exam.id ? N : null), ...(cfg.cands ? { candidates: [0, ...Array.from({ length: 40 }, (_, j) => 5000 + j)].flatMap(sid => [1, 2, 3, 4].map(v => ({ version: v, examId: exam.id, sheetId: sid }))) } : {}) });
    const ms = performance.now() - t0;
    const got = r.ok ? r.answers : null;
    const right = got ? got.filter((v, i) => v === answers[i]).length : 0, wrong = got ? got.filter((v, i) => v >= 0 && v !== answers[i] && !(v === 0 && answers[i] === 0)).length : 0;
    const blankMiss = got ? got.filter((v, i) => v === 0 && answers[i] > 0).length : 0;
    if (cfg.dump && !r.ok && !window.dumped) { window.dumped = 1; y.putImageData(id, 0, 0); const sets = E.findMarkerSets(E.toGray(id)); y.lineWidth = 3; ['#f00', '#0c0', '#00f', '#f0f', '#fa0', '#0ff'].forEach((col, j) => { const st = sets[j]; if (!st) return; y.strokeStyle = col; y.beginPath(); st.forEach(([a1, b1], q) => (q ? y.lineTo(a1, b1) : y.moveTo(a1, b1))); y.closePath(); y.stroke(); }); const T0 = performance.now(); window.shot_fail = ph.toDataURL('image/jpeg', 0.85); console.log('dumped', kind, t, sets.length); }
    if (cfg.fills && r.ok && t < 2) console.log(kind, JSON.stringify(r.thresholds), r.fills.slice(0, 8).map((f, i) => (answers[i] || '-') + ':' + f.map(v => v.toFixed(2)).join('/')).join('  '));
    if (cfg.debug && !r.ok) console.log('FAIL', kind, t, r.error, JSON.stringify(globalThis.__omrDebug));
    if (cfg.debug && r.ok && wrong) console.log('WRONG', kind, t, JSON.stringify(r.strip), 'layout', r.layout, 'ans', answers.join(''), 'got', got.join(','));
    out.push({ sharp: r.sharp, kind, ok: r.ok, err: r.error || '', ms: Math.round(ms), right, wrong, blankMiss, amb: got ? got.filter(v => v < 0).length : 0, model: r.ok ? r.model === sheet.model : false, id: k === 'unified' && r.ok ? r.id?.code === '12345' : null });
  }
  return { out, shots: Object.keys(window).filter(k => k.startsWith('shot_')).map(k => [k, window[k]]) };
}, JSON.parse(process.env.CFG || '{}'));
for (const [k, v] of res.shots) fs.writeFileSync(`${process.env.OUT || '.'}/${k.replace(/[^a-z0-9_]/gi, '_')}.jpg`, Buffer.from(v.split(',')[1], 'base64'));
const by = {};
for (const o of res.out) { const g = (by[o.kind] ||= { n: 0, ok: 0, errs: {}, ms: [], right: 0, wrong: 0, blankMiss: 0, amb: 0, model: 0, id: 0 }); g.n++; if (o.ok) g.ok++; else g.errs[o.err] = (g.errs[o.err] || 0) + 1; g.ms.push(o.ms); g.right += o.right; g.wrong += o.wrong; g.blankMiss += o.blankMiss; g.amb += o.amb; g.model += o.model ? 1 : 0; g.id += o.id ? 1 : 0; }
if (process.env.SHARP) for (const [k] of Object.entries(by)) { const v = res.out.filter(o => o.kind === k && o.ok); console.log(k, 'sharp', v.map(o => o.sharp).sort((a, b) => a - b).join(' '), '| wrong/amb by trial', v.map(o => o.wrong + '/' + o.amb).join(' ')); }
for (const [k, g] of Object.entries(by)) console.log(k.padEnd(16), `read ${g.ok}/${g.n}`, JSON.stringify(g.errs), `answers right ${g.right}/${g.ok * 20} wrong ${g.wrong} pencil-missed ${g.blankMiss} ambiguous ${g.amb}`, `model ${g.model}/${g.ok}`, k.startsWith('unified') ? `id ${g.id}/${g.ok}` : '', `ms~${Math.round(g.ms.reduce((a, b) => a + b, 0) / g.ms.length)}`);
await b.close(); server.close();
