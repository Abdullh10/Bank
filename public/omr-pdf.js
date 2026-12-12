// قراءة ملف PDF (أو صور متعددة) لأوراق إجابة مصوّرة: كل صفحة تُرسم في لوحة ثم تُقرأ بمحرك التصحيح.
// الصفحة قد تحمل ورقة كاملة (A4) أو ورقة ربع صفحة مصوّرة وحدها، أو أربع أوراق ربعية لم تُقصّ: تُجرّب الأرباع أيضًا.
const PDFJS = 'https://cdn.jsdelivr.net/npm/pdfjs-dist@4.10.38/legacy/build/';
let loading = null;

export function loadPdfJs() {
  loading ||= import(/* @vite-ignore */ PDFJS + 'pdf.min.mjs')
    .then(m => { m.GlobalWorkerOptions.workerSrc = PDFJS + 'pdf.worker.min.mjs'; return m; })
    .catch(() => { loading = null; throw new Error('تعذر تحميل قارئ ملفات PDF؛ تحقق من الإنترنت'); });
  return loading;
}

const isPdf = f => f.type === 'application/pdf' || /\.pdf$/i.test(f.name || '');

// عدد الصفحات المتوقع (للتقدم): صفحات كل PDF + صورة لكل ملف صورة
export async function countPages(files) {
  let n = 0;
  for (const f of files) {
    if (!isPdf(f)) { n++; continue; }
    const lib = await loadPdfJs();
    const doc = await lib.getDocument({ data: new Uint8Array(await f.arrayBuffer()) }).promise;
    n += doc.numPages; await doc.destroy();
  }
  return n;
}

// يُنتج لكل صفحة لوحة مرسومة بدقة كافية للقراءة (الضلع الأطول نحو longSide بكسل)
export async function* pages(files, { longSide = 2200 } = {}) {
  for (const f of files) {
    if (!isPdf(f)) {
      const bmp = await createImageBitmap(f);
      const s = Math.min(1, (longSide * 1.4) / Math.max(bmp.width, bmp.height));
      const c = Object.assign(document.createElement('canvas'), { width: Math.round(bmp.width * s), height: Math.round(bmp.height * s) });
      c.getContext('2d', { willReadFrequently: true }).drawImage(bmp, 0, 0, c.width, c.height);
      bmp.close?.();
      yield { file: f.name, page: 1, canvas: c };
      continue;
    }
    const lib = await loadPdfJs();
    const doc = await lib.getDocument({ data: new Uint8Array(await f.arrayBuffer()) }).promise;
    try {
      for (let i = 1; i <= doc.numPages; i++) {
        const pg = await doc.getPage(i);
        const v1 = pg.getViewport({ scale: 1 }), scale = longSide / Math.max(v1.width, v1.height), vp = pg.getViewport({ scale });
        const c = Object.assign(document.createElement('canvas'), { width: Math.round(vp.width), height: Math.round(vp.height) });
        const ctx = c.getContext('2d', { willReadFrequently: true });
        ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, c.width, c.height);
        await pg.render({ canvasContext: ctx, viewport: vp }).promise;
        pg.cleanup();
        yield { file: f.name, page: i, canvas: c };
      }
    } finally { await doc.destroy(); }
  }
}

// أرباع الصفحة (بتداخل بسيط) لصفحة فيها أربع أوراق ربعية غير مقصوصة
export function quadrants(canvas) {
  const w = canvas.width, h = canvas.height, ow = Math.round(w * 0.03), oh = Math.round(h * 0.03), out = [];
  for (const [x0, y0] of [[0, 0], [1, 0], [0, 1], [1, 1]]) {
    const sx = Math.max(0, x0 * (w / 2) - ow), sy = Math.max(0, y0 * (h / 2) - oh);
    const sw = Math.min(w - sx, w / 2 + ow * 2), sh = Math.min(h - sy, h / 2 + oh * 2);
    const c = Object.assign(document.createElement('canvas'), { width: Math.round(sw), height: Math.round(sh) });
    c.getContext('2d', { willReadFrequently: true }).drawImage(canvas, sx, sy, sw, sh, 0, 0, c.width, c.height);
    out.push(c);
  }
  return out;
}

export const imageOf = c => c.getContext('2d', { willReadFrequently: true }).getImageData(0, 0, c.width, c.height);
