// طابور المسح على الجهاز (IndexedDB): إن انقطع الإنترنت أثناء المسح تُحفظ القراءة هنا وتُرسل تلقائيًا عند عودته.
// كل قراءة تحمل معرّفًا ثابتًا (UUID) فإعادة إرسالها لا تكررها في قاعدة البيانات (omr_submit_scan يعيد النتيجة المحفوظة).
// الطابور مفصول لكل حساب: لا يرسل حساب قراءات حساب آخر على الجهاز نفسه.
const DB = 'itqan-omr', STORE = 'queue';
let dbp = null;
function db() {
  dbp ||= new Promise((resolve, reject) => {
    const r = indexedDB.open(DB, 1);
    r.onupgradeneeded = () => { const s = r.result.createObjectStore(STORE, { keyPath: 'id' }); s.createIndex('owner', 'owner'); };
    r.onsuccess = () => resolve(r.result);
    r.onerror = () => { dbp = null; reject(r.error); };
  });
  return dbp;
}
const tx = async (mode, fn) => {
  const d = await db();
  return new Promise((resolve, reject) => {
    const t = d.transaction(STORE, mode), s = t.objectStore(STORE);
    const out = fn(s);
    t.oncomplete = () => resolve(out?.result ?? out);
    t.onerror = () => reject(t.error);
  });
};

export const enqueue = (owner, payload) => tx('readwrite', s => s.put({ id: payload.id, owner, exam: payload.exam, payload, at: Date.now(), error: null }));
export const pending = owner => tx('readonly', s => s.index('owner').getAll(owner));
export const remove = id => tx('readwrite', s => s.delete(id));
const markError = (rec, error) => tx('readwrite', s => s.put({ ...rec, error }));

// خطأ مؤقت (شبكة أو ازدحام): تبقى القراءة في الطابور. خطأ دائم (مثل اختبار مغلق): تبقى ومعها سببه ليراها المعلم.
export const isTransient = e => !e?.status || e.status === 503 || /fetch|network|NetworkError|Load failed/i.test(e?.message || '');

let flushing = null, held = false;
export function flush(owner, send, onResult) {
  if (held) return Promise.resolve(0);
  flushing ||= (async () => {
    let sent = 0;
    try {
      for (const rec of await pending(owner)) {
        if (rec.error) continue;
        try { const r = await send(rec.payload); await remove(rec.id); sent++; onResult?.(rec.payload, r); }
        catch (e) { if (isTransient(e)) break; await markError(rec, e.message || 'تعذر الإرسال'); }
      }
    } finally { flushing = null; }
    return sent;
  })();
  return flushing;
}

// حذف نتائج اختبار لإعادة تصحيحه: قراءاته المحفوظة على هذا الجهاز لو أُرسلت بعد الحذف لأعادت درجات قديمة.
// يُنتظر الإرسال الجاري ويُوقف الجديد أثناء الحذف، ولا تُمسح القراءات من الجهاز إلا بعد نجاحه على الخادم. تعيد نتيجة الحذف وعدد ما مُسح.
export async function clearExam(owner, exam, serverDelete) {
  held = true;
  try {
    await flushing?.catch(() => {});
    const result = await serverDelete();
    const mine = (await pending(owner).catch(() => [])).filter(x => x.exam === exam);
    for (const x of mine) await remove(x.id);
    return { result, removed: mine.length };
  } finally { held = false; }
}
