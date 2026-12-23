// شاشة المسح بكاميرا الجوال: فردي (التقاط ورقة ثم التالية) أو متتابع (تُلتقط كل ورقة تلقائيًا حين تثبت قراءتها).
// المعالجة كلها على الجهاز (omr-engine.js)؛ يُرسل إلى قاعدة البيانات القراءة فقط، والدرجة تُحسب هناك من المفتاح المجمّد.
// انقطاع الإنترنت: تُحفظ القراءة في طابور الجهاز (omr-queue.js) وتُرسل عند عودته دون تكرار.
import { readSheet, rectify, AMBIGUOUS, DOUBLE } from './omr-engine.js';
import { countPages, pages, quadrants, imageOf } from './omr-pdf.js';
import { LETTERS, parseQr } from './omr-template.js';
import { decodeQr } from './omr-qr.js';
import * as queue from './omr-queue.js';
import { line } from './icons.js';
import { soundOn, setSound, unlockSound, releaseSound, playSound } from './omr-sound.js';

export const REASONS = {
  quality: 'جودة الصورة ضعيفة', blur: 'الصورة غير واضحة', glare: 'انعكاس ضوء أو ظل على الإجابات', dark: 'الإضاءة ضعيفة',
  perspective: 'الورقة مائلة كثيرًا', qr_mismatch: 'رمز QR لا يطابق شريط الورقة', template: 'قالب غير معروف',
  id_unreadable: 'اسم المستخدم غير مظلل بوضوح', model_unreadable: 'رمز النموذج غير مظلل بوضوح',
  unknown_sheet: 'ورقة غير معروفة', void_sheet: 'ورقة ملغاة', model_mismatch: 'النموذج المظلل يخالف نموذج الورقة',
  bad_code: 'اسم المستخدم المظلل غير صالح', unknown_student: 'لا يوجد طالب بهذا اسم المستخدم', no_identity: 'الطالب غير محدد',
  not_in_roster: 'الطالب ليس في قائمة هذا الاختبار', unknown_model: 'النموذج غير محدد', double: 'تظليل مزدوج',
  ambiguous: 'تظليل ملتبس (خفيف أو ممسوح)', teacher: 'أحالها المعلم للمراجعة', outside_options: 'تظليل في دائرة غير مستخدمة', already_graded: 'للطالب درجة معتمدة بقراءة مختلفة',
};
const ENGINE_ERRORS = {
  no_markers: 'لم تظهر المربعات السوداء الأربعة كاملة؛ أدخل الورقة كلها في الإطار',
  no_strip: 'تعذر قراءة شريط الورقة السفلي؛ قرّب الكاميرا وحسّن الإضاءة (أوراق ربع الصفحة: قصّها أولًا وصوّر كل ورقة وحدها)',
  unknown_exam: 'هذه الورقة لاختبار آخر', out_of_frame: 'جزء من الورقة خارج الإطار',
  alignment: 'الورقة منحنية أو مطوية؛ ضعها مستوية على الطاولة',
  template: 'قالب الورقة لا يتسع لعدد أسئلة هذا الاختبار',
  blur: 'الصورة غير واضحة (اهتزاز أو تركيز)؛ ثبّت الجوال وأعد المحاولة',
};
// ملاحظات الورقة المعتمدة: الفقرات المظللة مرتين أو المتروكة (تُحسب خطأً)
export function sheetNotes(answers = []) {
  const at = v => answers.map((a, i) => (a === v ? i + 1 : 0)).filter(Boolean);
  const dbl = at(DOUBLE), blank = at(0), out = [];
  if (dbl.length) out.push(`${dbl.length === 1 ? 'ظلّل إجابتين في الفقرة' : 'ظلّل أكثر من إجابة في الفقرات'} ${dbl.join('، ')}`);
  if (blank.length) out.push(`${blank.length === 1 ? 'ترك الفقرة' : 'ترك الفقرات'} ${blank.join('، ')} ${blank.length === 1 ? 'فارغة' : 'فارغة'}`);
  return out;
}
export const answerText = v => (v >= 1 ? LETTERS[v - 1] : v === 0 ? '—' : v === DOUBLE ? 'مزدوج' : '؟');

const uuid = () => (crypto.randomUUID ? crypto.randomUUID() : 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, c => {
  const r = crypto.getRandomValues(new Uint8Array(1))[0] & 15; return (c === 'x' ? r : (r & 3) | 8).toString(16); }));

let active = null; // جلسة المسح الحالية (تُغلق الكاميرا عند مغادرة الصفحة)
export function stopScanner() { active?.stop(); active = null; }

export async function mountScanner(root, { api, esc, toast, state, exam }) {
  stopScanner();
  const pkg = await api('/omr/package?id=' + exam.id);
  const owner = state.user?.id || state.user?.username || 'me';
  const sheetsById = new Map(), byCode = new Map();
  for (const s of pkg.roster) { if (s.sheet) sheetsById.set(s.sheet.id, s); if (s.code) byCode.set(s.code, s); }
  const models = new Map(pkg.models.map(m => [m.index, m]));
  const session = { accepted: 0, review: 0, queued: 0, dup: 0, rejected: 0, done: new Set(), log: [] };

  root.innerHTML = `
    <div class="omr-scan">
      <div class="omr-cam-wrap">
        <video class="omr-video" playsinline muted autoplay></video>
        <canvas class="omr-overlay"></canvas>
        <div class="omr-guide" aria-hidden="true"></div>
        <div class="omr-hint" role="status" aria-live="polite">جارٍ تشغيل الكاميرا…</div>
      </div>
      <div class="omr-controls">
        <div class="seg" role="radiogroup" aria-label="طريقة المسح">
          <button type="button" data-mode="single" class="on" aria-pressed="true">مسح فردي</button>
          <button type="button" data-mode="auto" aria-pressed="false">مسح متتابع</button>
        </div>
        <button type="button" class="primary omr-shot">التقاط وتصحيح</button>
        <button type="button" class="omr-torch" hidden>الإضاءة</button>
        <button type="button" class="omr-sound" aria-pressed="true"></button>
        <label class="btn omr-upload">رفع صور أو PDF<input type="file" accept="image/*,application/pdf,.pdf" multiple hidden></label>
      </div>
      <p class="small muted omr-upload-help">لتصحيح شعبة كاملة مرة واحدة: صوّر أوراق الطلاب كلها في ملف PDF واحد (ورقة في كل صفحة، أو أربع أوراق ربعية في الصفحة) وارفعه هنا؛ تُقرأ الصفحات وتُرصد الدرجات تباعًا.</p>
      <div class="omr-batch" hidden></div>
      <div class="omr-counters small"></div>
      <div class="omr-last"></div>
      <div class="omr-log"></div>
    </div>`;
  const $ = s => root.querySelector(s);
  const video = $('.omr-video'), overlay = $('.omr-overlay'), hint = $('.omr-hint');
  const frame = document.createElement('canvas');
  let stream = null, mode = 'single', timer = null, busy = false, stopped = false;

  const counters = () => {
    $('.omr-counters').innerHTML = `<span class="badge ok">معتمدة ${session.accepted}</span> <span class="badge warn">للمراجعة ${session.review}</span>
      <span class="badge">مكررة ${session.dup}</span> <span class="badge info">بانتظار الإرسال ${session.queued}</span>`;
  };
  counters();

  // ---------- الصوت ----------
  // أول لمسة في الشاشة تفتح الصوت (شرط Safari)؛ ومحاولة عند الفتح تكفي المتصفحات التي تقبل لمسة سابقة في الصفحة
  const unlock = () => unlockSound();
  for (const ev of ['pointerdown', 'click', 'keydown']) root.addEventListener(ev, unlock);
  const soundBtn = $('.omr-sound');
  const drawSound = () => {
    soundBtn.setAttribute('aria-pressed', String(soundOn()));
    soundBtn.classList.toggle('on', soundOn());
    soundBtn.innerHTML = `${line(soundOn() ? 'sound' : 'mute', 18)}صوت الالتقاط`;
    soundBtn.title = soundOn() ? 'الصوت يعمل: اضغط للكتم' : 'الصوت مكتوم: اضغط للتشغيل';
  };
  soundBtn.onclick = () => { setSound(!soundOn()); drawSound(); if (soundOn()) { unlockSound(); playSound('shutter'); } };
  drawSound();
  unlock();

  // ---------- الكاميرا ----------
  async function startCamera() {
    if (!navigator.mediaDevices?.getUserMedia) { hint.textContent = 'المتصفح لا يتيح الكاميرا هنا؛ استخدم «رفع صور أو PDF» أو افتح الموقع عبر https'; return; }
    try {
      stream = await navigator.mediaDevices.getUserMedia({ audio: false, video: { facingMode: { ideal: 'environment' }, width: { ideal: 1920 }, height: { ideal: 1080 } } });
      if (stopped) { stream.getTracks().forEach(t => t.stop()); return; }
      video.srcObject = stream;
      await video.play().catch(() => {});
      hint.textContent = 'ضع الورقة كاملة داخل الإطار بإضاءة جيدة';
      const track = stream.getVideoTracks()[0];
      // تركيز تلقائي مستمر حيث يدعمه الجهاز (أندرويد غالبًا): الورقة قريبة من العدسة
      try { if (track?.getCapabilities?.().focusMode?.includes('continuous')) await track.applyConstraints({ advanced: [{ focusMode: 'continuous' }] }); } catch { /* غير مدعوم */ }
      if (track?.getCapabilities?.().torch) {
        const b = $('.omr-torch'); b.hidden = false; let on = false;
        b.onclick = async () => { on = !on; try { await track.applyConstraints({ advanced: [{ torch: on }] }); b.classList.toggle('on', on); } catch { b.hidden = true; } };
      }
    } catch (e) {
      hint.textContent = e?.name === 'NotAllowedError' ? 'لم يُسمح باستخدام الكاميرا؛ اسمح بها من إعدادات المتصفح أو استخدم «رفع صور أو PDF»' : 'تعذر تشغيل الكاميرا؛ استخدم «رفع صور أو PDF»';
    }
  }
  function grab() {
    if (!video.videoWidth) return null;
    frame.width = video.videoWidth; frame.height = video.videoHeight;
    const ctx = frame.getContext('2d', { willReadFrequently: true });
    ctx.drawImage(video, 0, 0);
    return ctx.getImageData(0, 0, frame.width, frame.height);
  }
  function drawCorners(corners, good) {
    const w = overlay.clientWidth, h = overlay.clientHeight;
    overlay.width = w; overlay.height = h;
    const c = overlay.getContext('2d'); c.clearRect(0, 0, w, h);
    if (!corners || !video.videoWidth) return;
    // الفيديو معروض بـ object-fit: cover
    const s = Math.max(w / video.videoWidth, h / video.videoHeight), ox = (w - video.videoWidth * s) / 2, oy = (h - video.videoHeight * s) / 2;
    c.strokeStyle = good ? '#1f9d55' : '#d97706'; c.lineWidth = 4; c.beginPath();
    corners.forEach(([x, y], i) => (i ? c.lineTo : c.moveTo).call(c, ox + x * s, oy + y * s)); c.closePath(); c.stroke();
  }

  // ---------- القراءة ----------
  const itemsFor = strip => (strip.examId === pkg.id ? pkg.items : null);
  // رموز الشريط المتوقعة لأوراق هذا الاختبار: الأوراق الشخصية الصادرة (قوالب 1–3) والموحدة (رقم 0، قوالب 1، 2، 4).
  // تتيح قراءة الشريط حتى لو غمضت خلايا قليلة منه، ولا تُقبل بها ورقة لا تطابق أحد هذه الرموز.
  const candidates = [
    ...[1, 2, 4, 5, 6].map(version => ({ version, examId: pkg.id, sheetId: 0 })),
    ...[...sheetsById.keys()].flatMap(sheetId => [1, 2, 3, 5, 6].map(version => ({ version, examId: pkg.id, sheetId }))),
  ];
  const read = img => readSheet(img, { items: itemsFor, candidates });
  // جودة اللقطة قبل الإرسال: لقطة مهتزة أو قبل ضبط التركيز (حدة منخفضة) لا تُرسل أبدًا،
  // ولقطة فيها التباس (تظليل غير محسوم أو هوية أو نموذج غير مقروء) لا تُحال للمراجعة إلا إذا استمر الالتباس في لقطات واضحة.
  const SHARP_MIN = 0.06, UNCLEAR_WAIT = 3000;
  const blurry = r => r.ok && r.sharp < SHARP_MIN;
  function clean(r) {
    if (!r.ok || blurry(r) || r.answers.some(a => a === AMBIGUOUS)) return false;
    const who = identify(r);
    return !!(who.student && who.model) && !r.reasons.some(k => k !== 'model_unreadable' || !who.personal);
  }
  const BLUR_HINT = 'الصورة غير واضحة: ثبّت الجوال وانتظر حتى يتضح التركيز';
  const UNCLEAR_HINT = 'بعض الإجابات غير واضحة: ثبّت الجوال أو قرّبه قليلًا…';
  function identify(r) {
    if (r.strip.sheetId) {
      const st = sheetsById.get(r.strip.sheetId);
      return st ? { key: 's' + r.strip.sheetId, student: st, token: st.sheet.token, model: st.sheet.model, personal: true }
        : { key: 's' + r.strip.sheetId, student: null, token: null, model: r.model, personal: true, unknownSheet: true };
    }
    const st = r.id?.code ? byCode.get(r.id.code) : null;
    return { key: r.id?.code ? 'c' + r.id.code : null, student: st || null, code: r.id?.code || null, model: r.model, personal: false };
  }
  function preview(r, who) {
    const m = models.get(who.model);
    if (!m || r.answers.some(a => a === AMBIGUOUS)) return null;
    return m.items.reduce((s, it, i) => s + (r.answers[i] === it.correct ? 1 : 0), 0) * pkg.mcqMark;
  }
  function cropOf(img, H, mm) { // mm: حدود الورقة في قالبها (A4 أو ربع صفحة)
    const g = rectify(img, H, mm, mm[2] - mm[0] > 150 ? 2.2 : 3.2);
    const c = Object.assign(document.createElement('canvas'), { width: g.width, height: g.height });
    const ctx = c.getContext('2d'), id = ctx.createImageData(g.width, g.height);
    for (let i = 0; i < g.gray.length; i++) { const v = g.gray[i]; id.data[i * 4] = id.data[i * 4 + 1] = id.data[i * 4 + 2] = v; id.data[i * 4 + 3] = 255; }
    ctx.putImageData(id, 0, 0);
    return c.toDataURL('image/jpeg', 0.6);
  }

  async function processImage(img, canvasForQr, { auto = false, pre = null } = {}) {
    const r = pre || read(img);
    if (!r.ok) return { error: r.error, corners: r.corners, strip: r.strip };
    const who = identify(r);
    // الورقة الشخصية نموذجها معروف من التوزيع: عدم تظليله لا يستدعي المراجعة (ومخالفته يكشفها الخادم)
    const reasons = r.reasons.filter(k => !(k === 'model_unreadable' && who.personal && who.student));
    // تأكيد رمز QR (إن قُرئ يجب أن يطابق الشريط)
    let qr = null;
    if (canvasForQr) {
      const txt = await decodeQr(canvasForQr);
      qr = txt ? parseQr(txt) : null;
      if (qr && (qr.examId !== pkg.id || qr.sheetId !== r.strip.sheetId || (who.token && qr.token && qr.token !== who.token))) reasons.push('qr_mismatch');
    }
    const payload = {
      id: uuid(), exam: pkg.id, sheet: who.token || null, code: who.code || null,
      model: who.personal ? null : r.model, modelMarked: r.model, answers: r.answers, reasons,
      reading: { fills: r.fills, margins: r.margins, model: r.modelFills, thresholds: r.thresholds, paper: Math.round(r.paper), strip: r.strip, qr: !!qr, id: r.id?.raw ?? null, auto },
      // صورة الورقة تُحفظ مع الدرجة ليفتحها المعلم من النتائج
      crop: cropOf(img, r.H, r.crop), scannedAt: new Date().toISOString(),
    };
    return { r, who, payload, preview: preview(r, who) };
  }

  function showResult(res, out) {
    const box = $('.omr-last');
    if (res.error) {
      box.innerHTML = `<div class="notice bad">${esc(ENGINE_ERRORS[res.error] || 'تعذرت القراءة')}</div>`;
      return;
    }
    const st = out?.status;
    const cls = st === 'auto_accepted' ? 'ok' : st === 'duplicate' ? 'info' : st === 'queued' ? 'info' : 'bad';
    const title = st === 'auto_accepted' ? `اعتُمدت: ${out.score} من ${out.max}` : st === 'duplicate' ? 'سبق تصحيح هذه الورقة بالقراءة نفسها (لم يتغير شيء)'
      : st === 'queued' ? 'حُفظت على الجهاز وستُرسل عند عودة الإنترنت' : st === 'needs_review' ? 'أُحيلت للمراجعة' : st === 'error' ? 'تعذر الإرسال' : '';
    const reasons = (out?.reasons || res.payload.reasons || []).map(k => `<span class="badge warn">${esc(REASONS[k] || k)}</span>`).join(' ');
    box.innerHTML = `<div class="notice ${cls}"><b>${esc(res.who.student?.name || 'طالب غير محدد')}</b>
      ${res.who.model ? ` · النموذج (${esc(models.get(res.who.model)?.label || '?')})` : ''} — ${esc(title)}
      ${res.preview != null && st === 'queued' ? ` · الدرجة المبدئية ${res.preview} من ${pkg.items * pkg.mcqMark}` : ''}
      ${out?.error ? `<div class="small">${esc(out.error)}</div>` : ''}<div>${reasons}${st === 'auto_accepted' ? sheetNotes(res.r.answers).map(n => ` <span class="badge">${esc(n)}</span>`).join('') : ''}</div>
      ${out?.existing ? compareHtml(out) : ''}
      <div class="omr-ans">${res.r.answers.map((a, i) => `<span class="${a < 0 ? 'q-flag' : ''}"><i>${i + 1}</i>${esc(answerText(a))}</span>`).join('')}</div></div>`;
    if (out?.existing) bindDecision(box, out);
  }
  // للطالب درجة معتمدة: تُعرض الدرجتان، ويختار المعلم فورًا الاستبدال أو الاحتفاظ (كل قرار يُسجَّل باسمه)
  function compareHtml(out) {
    const max = out.max ?? pkg.items * pkg.mcqMark;
    return `<div class="omr-cmp">
      <div><span class="small muted">الدرجة المعتمدة</span><b>${esc(String(out.existing.score))} / ${esc(String(max))}</b></div>
      <div><span class="small muted">القراءة الجديدة</span><b>${out.newScore == null ? '—' : esc(String(out.newScore))} / ${esc(String(max))}</b></div>
      ${out.replaceable
        ? `<div class="actions"><button type="button" class="primary" data-decide="replace">استبدال بالجديدة</button><button type="button" data-decide="keep">الاحتفاظ بالسابقة</button></div>`
        : `<div class="small">في القراءة الجديدة تظليل يحتاج تصحيحًا (والمزدوج أو الملتبس لا يُحسب)؛ أكمل في صفحة المراجعة ثم اختر الاستبدال أو الاحتفاظ.<div class="actions"><button type="button" data-decide="keep">الاحتفاظ بالسابقة</button></div></div>`}
    </div>`;
  }
  function bindDecision(box, out) {
    box.querySelectorAll('[data-decide]').forEach(b => b.onclick = async () => {
      if (b.disabled) return;
      box.querySelectorAll('[data-decide]').forEach(x => { x.disabled = true; });
      const replace = b.dataset.decide === 'replace';
      try {
        const r = await api('/omr/resolve', { method: 'POST', body: { scan: out.id, action: replace ? 'approve' : 'reject',
          p: replace ? { replace: true, note: 'استبدال من شاشة المسح' } : { note: 'الاحتفاظ بالدرجة السابقة' } } });
        session.review = Math.max(0, session.review - 1);
        if (replace) session.accepted++;
        counters();
        box.querySelector('.omr-cmp').innerHTML = `<b>${replace ? `استُبدلت الدرجة: ${esc(String(r.score))} من ${esc(String(r.max))}` : `بقيت الدرجة السابقة ${esc(String(out.existing.score))}`}</b>`;
        toast(replace ? 'استُبدلت الدرجة' : 'احتُفظ بالدرجة السابقة');
      } catch (e) {
        toast(e.message || 'تعذر الحفظ', true);
        box.querySelectorAll('[data-decide]').forEach(x => { x.disabled = false; });
      }
    });
  }

  const send = p => api('/omr/scan', { method: 'POST', body: p, keep: true });
  function record(out, res) {
    if (out.status === 'auto_accepted') session.accepted++;
    else if (out.status === 'needs_review') session.review++;
    else if (out.status === 'duplicate') session.dup++;
    session.log.unshift(`${res?.who?.student?.name || out.name || 'غير محدد'}: ${out.status === 'auto_accepted' ? out.score + '/' + out.max : out.status === 'duplicate' ? 'مكررة' : 'للمراجعة'}`);
    $('.omr-log').innerHTML = session.log.slice(0, 12).map(s => `<div class="small muted">${esc(s)}</div>`).join('');
    counters();
  }
  // صوت الغالق فور قراءة الورقة (يمكن رفعها)، ثم نغمة تنبيه إن تبيّن أنها للمراجعة أو مكررة أو لم تُرسل.
  // quiet: رفع الملفات (صوت واحد في نهاية الملف لا صوت لكل ورقة)
  async function submit(res, { quiet = false } = {}) {
    if (!quiet) playSound('shutter');
    let out;
    try { out = await send(res.payload); record(out, res); }
    catch (e) {
      if (queue.isTransient(e)) {
        await queue.enqueue(owner, res.payload).catch(() => {});
        session.queued++; counters(); out = { status: 'queued' };
      } else out = { status: 'error', error: e.message };
    }
    navigator.vibrate?.(out.status === 'auto_accepted' ? 60 : [60, 80, 60]);
    if (!quiet && out.status !== 'auto_accepted' && out.status !== 'queued') playSound('alert');
    showResult(res, out);
    return out;
  }
  // إرسال ما في طابور الجهاز (عند التشغيل وعودة الإنترنت وكل 20 ثانية)
  const flush = () => queue.flush(owner, send, out => { session.queued = Math.max(0, session.queued - 1); record(out); })
    .then(async () => { const left = (await queue.pending(owner).catch(() => [])).filter(x => x.exam === pkg.id); session.queued = left.length; counters();
      const failed = left.filter(x => x.error); if (failed.length) toast(`${failed.length} قراءة لم تُقبل: ${failed[0].error}`, true); })
    .catch(() => {});
  const onOnline = () => flush();
  window.addEventListener('online', onOnline);
  const flushTimer = setInterval(flush, 20000);
  flush();

  // ---------- الوضعان ----------
  // فردي: يجرّب لقطات متتالية حتى ثانيتين ونصف ويأخذ أول قراءة ناجحة (اهتزاز اليد أو تركيز الكاميرا في لقطة واحدة لا يُفشل المسح)
  async function single() {
    if (busy) return; busy = true;
    try {
      if (!grab()) { toast('الكاميرا غير جاهزة', true); return; }
      hint.textContent = 'جارٍ القراءة…';
      // لقطات متتالية حتى 3 ثوانٍ: تتوقف عند أول لقطة واضحة بلا التباس؛ وإلا تؤخذ أوضح لقطة مقروءة (غير مهتزة)
      let img = null, r = null, best = null, last = null;
      const until = performance.now() + 3000;
      do {
        const im = grab(), rr = read(im);
        last = { img: im, r: rr };
        drawCorners(rr.corners, rr.ok && !blurry(rr));
        if (clean(rr)) { best = last; break; }
        if (rr.ok && !blurry(rr) && (!best || rr.sharp > best.r.sharp)) best = last;
        if (rr.ok) hint.textContent = blurry(rr) ? BLUR_HINT : UNCLEAR_HINT;
        await new Promise(res => setTimeout(res, 60));
      } while (performance.now() < until && !stopped);
      if (!best && last?.r.ok) { showResult({ error: 'blur' }); hint.textContent = BLUR_HINT; return; }
      ({ img, r } = best || last);
      const res = await processImage(img, frame, { pre: r });
      drawCorners(res.corners || res.r?.corners, !res.error);
      if (res.error) { showResult(res); hint.textContent = ENGINE_ERRORS[res.error] || 'تعذرت القراءة'; return; }
      await submit(res);
      hint.textContent = 'جاهز للورقة التالية';
    } finally { busy = false; }
  }
  // المتتابع: تُقرأ اللقطات تباعًا دون انتظار؛ تُرسل الورقة حين تتطابق قراءتان من آخر ثلاث (تأكيد دون بطء)،
  // والورقة المرسلة لا تُرسل ثانية في الجلسة. لقطة فاشلة بين قراءتين لا تُلغي التأكيد.
  let recent = [], unclear = null;
  async function tick() {
    if (busy || stopped || mode !== 'auto') return;
    busy = true;
    try {
      const img = grab();
      if (!img) return;
      const r = read(img);
      drawCorners(r.corners, r.ok);
      if (!r.ok) { recent = recent.slice(-2); hint.textContent = ENGINE_ERRORS[r.error] || 'ضع الورقة داخل الإطار'; return; }
      const who = identify(r), sig = `${who.key}|${r.model}|${r.answers.join(',')}`;
      if (who.key && session.done.has(who.key)) { hint.textContent = `تم مسح ورقة ${who.student?.name || ''}؛ ضع الورقة التالية`; recent = []; return; }
      // لقطة مهتزة: لا تُحسب إطلاقًا
      if (blurry(r)) { drawCorners(r.corners, false); hint.textContent = BLUR_HINT; return; }
      let pick = { img, r };
      if (!clean(r)) {
        // التباس في لقطة واضحة: ننتظر لقطة أوضح؛ وإن استمر 3 ثوانٍ على الورقة نفسها تُرسل أوضح لقطة للمراجعة
        if (!unclear || unclear.key !== who.key) unclear = { key: who.key, since: performance.now(), best: pick };
        else if (r.sharp > unclear.best.r.sharp) unclear.best = pick;
        recent = [];
        if (performance.now() - unclear.since < UNCLEAR_WAIT) { hint.textContent = UNCLEAR_HINT; return; }
        pick = unclear.best; unclear = null;
      } else {
        recent = [...recent.slice(-2), sig];
        if (recent.filter(x => x === sig).length < 2) { hint.textContent = 'ثبّت الورقة…'; return; }
        unclear = null;
      }
      recent = [];
      hint.textContent = 'جارٍ التصحيح…';
      const res = await processImage(pick.img, frame, { auto: true, pre: pick.r });
      if (res.error) return;
      if (who.key) session.done.add(who.key);
      await submit(res);
      hint.textContent = 'ضع الورقة التالية';
    } finally { busy = false; }
  }
  const setMode = m => {
    mode = m;
    root.querySelectorAll('[data-mode]').forEach(b => { b.classList.toggle('on', b.dataset.mode === m); b.setAttribute('aria-pressed', String(b.dataset.mode === m)); });
    $('.omr-shot').hidden = m === 'auto';
    clearInterval(timer); timer = null; recent = []; unclear = null;
    if (m === 'auto') timer = setInterval(tick, 90); // tick يتجاهل الاستدعاء أثناء معالجة لقطة سابقة
  };
  root.querySelectorAll('[data-mode]').forEach(b => b.onclick = () => setMode(b.dataset.mode));
  $('.omr-shot').onclick = single;
  // ---------- رفع ملفات: صورة واحدة أو صور متعددة أو PDF لشعبة كاملة ----------
  // تُقرأ الصفحة كاملة؛ وإن كانت ربعية أو لم تُقرأ تُجرَّب أرباعها (أربع أوراق ربعية في صفحة واحدة)
  async function readPage(canvas) {
    const img = imageOf(canvas), full = read(img);
    let found = [];
    if (!full.ok || full.layout === 3 || full.layout === 4) {
      for (const q of quadrants(canvas)) { const qi = imageOf(q), r = read(qi); if (r.ok) found.push({ r, img: qi, canvas: q }); }
    }
    if (!found.length && full.ok) found = [{ r: full, img, canvas }];
    const seen = new Set();
    found = found.filter(({ r }) => { const k = r.strip.sheetId ? 's' + r.strip.sheetId : 'c' + (r.id?.code ?? Math.random()); if (seen.has(k)) return false; seen.add(k); return true; });
    return found.length ? { found } : { error: full.error };
  }
  const STATUS = out => out.status === 'auto_accepted' ? `<span class="badge ok">اعتُمدت ${esc(String(out.score))} / ${esc(String(out.max))}</span>`
    : out.status === 'needs_review' ? '<span class="badge warn">للمراجعة</span>' : out.status === 'duplicate' ? '<span class="badge">مكررة (سبق رصدها)</span>'
    : out.status === 'queued' ? '<span class="badge info">بانتظار الإرسال</span>' : `<span class="badge bad">لم تُرسل: ${esc(out.error || '')}</span>`;
  $('.omr-upload input').onchange = async e => {
    const files = [...(e.target.files || [])]; e.target.value = '';
    if (!files.length || busy) return;
    busy = true;
    if (mode === 'auto') setMode('single');
    const panel = $('.omr-batch'), rows = [];
    const draw = (head) => {
      panel.innerHTML = `<div class="notice">${head}</div>${rows.length ? `<table class="list"><thead><tr><th>الصفحة</th><th>الطالب</th><th>النتيجة</th></tr></thead><tbody>
        ${rows.map(r => `<tr><td>${esc(r.where)}</td><td>${esc(r.name || '—')}</td><td>${r.html}</td></tr>`).join('')}</tbody></table>` : ''}`;
    };
    panel.hidden = false;
    try {
      draw('جارٍ فتح الملف…');
      const total = await countPages(files), multi = files.length > 1;
      let n = 0, sheets = 0, failed = 0;
      for await (const pg of pages(files)) {
        n++;
        const where = (multi ? pg.file + ' · ' : '') + 'صفحة ' + pg.page;
        draw(`جارٍ قراءة الصفحة ${n} من ${total}…`);
        const got = await readPage(pg.canvas);
        if (got.error) { failed++; rows.push({ where, html: `<span class="badge bad">لم تُقرأ: ${esc(ENGINE_ERRORS[got.error] || 'تعذرت القراءة')}</span>` }); continue; }
        for (const f of got.found) {
          const res = await processImage(f.img, f.canvas, { pre: f.r });
          if (res.error) { failed++; rows.push({ where, html: `<span class="badge bad">${esc(ENGINE_ERRORS[res.error] || 'تعذرت القراءة')}</span>` }); continue; }
          const out = await submit(res, { quiet: true });
          sheets++;
          rows.push({ where, name: res.who.student?.name || out.name || 'غير محدد', html: STATUS(out) });
        }
      }
      const acc = rows.filter(r => /badge ok/.test(r.html)).length, rev = rows.filter(r => /badge warn/.test(r.html)).length;
      if (!stopped) playSound(sheets && rows.every(r => /badge (ok|info)/.test(r.html)) ? 'shutter' : 'alert');
      draw(`انتهت القراءة — الصفحات: ${total} · الأوراق: ${sheets} · اعتُمدت: ${acc} · للمراجعة: ${rev}${failed ? ` · لم تُقرأ: ${failed} (أعد تصويرها)` : ''}<br>
        <a href="#/omr/${pkg.id}/results">النتائج وتصدير Excel والطباعة</a>${rev ? ` · <a href="#/omr/${pkg.id}/review">المراجعة</a>` : ''}`);
    } catch (err) { draw(esc(err.message || 'تعذرت قراءة الملف')); toast(err.message || 'تعذرت قراءة الملف', true); } finally { busy = false; }
  };

  active = {
    stop() {
      stopped = true; clearInterval(timer); clearInterval(flushTimer); window.removeEventListener('online', onOnline);
      for (const ev of ['pointerdown', 'click', 'keydown']) root.removeEventListener(ev, unlock);
      releaseSound();
      stream?.getTracks().forEach(t => t.stop());
    },
  };
  startCamera();
}
