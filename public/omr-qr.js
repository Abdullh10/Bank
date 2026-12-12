// رمز QR لأوراق الإجابة الشخصية: التوليد للطباعة، والقراءة أثناء المسح.
// المكتبتان بإصدارين مثبتين تُحمَّلان عند الحاجة فقط (كما في مكتبتي Word و Excel):
//   qrcode-generator 1.4.4 (MIT) للتوليد، و jsQR 1.4.0 (Apache-2.0) للقراءة حين لا يوفر المتصفح BarcodeDetector.
// رمز QR تأكيد إضافي للهوية: الهوية تُقرأ أيضًا من شريط الرمز أسفل الورقة (مع CRC)، ويجب أن يتطابقا إن قُرئا معًا.
const GEN_URL = 'https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.js';
const READ_URL = 'https://cdn.jsdelivr.net/npm/jsqr@1.4.0/dist/jsQR.js';
const loading = {};
function loadScript(url, global) {
  if (window[global]) return Promise.resolve(window[global]);
  loading[url] ||= new Promise((resolve, reject) => {
    const sc = Object.assign(document.createElement('script'), { src: url, crossOrigin: 'anonymous', onload: () => resolve(window[global]),
      onerror: () => { loading[url] = null; reject(new Error('تعذر تحميل مكتبة رمز QR؛ تحقق من الإنترنت ثم أعد المحاولة')); } });
    document.head.append(sc);
  });
  return loading[url];
}
export const loadQrGenerator = () => loadScript(GEN_URL, 'qrcode');

// مربعات رمز QR داخل SVG (بالمليمتر): مسار واحد، مع هامش أبيض حوله يطبعه المستدعي
export function qrPath(qrcode, text, x, y, size) {
  const q = qrcode(0, 'M');
  q.addData(text); q.make();
  const n = q.getModuleCount(), m = size / n;
  let d = '';
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) if (q.isDark(r, c)) d += `M${(x + c * m).toFixed(3)} ${(y + r * m).toFixed(3)}h${m.toFixed(3)}v${m.toFixed(3)}h-${m.toFixed(3)}z`;
  return `<path d="${d}" fill="#000"/>`;
}

let detector;
// قراءة QR من إطار (canvas): BarcodeDetector الأصلي إن وُجد، وإلا jsQR. يعيد النص أو null (لا يرمي خطأ).
export async function decodeQr(canvas) {
  try {
    if ('BarcodeDetector' in window) {
      detector ||= new window.BarcodeDetector({ formats: ['qr_code'] });
      const codes = await detector.detect(canvas);
      if (codes.length) return codes[0].rawValue;
      return null;
    }
  } catch { /* نوع غير مدعوم: ننتقل إلى jsQR */ }
  try {
    const jsQR = await loadScript(READ_URL, 'jsQR');
    // تصغير الإطار الكبير يسرّع القراءة دون أن يضيع الرمز (30 مم على الورقة)
    const f = Math.min(1, 1200 / Math.max(canvas.width, canvas.height));
    const w = Math.round(canvas.width * f), h = Math.round(canvas.height * f);
    const c = Object.assign(document.createElement('canvas'), { width: w, height: h });
    const ctx = c.getContext('2d', { willReadFrequently: true });
    ctx.drawImage(canvas, 0, 0, w, h);
    const r = jsQR(ctx.getImageData(0, 0, w, h).data, w, h, { inversionAttempts: 'dontInvert' });
    return r ? r.data : null;
  } catch { return null; }
}
