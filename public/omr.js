// التصحيح الآلي للاختبارات الورقية (OMR): الاختبارات المحفوظة، وأوراق الإجابة، والمسح، والمراجعة البشرية، والنتائج وتحليل الأسئلة.
// يعمل على قاعدة Supabase فقط (مثل حسابات الطلاب). الصلاحيات تفرضها دوال omr_* في قاعدة البيانات.
import { icon } from './icons.js';
import { LETTERS, TEMPLATE, usernameOf } from './omr-template.js';
import { sheetSvg, codesListHtml, printPages, quarterFits } from './omr-sheets.js';
import { loadQrGenerator } from './omr-qr.js';
import { mountScanner, stopScanner, REASONS, answerText, sheetNotes } from './omr-scan.js';
import { mountPapers, paperSnapshot, examFromSnapshot, optsFromSnapshot } from './exam.js';
import { loadXlsx } from './staff.js';
import * as queue from './omr-queue.js';

const ttl = (ic, html, tag = 'h2', size = 30) => `<${tag} class="ttl">${icon(ic, size)}<span>${html}</span></${tag}>`;
const fmt = n => (n == null || Number.isNaN(Number(n)) ? '—' : Number.isInteger(Number(n)) ? String(Number(n)) : Number(n).toFixed(2).replace(/\.?0+$/, ''));
const pct = (a, b) => (b ? Math.round((100 * a) / b) : 0);
// مغادرة تبويب المسح توقف الكاميرا (وإلا بقي المسح المتتابع يرسل أوراقًا من خلف تبويب آخر)
window.addEventListener('hashchange', () => { if (!/^#\/omr\/\d+\/scan/.test(location.hash)) stopScanner(); });

// ---------- حفظ الاختبار من منشئ الاختبارات ----------
// exam: state.exam من exam.js (models[].mcq[] = {q, options, correct, order})
export async function openSaveDialog(ctx, { exam, header, opts }) {
  const { api, esc, toast, fail, dialog } = ctx;
  const m0 = exam.models[0];
  if (!m0.mcq.length) return toast('لا توجد أسئلة اختيار من متعدد في هذا الاختبار', true);
  if (m0.mcq.length > 100) return toast('ورقة الإجابة تتسع لـ 100 سؤال اختيار كحد أقصى', true);
  if (exam.models.some(m => m.mcq.some(x => !Array.isArray(x.order)))) return toast('أعد إنشاء الاختبار ثم احفظه', true);
  let sections = [];
  try { sections = [...new Set((await api('/staff/students', { keep: true })).map(s => s.section).filter(Boolean))].sort(); } catch { /* الشعب اختيارية */ }
  const essayMax = m0.essay.reduce((s, q) => s + exam.essayMarks(q), 0);
  const title = [header.title, header.subject].filter(Boolean).join(' — ');
  const dlg = dialog('حفظ الاختبار للتصحيح الآلي', `
    <p class="small muted">يُحفظ الاختبار كما هو الآن: ${m0.mcq.length} سؤال اختيار في ${exam.models.length === 1 ? 'نموذج واحد' : exam.models.length + ' نماذج'}، بترتيب أسئلة كل نموذج وبدائله ومفتاحه.
      لا يتغير بعد الحفظ حتى لو عُدّل البنك. ${m0.essay.length ? `الأسئلة المقالية (${m0.essay.length}، من ${fmt(essayMax)}) تُرصد درجتها يدويًا في صفحة النتائج.` : ''}</p>
    <label for="omr-title">عنوان الاختبار</label><input id="omr-title" value="${esc(title)}" maxlength="160">
    ${sections.length ? `<h3 style="margin-top:.8rem">الشعب <span class="small muted">(بلا تحديد = كل طلابك في المقرر)</span></h3>
      <div class="chk-grid">${sections.map(s => `<label class="chk"><input type="checkbox" data-sec="${esc(s)}"> ${esc(s)}</label>`).join('')}</div>` : ''}
    <p class="small muted" style="margin-top:.8rem">تُحفظ معه ورقة الأسئلة نفسها (نسخة الطالب ومفتاح الإجابة)، فتطبعها أو تحملها لاحقًا من تبويب «ورقة الأسئلة» في صفحة الاختبار. وأوراق الإجابة تُطبع من الصفحة نفسها.</p>`,
  '<button type="button" class="primary" id="omr-save">حفظ</button>');
  dlg.querySelector('#omr-save').onclick = async e => {
    const b = e.currentTarget; if (b.disabled) return; b.disabled = true;
    try {
      const body = {
        title: dlg.querySelector('#omr-title').value.trim(), mcqMark: opts.mcqMark, essayMax, seed: opts.seed,
        sections: [...dlg.querySelectorAll('[data-sec]:checked')].map(i => i.dataset.sec),
        header: { school: header.school, subject: header.subject, grade: header.grade, year: header.year, date: header.date },
        models: exam.models.map(m => ({ label: m.name, items: m.mcq.map(x => ({ q: x.q.id, order: x.order })) })),
        // نسخة ورقة الأسئلة (الطالب والمفتاح) لإعادة طباعتها من صفحة الاختبار
        paper: paperSnapshot({ exam, header, opts }),
      };
      const r = await api('/omr/save', { method: 'POST', body, keep: true });
      dlg.close(); toast('حُفظ الاختبار للتصحيح الآلي');
      location.hash = '#/omr/' + r.id;
    } catch (err) { fail(err); } finally { b.disabled = false; }
  };
}

// حذف نهائي: بلا درجات يكفي تأكيد واحد؛ وإن وُجدت درجات يلزم إغلاق الاختبار ثم كتابة «حذف»
async function deleteExam(api, toast, e) {
  if (e.results) {
    if (e.status === 'open') { toast('في الاختبار درجات مرصودة: أغلقه أولًا ثم احذفه', true); return false; }
    const w = prompt(`حذف «${e.title}» نهائيًا مع كل أوراقه ودرجاته (${e.results} درجة)؟ لا يمكن التراجع.\nللتأكيد اكتب: حذف`);
    if (w === null) return false;
    if (w.trim() !== 'حذف') { toast('لم يُحذف: لم تُكتب كلمة «حذف»', true); return false; }
    await api('/omr/delete', { method: 'POST', body: { exam: e.id, confirm: 'حذف' } });
  } else {
    if (!confirm(`حذف «${e.title}» وأوراقه نهائيًا؟ لا يمكن التراجع.`)) return false;
    try { await api('/omr/delete', { method: 'POST', body: { exam: e.id } }); }
    catch (err) {
      // القائمة تعدّ الدرجات المعتمدة فقط، والخادم يطلب كلمة «حذف» إن بقيت أي نتيجة (ولو ملغاة): يُطلب التأكيد هنا بدل رسالة بلا خانة
      if (!/حذف/.test(err?.message || '') || /أغلقه/.test(err?.message || '')) throw err;
      const w = prompt(`في «${e.title}» نتائج سابقة (ملغاة أو غير معتمدة) ستُحذف معه.\nللتأكيد اكتب: حذف`);
      if (w === null) return false;
      if (w.trim() !== 'حذف') { toast('لم يُحذف: لم تُكتب كلمة «حذف»', true); return false; }
      await api('/omr/delete', { method: 'POST', body: { exam: e.id, confirm: 'حذف' } });
    }
  }
  toast('حُذف الاختبار نهائيًا');
  return true;
}

// حذف كل نتائج الاختبار ومسوحه لجميع الطلاب ليُعاد تصحيحه من الصفر (الاختبار ومفتاحه وأوراقه الصادرة باقية)
async function clearResults(c, { essays, exportAll }) {
  const { api, exam, toast, fail, dialog, state } = c;
  if (exam.status !== 'open') return toast('الاختبار مغلق: أعد فتحه من «أوراق الإجابة» ثم احذف نتائجه', true);
  const owner = state.user?.id || state.user?.username || 'me';
  const local = (await queue.pending(owner).catch(() => [])).filter(x => x.exam === exam.id).length;
  const dlg = dialog('حذف جميع النتائج وإعادة التصحيح', `
    <p>يُحذف نهائيًا لجميع الطلاب${exam.sections.length === 1 ? '' : ' في كل الشعب'}، ولا يمكن التراجع:</p>
    <ul class="omr-clear-list">
      <li>الدرجات المرصودة: <b>${exam.results}</b>${essays ? `، ومعها درجات المقالي المُدخلة يدويًا: <b>${essays}</b>` : ''}</li>
      <li>الأوراق التي تنتظر المراجعة: <b>${exam.review}</b></li>
      <li>صور الأوراق الممسوحة والدرجات الملغاة وتحليل الأسئلة</li>
      ${local ? `<li>القراءات المحفوظة على هذا الجهاز ولم تُرسل بعد: <b>${local}</b></li>` : ''}
    </ul>
    <p class="small muted">يبقى الاختبار ومفتاحه وأوراق الإجابة المطبوعة صالحة، فتمسح الأوراق نفسها من جديد. إن كنت تمسح بجهاز آخر فأغلق شاشة المسح فيه أولًا ثم افتحها بعد الحذف؛ والقراءات التي لم يرسلها ذلك الجهاز قد تُرصد لاحقًا.</p>
    ${exam.results ? '<div class="notice">احتفظ بنسخة من الدرجات قبل حذفها: <button type="button" id="omr-clear-x">تصدير Excel</button></div>' : ''}
    <label for="omr-clear-w" style="margin-top:.8rem">للتأكيد اكتب: حذف</label><input id="omr-clear-w" autocomplete="off">`,
  '<button type="button" class="danger" id="omr-clear-go" disabled>حذف جميع النتائج</button>');
  const w = dlg.querySelector('#omr-clear-w'), go = dlg.querySelector('#omr-clear-go');
  w.oninput = () => { go.disabled = w.value.trim() !== 'حذف'; };
  dlg.querySelector('#omr-clear-x')?.addEventListener('click', exportAll);
  go.onclick = async () => {
    if (go.disabled) return;
    go.disabled = w.disabled = true;
    try {
      const { result } = await queue.clearExam(owner, exam.id, () => api('/omr/clear-results', { method: 'POST', body: { exam: exam.id, confirm: w.value.trim() }, keep: true }));
      dlg.close();
      toast(`حُذفت النتائج (${result.results} درجة). امسح الأوراق من جديد`);
      location.hash = `#/omr/${exam.id}/scan`;
    } catch (e) { fail(e); w.disabled = go.disabled = false; }
  };
}

// ---------- قائمة الاختبارات ----------
export async function pageOmr(ctx, id, tab) {
  if (id) return pageOmrExam(ctx, Number(id), tab || 'sheets');
  const { api, esc, $app, toast, fail } = ctx;
  const list = await api('/omr/list');
  $app.innerHTML = `
    <div class="crumbs"><a href="#/course">المقرر</a> ‹ التصحيح الآلي</div>
    <div class="hero"><div class="hero-ic">${icon('check', 52)}<div><h1>التصحيح الآلي بالكاميرا</h1>
      <p class="muted">أنشئ الاختبار من «منشئ الاختبارات» ثم «حفظ للتصحيح الآلي»، واطبع أوراق الإجابة، وصوّرها بالجوال فتُرصد الدرجات تلقائيًا. الحالات الملتبسة تُحال إليك للمراجعة.</p></div></div></div>
    <div class="actions" style="margin-bottom:1rem"><a class="btn primary" href="#/exam">${icon('exam', 20)}منشئ الاختبارات</a></div>
    ${list.length ? `<section class="card"><table class="list omr-list omr-stack"><thead><tr><th>الاختبار</th><th>الأسئلة</th><th>النماذج</th><th>الأوراق</th><th>الدرجات</th><th>للمراجعة</th><th>الحالة</th><th></th></tr></thead><tbody>
      ${list.map(e => `<tr><td data-head><a href="#/omr/${e.id}">${esc(e.title)}</a><div class="small muted">${esc(new Date(e.createdAt).toLocaleDateString('ar-SA-u-ca-islamic-umalqura'))}${e.author ? ' · ' + esc(e.author) : ''}</div></td>
        <td data-label="الأسئلة">${e.items}</td><td data-label="النماذج">${e.models}</td><td data-label="الأوراق">${e.sheets}</td><td data-label="الدرجات">${e.results}</td>
        <td data-label="للمراجعة">${e.review ? `<a class="badge warn" href="#/omr/${e.id}/review">${e.review}</a>` : '0'}</td>
        <td data-label="الحالة">${e.status === 'open' ? '<span class="badge ok">مفتوح</span>' : '<span class="badge">مغلق</span>'}</td>
        <td data-act><button type="button" class="danger" data-del="${e.id}">حذف</button></td></tr>`).join('')}
      </tbody></table></section>` : '<div class="empty">لا توجد اختبارات محفوظة للتصحيح الآلي في هذا المقرر بعد.</div>'}`;
  $app.querySelectorAll('[data-del]').forEach(b => b.onclick = async () => {
    const e = list.find(x => x.id === Number(b.dataset.del));
    b.disabled = true;
    try { if (await deleteExam(api, toast, e)) pageOmr(ctx); } catch (err) { fail(err); } finally { b.disabled = false; }
  });
}

// ---------- صفحة الاختبار ----------
async function pageOmrExam(ctx, id, tab) {
  const { api, esc, $app } = ctx;
  const want = location.hash;
  const exam = await api('/omr/exam?id=' + id);
  // انتقل المستخدم إلى صفحة أخرى أثناء التحميل: لا يُكتب فوقها عرض قديم
  if (location.hash !== want) return;
  const tabs = [['paper', 'ورقة الأسئلة'], ['sheets', 'أوراق الإجابة'], ['scan', 'المسح'], ['review', `المراجعة${exam.review ? ` (${exam.review})` : ''}`], ['results', `النتائج (${exam.results})`]];
  $app.innerHTML = `
    <div class="crumbs no-print"><a href="#/course">المقرر</a> ‹ <a href="#/omr">التصحيح الآلي</a> ‹ ${esc(exam.title)}</div>
    <div class="omr-head"><h1>${esc(exam.title)}</h1>
      <div class="small muted">${exam.items} سؤال اختيار · ${exam.models.length === 1 ? 'نموذج واحد' : exam.models.length + ' نماذج (' + exam.models.map(m => m.label).join('، ') + ')'}
        · درجة السؤال ${fmt(exam.mcqMark)}${exam.essayMax ? ` · المقالي من ${fmt(exam.essayMax)}` : ''}${exam.sections.length ? ' · الشعب: ' + exam.sections.map(esc).join('، ') : ''}
        · ${exam.status === 'open' ? '<span class="badge ok">مفتوح</span>' : '<span class="badge">مغلق</span>'}</div></div>
    <nav class="seg omr-tabs no-print">${tabs.map(([k, t]) => `<a href="#/omr/${id}/${k}" class="btn${k === tab ? ' on' : ''}">${esc(t)}</a>`).join('')}</nav>
    <div id="omr-body"></div>`;
  const body = $app.querySelector('#omr-body');
  const c = { ...ctx, exam, body, reload: () => pageOmrExam(ctx, id, tab) };
  if (tab === 'scan') {
    if (exam.status !== 'open') { body.innerHTML = '<div class="notice">الاختبار مغلق؛ أعد فتحه من «أوراق الإجابة» لمواصلة المسح.</div>'; return; }
    return mountScanner(body, { ...ctx, exam });
  }
  if (tab === 'review') return tabReview(c);
  if (tab === 'results') return tabResults(c);
  if (tab === 'paper') return tabPaper(c);
  return tabSheets(c);
}

// ---------- ورقة الأسئلة المحفوظة مع الاختبار ----------
async function tabPaper(c) {
  const { api, esc, exam, body, toast, fail, $app } = c;
  const snap = await api('/omr/paper?id=' + exam.id);
  if (!body.isConnected) return;
  if (!snap) {
    body.innerHTML = `<div class="notice">هذا الاختبار حُفظ قبل إتاحة حفظ ورقة الأسئلة معه، فلا توجد نسخة منها هنا.
      لإعادة إنشائها بالأسئلة نفسها: افتح «منشئ الاختبارات» بالإعدادات نفسها و«رقم الاختيار» نفسه${exam.seed ? ` (${esc(String(exam.seed))})` : ''}.</div>`;
    return;
  }
  body.innerHTML = `<p class="small muted no-print">ورقة الأسئلة كما حُفظت مع الاختبار (${exam.models.length === 1 ? 'نموذج واحد' : exam.models.length + ' نماذج'})، بالترتيب والبدائل والمفتاح الذي يُصحَّح به آليًا.</p>`;
  // حاوية الطباعة مباشرة تحت main لتعمل قواعد طباعة الاختبار نفسها
  $app.querySelector('#x-output')?.remove();
  const out = Object.assign(document.createElement('div'), { id: 'x-output' });
  $app.append(out);
  mountPapers(out, { exam: examFromSnapshot(snap), header: snap.header || {}, opts: optsFromSnapshot(snap), hasAnswers: true, esc, toast, fail });
}

// ---------- أوراق الإجابة ----------
function tabSheets(c) {
  const { api, esc, exam, body, toast, fail, reload } = c;
  const roster = exam.roster;
  const noCode = roster.filter(s => !s.code).length;
  const label = i => exam.models.find(m => m.index === i)?.label || '?';
  // حجم الورقة: A4 كاملة، أو نصف صفحة (طالبان في الصفحة، أي عدد من الأسئلة)، أو ربع صفحة (أربعة طلاب) إن اتسع لعدد الأسئلة
  const sizeSelect = (id, kind) => {
    const ok = quarterFits(exam, kind), max = kind === 'unified' ? 20 : 26;
    return `<div><label for="${id}">حجم الورقة</label><select id="${id}">
      <option value="a4">صفحة A4 كاملة لكل طالب</option>
      <option value="half">نصف صفحة: طالبان في الصفحة</option>
      <option value="quarter" ${ok ? 'selected' : 'disabled'}>ربع صفحة: 4 طلاب في الصفحة${ok ? '' : ` (حتى ${max} سؤالًا)`}</option></select></div>`;
  };
  const sheetMode = size => ({ quarter: 'quad', half: 'half' }[size] || 'sheet');
  body.innerHTML = `
    <div class="grid2">
      <section class="card">${ttl('user', 'ورقة شخصية لكل طالب', 'h3', 24)}
        <p class="small muted">باسم الطالب ونموذجه ورمز QR؛ لا يحتاج الطالب إلى تظليل رقمه. يُوزَّع النموذج على الطالب بحسب ورقته.</p>
        <div class="form-grid"><div><label for="omr-dist">توزيع النماذج</label><select id="omr-dist"><option value="0">بالتناوب حسب الترتيب</option>
          ${exam.models.map(m => `<option value="${m.index}">النموذج (${esc(m.label)}) للجميع</option>`).join('')}</select></div>${sizeSelect('omr-size-p', 'personal')}</div>
        <div class="actions"><button type="button" class="primary" id="omr-print-p">طباعة أوراق المحددين</button><button type="button" id="omr-issue">إصدار دون طباعة</button></div>
        <p class="small muted">الطباعة تُصدر تلقائيًا أوراقًا لمن ليست له ورقة. أوراق نصف الصفحة وربعها تُقص على الخطوط المتقطعة قبل التوزيع، وتُصوَّر كل ورقة وحدها.</p>
      </section>
      <section class="card">${ttl('print', 'ورقة موحدة', 'h3', 24)}
        <p class="small muted">ورقة واحدة للجميع: يظلل الطالب أرقام اسم المستخدم بعد st (مثل st12345 ← 12345) ورمز نموذجه.${noCode ? ` <b>${noCode} طالب اسمه لا يطابق هذا النمط: اطبع لهم ورقة شخصية.</b>` : ''}</p>
        <div class="form-grid"><div><label for="omr-copies">عدد النسخ</label><input id="omr-copies" type="number" min="1" max="300" value="${Math.max(1, roster.length)}"></div>${sizeSelect('omr-size-u', 'unified')}</div>
        <div class="actions"><button type="button" id="omr-print-u">طباعة الورقة الموحدة</button><button type="button" id="omr-print-codes">طباعة أسماء المستخدمين</button></div>
      </section>
    </div>
    <section class="card" style="margin-top:1rem">
      <div class="actions" style="justify-content:space-between"><h3 style="margin:0">طلاب الاختبار (${roster.length})</h3>
        <span><button type="button" id="omr-keys">طباعة مفاتيح النماذج</button>
        ${exam.status === 'open' ? '<button type="button" id="omr-close">إغلاق الاختبار</button>' : '<button type="button" id="omr-open">إعادة فتح الاختبار</button>'}
        <button type="button" class="danger" id="omr-del">حذف الاختبار</button></span></div>
      ${roster.length ? `<table class="list omr-stack"><thead><tr><th><input type="checkbox" id="omr-all" aria-label="تحديد الكل" checked></th><th>الطالب</th><th>الشعبة</th><th>اسم المستخدم</th><th>الورقة الشخصية</th><th>الدرجة</th></tr></thead><tbody>
        ${roster.map(s => `<tr><td data-check><input type="checkbox" data-st="${s.id}" checked aria-label="${esc(s.name)}"></td><td data-head>${esc(s.name)}</td><td data-label="الشعبة">${esc(s.section || '')}</td>
          <td data-label="اسم المستخدم"><span><span class="omr-code">${esc(s.username || '—')}</span>${s.code ? '' : ' <span class="badge warn">ورقة شخصية فقط</span>'}</span></td>
          <td data-label="الورقة الشخصية">${s.sheet ? `<span>النموذج (${esc(label(s.sheet.model))}) · ورقة ${s.sheet.id} <button type="button" class="link small" data-void="${s.sheet.id}">إلغاء</button></span>` : '<span class="muted">—</span>'}</td>
          <td data-label="الدرجة">${s.result ? fmt(s.result.score) : '<span class="muted">—</span>'}</td></tr>`).join('')}</tbody></table>`
        : '<div class="empty">لا يوجد طلاب في هذا الاختبار: يلزم أن يكونوا من طلابك المسندين، ومسجلين في المقرر، ومن الشعب المحددة.</div>'}
      <p class="small muted">القالب ${TEMPLATE}. اطبع على ورق A4. في iPhone وiPad تُصغَّر الورقة قليلًا لتتسع لهوامش Safari، ولا يؤثر ذلك على القراءة.</p>
    </section>`;
  const $ = s => body.querySelector(s);
  const selected = () => [...body.querySelectorAll('[data-st]:checked')].map(i => i.dataset.st);
  $('#omr-all')?.addEventListener('change', e => body.querySelectorAll('[data-st]').forEach(i => { i.checked = e.target.checked; }));
  const busy = async (b, fn) => { if (b.disabled) return; b.disabled = true; try { await fn(); } catch (e) { fail(e); } finally { b.disabled = false; } };

  $('#omr-issue').onclick = e => busy(e.currentTarget, async () => {
    const ids = selected();
    if (!ids.length) return toast('حدد طالبًا واحدًا على الأقل', true);
    await api('/omr/issue', { method: 'POST', body: { exam: exam.id, students: ids, model: Number($('#omr-dist').value) } });
    toast('صدرت الأوراق'); reload();
  });
  $('#omr-print-p').onclick = e => busy(e.currentTarget, async () => {
    const ids = new Set(selected());
    if (!ids.size) return toast('حدد طالبًا واحدًا على الأقل', true);
    let list = roster.filter(s => ids.has(s.id));
    // من ليست له ورقة سارية تُصدر له الآن (الصادرة سابقًا تبقى كما هي)
    if (list.some(s => !s.sheet)) {
      if (exam.status !== 'open') return toast('الاختبار مغلق: أعد فتحه لإصدار أوراق جديدة', true);
      const fresh = await api('/omr/issue', { method: 'POST', body: { exam: exam.id, students: [...ids], model: Number($('#omr-dist').value) } });
      list = fresh.filter(s => ids.has(s.id) && s.sheet);
    }
    const size = $('#omr-size-p').value, qrcode = await loadQrGenerator();
    await printPages(list.map(s => sheetSvg({ exam, kind: 'personal', sheet: s.sheet, student: s, qrcode, size })), { mode: sheetMode(size) });
    if (list.length !== roster.filter(s => ids.has(s.id) && s.sheet).length) reload();
  });
  $('#omr-print-u').onclick = e => busy(e.currentTarget, async () => {
    const n = Math.min(300, Math.max(1, Number($('#omr-copies').value) || 1));
    const size = $('#omr-size-u').value, one = sheetSvg({ exam, kind: 'unified', size });
    await printPages(Array.from({ length: n }, () => one), { mode: sheetMode(size) });
  });
  $('#omr-print-codes').onclick = e => busy(e.currentTarget, async () => {
    await printPages([codesListHtml(exam, roster)]);
  });
  $('#omr-keys').onclick = () => printPages(exam.models.map(m => `<div class="omr-keypage"><h2>${esc(exam.title)} — مفتاح النموذج (${esc(m.label)})</h2>
    <table><tbody>${Array.from({ length: Math.ceil(m.items.length / 10) }, (_, r) => {
      const s = m.items.slice(r * 10, r * 10 + 10);
      return `<tr><th>السؤال</th>${s.map(it => `<th>${it.position}</th>`).join('')}</tr><tr><th>الإجابة</th>${s.map(it => `<td>${LETTERS[it.correct - 1]}</td>`).join('')}</tr>`;
    }).join('')}</tbody></table></div>`));
  body.querySelectorAll('[data-void]').forEach(b => b.onclick = () => busy(b, async () => {
    if (!confirm('إلغاء هذه الورقة؟ لن تُقبل إذا مُسحت، ويمكن إصدار ورقة بديلة.')) return;
    await api('/omr/void-sheet', { method: 'POST', body: { id: Number(b.dataset.void) } }); reload();
  }));
  $('#omr-close')?.addEventListener('click', e => busy(e.currentTarget, async () => { await api('/omr/status', { method: 'POST', body: { exam: exam.id, status: 'closed' } }); reload(); }));
  $('#omr-open')?.addEventListener('click', e => busy(e.currentTarget, async () => { await api('/omr/status', { method: 'POST', body: { exam: exam.id, status: 'open' } }); reload(); }));
  $('#omr-del')?.addEventListener('click', e => busy(e.currentTarget, async () => {
    if (await deleteExam(api, toast, exam)) location.hash = '#/omr';
  }));
}

// ---------- المراجعة البشرية ----------
async function tabReview(c) {
  const { api, esc, exam, body, toast, fail, reload } = c;
  const list = await api('/omr/review?id=' + exam.id);
  if (!list.length) { body.innerHTML = '<div class="empty">لا توجد أوراق بانتظار المراجعة.</div>'; return; }
  const model = i => exam.models.find(m => m.index === i);
  const max = exam.items * exam.mcqMark;
  // درجة القراءة بعد تصحيح المعلم (المزدوج والملتبس والفارغ لا تُحسب)
  const scoreOf = (m, ans) => (m ? m.items.reduce((t, it, i) => t + (Number(ans[i]) === it.correct ? 1 : 0), 0) * exam.mcqMark : null);
  const card = s => {
    const m = model(s.model) || exam.models[0];
    return `<section class="card omr-rev" data-scan="${s.id}">
      <div class="omr-rev-grid">
        <div>${s.crop ? `<img class="omr-crop" src="${esc(s.crop)}" alt="صورة الورقة">` : '<div class="empty small">لا توجد صورة</div>'}</div>
        <div>
          <div>${s.reasons.map(k => `<span class="badge warn">${esc(REASONS[k] || k)}</span>`).join(' ')}</div>
          <div class="form-grid" style="margin-top:.6rem">
            <div><label>الطالب</label><select data-f="student"><option value="">— اختر —</option>${exam.roster.map(r => `<option value="${r.id}" ${r.id === s.student ? 'selected' : ''}>${esc(r.name)}${r.username ? ' · ' + r.username : ''}</option>`).join('')}</select>
              ${s.code && !s.student ? `<div class="small muted">اسم المستخدم المقروء: ${esc(usernameOf(s.code))}</div>` : ''}</div>
            <div><label>النموذج</label><select data-f="model"><option value="">— اختر —</option>${exam.models.map(x => `<option value="${x.index}" ${x.index === s.model ? 'selected' : ''}>(${esc(x.label)})</option>`).join('')}</select></div>
          </div>
          <div class="omr-edit">${s.answers.map((a, i) => {
            const n = Math.max(...exam.models.map(x => x.items[i].n));
            return `<label class="${a < 0 ? 'q-flag' : ''}"><i>${i + 1}</i><select data-a="${i}" aria-label="السؤال ${i + 1}">
              ${a < -1 ? `<option value="" selected>${esc(answerText(a))} ←</option>` : ''}<option value="0" ${a === 0 ? 'selected' : ''}>فارغ</option><option value="-1" ${a === -1 ? 'selected' : ''}>مزدوج (خطأ)</option>
              ${Array.from({ length: n }, (_, k) => `<option value="${k + 1}" ${a === k + 1 ? 'selected' : ''}>${LETTERS[k]}</option>`).join('')}</select></label>`;
          }).join('')}</div>
          ${s.existing ? `<div class="omr-cmp">
            <div><span class="small muted">الدرجة المعتمدة${s.existing.model ? ` · النموذج (${esc(model(s.existing.model)?.label || '?')})` : ''}</span><b>${fmt(s.existing.score)} / ${fmt(max)}</b></div>
            <div><span class="small muted">هذه القراءة (تتحدث مع التصحيح)</span><b><span data-new>${s.newScore == null ? '—' : fmt(s.newScore)}</span> / ${fmt(max)}</b></div></div>` : ''}
          <label>ملاحظة</label><input data-f="note" maxlength="300" placeholder="اختياري">
          <div class="actions">${s.existing
            ? '<button type="button" class="primary" data-act="approve" data-replace="1">استبدال بالقراءة الجديدة</button><button type="button" data-act="reject" data-keep="1">الاحتفاظ بالدرجة السابقة</button>'
            : '<button type="button" class="primary" data-act="approve">اعتماد</button><button type="button" class="danger" data-act="reject">رفض الورقة</button>'}</div>
          <div class="small muted">${esc(new Date(s.scannedAt).toLocaleString('ar-SA'))}${m ? '' : ''}</div>
        </div>
      </div></section>`;
  };
  body.innerHTML = `<p class="small muted">راجع كل ورقة بالصورة، وصحّح القراءة إن لزم ثم اعتمدها؛ أو ارفضها (مثل ورقة لطالب ليس من طلابك). كل اعتماد يُسجَّل باسمك.</p>${list.map(card).join('')}`;
  body.querySelectorAll('.omr-rev').forEach(el => {
    const nw = el.querySelector('[data-new]');
    if (nw) el.addEventListener('change', () => {
      const v = scoreOf(model(Number(el.querySelector('[data-f="model"]').value)), [...el.querySelectorAll('[data-a]')].map(x => x.value));
      nw.textContent = v == null ? '—' : fmt(v);
    });
  });
  body.querySelectorAll('.omr-rev').forEach(el => el.querySelectorAll('[data-act]').forEach(b => b.onclick = async () => {
    if (b.disabled) return;
    const get = k => el.querySelector(`[data-f="${k}"]`);
    const p = { note: get('note').value.trim() || (b.dataset.keep ? 'الاحتفاظ بالدرجة السابقة' : '') };
    if (b.dataset.act === 'approve') {
      const ans = [...el.querySelectorAll('[data-a]')].map(s => s.value);
      if (ans.some(v => v === '')) return toast('حدد إجابة أو «فارغ» لكل سؤال معلَّم', true);
      if (!get('student').value || !get('model').value) return toast('حدد الطالب والنموذج', true);
      Object.assign(p, { student: get('student').value, model: Number(get('model').value), answers: ans.map(Number), replace: !!b.dataset.replace });
    }
    b.disabled = true;
    try { await api('/omr/resolve', { method: 'POST', body: { scan: el.dataset.scan, action: b.dataset.act, p } }); toast(b.dataset.replace ? 'استُبدلت الدرجة' : b.dataset.keep ? 'احتُفظ بالدرجة السابقة' : b.dataset.act === 'approve' ? 'اعتُمدت' : 'رُفضت'); reload(); }
    catch (e) { fail(e); b.disabled = false; }
  }));
}

// ---------- النتائج وتحليل الأسئلة ----------
export function itemAnalysis(data) {
  const res = data.results, n = res.length;
  const sorted = [...res].sort((a, b) => b.score - a.score), k = Math.max(1, Math.round(n * 0.27));
  const upper = new Set(sorted.slice(0, k).map(r => r.id)), lower = new Set(sorted.slice(-k).map(r => r.id));
  return data.questions.map(q => {
    const rows = res.map(r => ({ r, it: r.items.find(x => x[0] === q.id) })).filter(x => x.it);
    const correct = rows.filter(x => x.it[2]).length;
    const dist = Array.from({ length: (q.options || []).length }, (_, o) => rows.filter(x => x.it[1] === o).length);
    const blank = rows.filter(x => x.it[1] == null).length;
    const pU = rows.filter(x => upper.has(x.r.id)), pL = rows.filter(x => lower.has(x.r.id));
    const disc = n >= 10 ? pU.filter(x => x.it[2]).length / Math.max(1, pU.length) - pL.filter(x => x.it[2]).length / Math.max(1, pL.length) : null;
    return { q, n: rows.length, correct, p: rows.length ? correct / rows.length : 0, dist, blank, disc };
  });
}

async function tabResults(c, pre = null) {
  const { api, esc, exam, body, toast, fail, reload } = c;
  const data = pre || await api('/omr/results?id=' + exam.id);
  // تصفية بالشعبة: الجدول والإحصاءات والتصدير والطباعة كلها للشعبة المختارة
  const secs = [...new Set([...data.results.map(r => r.section || ''), ...(exam.roster || []).map(s => s.section || '')])].filter(Boolean).sort((a, b) => a.localeCompare(b, 'ar', { numeric: true }));
  const sec = secs.includes(c.sec) ? c.sec : '';
  const res = sec ? data.results.filter(r => (r.section || '') === sec) : data.results, max = exam.items * exam.mcqMark;
  const missing = exam.roster ? exam.roster.filter(s => !data.results.some(r => r.student === s.id) && (!sec || (s.section || '') === sec)).map(s => s.name) : data.missing;
  const label = i => data.models.find(m => m.index === i)?.label || '?';
  const scores = res.map(r => Number(r.score));
  const mean = scores.length ? scores.reduce((a, b) => a + b, 0) / scores.length : 0;
  const ia = itemAnalysis(data);
  body.innerHTML = `
    <div class="omr-stats">
      <div class="card"><b>${res.length}</b><span>درجة مرصودة</span></div>
      <div class="card"><b>${missing.length}</b><span>لم تُرصد</span></div>
      <div class="card"><b>${fmt(mean)}</b><span>المتوسط من ${fmt(max)}</span></div>
      <div class="card"><b>${scores.length ? fmt(Math.max(...scores)) + ' / ' + fmt(Math.min(...scores)) : '—'}</b><span>الأعلى / الأدنى</span></div>
    </div>
    <section class="card"><div class="actions" style="justify-content:space-between"><h3 style="margin:0">درجات الطلاب${sec ? ` — الشعبة ${esc(sec)}` : ''}</h3>
      <span class="actions">${secs.length > 1 ? `<select id="omr-sec" aria-label="الشعبة"><option value="">كل الشعب</option>${secs.map(x => `<option value="${esc(x)}"${x === sec ? ' selected' : ''}>الشعبة ${esc(x)}</option>`).join('')}</select>` : ''}
        <button type="button" id="omr-xlsx">تصدير Excel</button><button type="button" id="omr-print-res">طباعة الدرجات</button>
        ${exam.results || exam.review ? '<button type="button" class="danger" id="omr-clear">حذف جميع النتائج وإعادة التصحيح</button>' : ''}</span></div>
      ${res.length ? `<table class="list omr-stack"><thead><tr><th>الطالب</th><th>الشعبة</th><th>النموذج</th><th>الاختيار (من ${fmt(max)})</th>${exam.essayMax ? `<th>المقالي (من ${fmt(exam.essayMax)})</th><th>المجموع</th>` : ''}<th>الرصد</th><th>ملاحظات</th><th></th></tr></thead><tbody>
        ${res.map(r => `<tr><td data-head>${esc(r.name)}</td><td data-label="الشعبة">${esc(r.section || '')}</td><td data-label="النموذج">(${esc(label(r.model))})</td><td data-label="الاختيار من ${fmt(max)}"><span><b>${fmt(r.score)}</b> <span class="small muted">${r.nCorrect}/${exam.items}</span></span></td>
          ${exam.essayMax ? `<td data-label="المقالي من ${fmt(exam.essayMax)}"><input type="number" class="omr-essay" data-essay="${r.id}" min="0" max="${exam.essayMax}" step="0.25" value="${r.essay ?? ''}" aria-label="درجة المقالي"></td><td data-label="المجموع">${r.essay == null ? '—' : fmt(Number(r.score) + Number(r.essay))}</td>` : ''}
          <td data-label="الرصد">${r.method === 'auto' ? '<span class="badge ok">آلي</span>' : '<span class="badge info">بعد المراجعة</span>'}</td>
          <td class="small" data-label="ملاحظات"><span>${sheetNotes(r.answers).map(esc).join('<br>') || '<span class="muted">—</span>'}</span></td>
          <td class="nowrap" data-act><button type="button" class="link small" data-sheet="${r.id}">${r.image ? 'عرض الورقة' : 'الإجابات'}</button><span class="omr-sep"> · </span><button type="button" class="link small" data-voidr="${r.id}">إلغاء</button></td></tr>`).join('')}</tbody></table>` : '<div class="empty">لا توجد درجات مرصودة بعد.</div>'}
      ${missing.length ? `<p class="small muted">لم تُرصد درجة: ${missing.map(esc).join('، ')}</p>` : ''}
    </section>
    ${res.length ? `<section class="card" style="margin-top:1rem">${ttl('chart', 'تحليل الأسئلة', 'h3', 24)}
      <p class="small muted">يجمع النماذج كلها على السؤال الأصلي في البنك. السهولة = نسبة الإجابة الصحيحة. التمييز = الفرق بين أعلى 27% وأدنى 27% (يظهر من 10 طلاب فأكثر). البدائل بترتيبها الأصلي في البنك، والصحيح بخط عريض.</p>
      <div class="table-scroll"><table class="list omr-ia"><thead><tr><th>#</th><th>السؤال</th><th>السهولة</th><th>التمييز</th><th>البدائل</th><th>فارغ</th></tr></thead><tbody>
        ${ia.map((x, i) => `<tr class="${x.p < 0.3 || (x.disc != null && x.disc < 0.2) ? 'omr-weak' : ''}"><td>${i + 1}</td>
          <td class="omr-stem">${esc(x.q.stem.slice(0, 140))}${x.q.stem.length > 140 ? '…' : ''}<div class="small muted">${esc(x.q.objective || '')} · المواضع: ${Object.entries(x.q.positions).map(([m, p]) => `(${esc(label(Number(m)))}) ${p}`).join('، ')}</div></td>
          <td>${pct(x.correct, x.n)}%</td><td>${x.disc == null ? '—' : x.disc.toFixed(2)}</td>
          <td>${x.dist.map((d, o) => `<span class="${o === x.q.correct ? 'omr-right' : ''}">${LETTERS[o]} ${pct(d, x.n)}%</span>`).join(' ')}</td><td>${pct(x.blank, x.n)}%</td></tr>`).join('')}
      </tbody></table></div></section>` : ''}`;
  body.querySelectorAll('[data-essay]').forEach(inp => inp.onchange = async () => {
    try {
      const score = inp.value === '' ? null : Number(inp.value);
      await api('/omr/essay', { method: 'POST', body: { id: Number(inp.dataset.essay), score } });
      const r = data.results.find(x => x.id === Number(inp.dataset.essay)); if (r) r.essay = score; // للتصدير وعدّ ما سيُحذف
      toast('حُفظت درجة المقالي');
    } catch (e) { fail(e); }
  });
  body.querySelectorAll('[data-voidr]').forEach(b => b.onclick = async () => {
    const reason = prompt('سبب إلغاء الدرجة (مثل إعادة المسح):');
    if (!reason) return;
    try { await api('/omr/void-result', { method: 'POST', body: { id: Number(b.dataset.voidr), reason } }); toast('أُلغيت الدرجة؛ يمكن مسح الورقة من جديد'); reload(); }
    catch (e) { fail(e); }
  });
  // ورقة الطالب كما صُوّرت وقُرئت، مع إحالتها للمراجعة إن رغب المعلم في تعديل القراءة
  body.querySelectorAll('[data-sheet]').forEach(b => b.onclick = async () => {
    if (b.disabled) return; b.disabled = true;
    try {
      const sh = await api('/omr/sheet?id=' + b.dataset.sheet), r = res.find(x => x.id === Number(b.dataset.sheet));
      const m = exam.models.find(x => x.index === sh.model), notes = sheetNotes(sh.answers);
      const dlg = c.dialog(`ورقة ${r?.name || 'الطالب'} — ${fmt(sh.score)} من ${fmt(sh.max)}`, `
        ${notes.length ? `<div class="notice">${notes.map(esc).join(' · ')}</div>` : ''}
        ${sh.crop ? `<img class="omr-crop omr-crop-big" src="${esc(sh.crop)}" alt="صورة ورقة الطالب">` : '<p class="small muted">لا توجد صورة محفوظة لهذه الورقة (مُسحت قبل إتاحة حفظ الصور).</p>'}
        <p class="small muted">النموذج (${esc(m?.label || '?')}) · ${sh.method === 'auto' ? 'رُصدت آليًا' : 'رُصدت بعد المراجعة'}${sh.scannedAt ? ' · ' + esc(new Date(sh.scannedAt).toLocaleString('ar-SA')) : ''}</p>
        <div class="omr-ans">${sh.answers.map((a, i) => {
          const ok = m && a === m.items[i].correct;
          return `<span class="${a < 0 || a === 0 ? 'q-flag' : ok ? 'q-ok' : 'q-bad'}" title="${ok ? 'صحيحة' : 'خطأ'}"><i>${i + 1}</i>${esc(answerText(a))}${m && !ok ? ` <small>(${LETTERS[m.items[i].correct - 1]})</small>` : ''}</span>`;
        }).join('')}</div>`,
        exam.status === 'open' && !sh.reviewing ? '<button type="button" class="primary" data-reopen>إحالة للمراجعة لتعديل القراءة</button>'
          : sh.reviewing ? '<a class="btn" href="#/omr/' + exam.id + '/review">الورقة في المراجعة</a>' : '');
      dlg.querySelector('[data-reopen]')?.addEventListener('click', async () => {
        try { await api('/omr/reopen', { method: 'POST', body: { id: sh.id } }); dlg.close(); toast('أُحيلت الورقة للمراجعة؛ تبقى الدرجة الحالية حتى تعتمد التعديل'); location.hash = `#/omr/${exam.id}/review`; }
        catch (e) { fail(e); }
      });
    } catch (e) { fail(e); } finally { b.disabled = false; }
  });
  body.querySelector('#omr-sec')?.addEventListener('change', e => tabResults({ ...c, sec: e.target.value }, data));
  body.querySelector('#omr-print-res').onclick = () => {
    const h = exam.header || {}, total = r => (exam.essayMax && r.essay != null ? Number(r.score) + Number(r.essay) : null);
    const list = [...res].sort((a, b) => (a.section || '').localeCompare(b.section || '', 'ar', { numeric: true }) || a.name.localeCompare(b.name, 'ar'));
    printPages([`<div class="omr-keypage omr-respage"><h2>${esc(exam.title)} — كشف الدرجات${sec ? ` — الشعبة ${esc(sec)}` : ''}</h2>
      <p>${[h.school, h.subject, h.grade].filter(Boolean).map(esc).join(' · ')}</p>
      <table><thead><tr><th>م</th><th>الطالب</th><th>الشعبة</th><th>النموذج</th><th>الاختيار (من ${fmt(max)})</th>${exam.essayMax ? `<th>المقالي (من ${fmt(exam.essayMax)})</th><th>المجموع</th>` : ''}<th>ملاحظات</th></tr></thead><tbody>
      ${list.map((r, i) => `<tr><td>${i + 1}</td><td style="text-align:right">${esc(r.name)}</td><td>${esc(r.section || '')}</td><td>${esc(label(r.model))}</td><td>${fmt(r.score)}</td>
        ${exam.essayMax ? `<td>${r.essay == null ? '' : fmt(r.essay)}</td><td>${total(r) == null ? '' : fmt(total(r))}</td>` : ''}<td style="font-size:9pt">${sheetNotes(r.answers).map(esc).join('<br>')}</td></tr>`).join('')}</tbody></table>
      <p>عدد الطلاب ${list.length} · المتوسط ${fmt(mean)} من ${fmt(max)}${missing.length ? ` · لم تُرصد: ${missing.map(esc).join('، ')}` : ''}</p></div>`]);
  };
  const exportXlsx = async (res, sec) => {
    try {
      const XLSX = await loadXlsx();
      const head = ['الطالب', 'الشعبة', 'اسم المستخدم', 'النموذج', 'الاختيار من متعدد', 'من', ...(exam.essayMax ? ['المقالي', 'المجموع'] : []), 'الرصد', 'ملاحظات'];
      const rows = res.map(r => [r.name, r.section || '', r.username || usernameOf(r.code), label(r.model), Number(r.score), max,
        ...(exam.essayMax ? [r.essay ?? '', r.essay == null ? '' : Number(r.score) + Number(r.essay)] : []), r.method === 'auto' ? 'آلي' : 'بعد المراجعة', sheetNotes(r.answers).join(' · ')]);
      const items = [['#', 'السؤال', 'السهولة %', 'التمييز', ...LETTERS.slice(0, 4).map(l => l + ' %'), 'فارغ %'],
        ...ia.map((x, i) => [i + 1, x.q.stem, pct(x.correct, x.n), x.disc == null ? '' : +x.disc.toFixed(2), ...[0, 1, 2, 3].map(o => (o < x.dist.length ? pct(x.dist[o], x.n) : '')), pct(x.blank, x.n)])];
      const wb = XLSX.utils.book_new(); wb.Workbook = { Views: [{ RTL: true }] };
      XLSX.utils.book_append_sheet(wb, XLSX.utils.aoa_to_sheet([head, ...rows]), 'الدرجات');
      XLSX.utils.book_append_sheet(wb, XLSX.utils.aoa_to_sheet(items), 'تحليل الأسئلة');
      XLSX.writeFile(wb, `itqan-omr-${exam.id}${sec ? '-section-' + sec.replace(/[^\w-]/g, '') : ''}.xlsx`);
    } catch (e) { fail(e); }
  };
  body.querySelector('#omr-xlsx').onclick = () => exportXlsx(res, sec);
  body.querySelector('#omr-clear')?.addEventListener('click', () => clearResults(c, {
    essays: data.results.filter(r => r.essay != null).length, exportAll: () => exportXlsx(data.results, '') }));
}
