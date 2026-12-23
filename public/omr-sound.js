// أصوات شاشة المسح، تُولَّد بـ Web Audio (بلا ملفات ولا إنترنت):
//   shutter = صوت غالق الكاميرا: قُرئت الورقة. alert = نغمتان: الورقة تحتاج انتباه المعلم (مراجعة أو مكررة أو لم تُرسل).
// أي خطأ في الصوت يُتجاهل: لا يجوز أن يعطل المسح.
const KEY = 'itqan-omr-sound';
let on = true;
try { on = localStorage.getItem(KEY) !== 'off'; } catch { /* التخزين معطل: الصوت يعمل */ }
let ctx = null;

export const soundOn = () => on;
export function setSound(v) {
  on = !!v;
  try { localStorage.setItem(KEY, on ? 'on' : 'off'); } catch { /* يبقى للجلسة فقط */ }
}

// تُستدعى داخل نقرة المستخدم: Safari لا يشغّل الصوت إلا إن أُنشئ السياق أو استُؤنف داخلها (ويوقفه بعد الخروج من التطبيق)
export function unlockSound() {
  if (!on) return;
  try {
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return;
    if (!ctx || ctx.state === 'closed') ctx = new AC();
    if (ctx.state !== 'running') ctx.resume()?.catch?.(() => {});
  } catch { /* بلا صوت */ }
}
export function releaseSound() {
  const c = ctx; ctx = null;
  try { c?.close()?.catch?.(() => {}); } catch { /* أُغلق من قبل */ }
}

// نقرة معدنية قصيرة: ضجيج يتلاشى بسرعة عبر مرشح تمرير نطاقي
function click(c, t, freq, dur, vol) {
  const n = Math.ceil(c.sampleRate * dur), buf = c.createBuffer(1, n, c.sampleRate), d = buf.getChannelData(0);
  for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.exp(-6 * i / n);
  const src = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain();
  src.buffer = buf; f.type = 'bandpass'; f.frequency.value = freq; f.Q.value = 0.8; g.gain.value = vol;
  src.connect(f).connect(g).connect(c.destination); src.start(t);
}
function tone(c, t, freq, dur, vol) {
  const o = c.createOscillator(), g = c.createGain();
  o.type = 'triangle'; o.frequency.value = freq;
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.015); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  o.connect(g).connect(c.destination); o.start(t); o.stop(t + dur + 0.02);
}
export function playSound(kind) {
  if (!on || !ctx) return;
  try {
    // سياق لم يُفتح بعد: لا تُجدول أصوات تنطلق متأخرة دفعة واحدة عند فتحه
    if (ctx.state !== 'running') { ctx.resume()?.catch?.(() => {}); return; }
    const t = ctx.currentTime + 0.005;
    if (kind === 'shutter') { click(ctx, t, 3200, 0.035, 1.6); click(ctx, t + 0.075, 1900, 0.06, 1.8); }
    else { tone(ctx, t + 0.12, 620, 0.16, 0.35); tone(ctx, t + 0.32, 415, 0.24, 0.35); }
  } catch { /* بلا صوت */ }
}
