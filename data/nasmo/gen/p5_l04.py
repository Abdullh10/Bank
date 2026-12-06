# الجزء 5، الدروس 4–6: العمليات الدورية (446–450) واختبر نفسك X وXI بأسلوب السؤال المطوَّر
import numpy as np
from qlib import *
from figlib import levels_png
g = sig
P = lambda *xs: ' · '.join(xs)
IMGDIR = '../../../public/qimg/nasmo/'
VS = 24.5

def k(x, unit='kJ/mol'):
    s = f'{x:.1f}'.rstrip('0').rstrip('.')
    return ('+' if x > 0 else '') + s.replace('-', '−') + ' ' + unit

def pc(x):
    assert 0 <= x <= 1.0000001, x
    return f'{g(x*100)}%'

def solve(A, b):
    x = np.linalg.solve(np.array(A, float), np.array(b, float))
    assert (x > 0).all(), x; return [float(v) for v in x]

# ================= 5-4 =================
L = []
hi = (-184.1 + 234.3)/2; so3 = 2*-297 - 198; bz = 1.5*-2601.8 - 0.5*-6542; lime = 78 + 100
L.append(XQ('446–447',
  ('(1) H₂ + Cl₂ → 2 HCl ‏(−184.1)؛ 2 HI(g) + Cl₂ → I₂(s) + 2 HCl ‏(−234.3). (2) S + O₂ → SO₂ ‏(−297)؛ 2 SO₂ + O₂ → 2 SO₃ ‏(−198). (3) 2 C₆H₆(l) + 15 O₂ → 12 CO₂ + 6 H₂O(l) ‏(−6542)؛ 2 C₂H₂ + 5 O₂ → 4 CO₂ + 2 H₂O(l) ‏(−2601.8). (4) CaO + H₂O(l) → Ca(OH)₂(aq) ‏(−78)؛ Ca(OH)₂(aq) + CO₂ → CaCO₃(s) + H₂O(l) ‏(−100). (كل القيم kJ/mol لما كُتب)',
   '(1) H₂ + Cl₂ → 2 HCl (−184.1); 2 HI(g) + Cl₂ → I₂(s) + 2 HCl (−234.3). (2) S + O₂ → SO₂ (−297); 2 SO₂ + O₂ → 2 SO₃ (−198). (3) 2 C₆H₆(l) + 15 O₂ → 12 CO₂ + 6 H₂O(l) (−6542); 2 C₂H₂ + 5 O₂ → 4 CO₂ + 2 H₂O(l) (−2601.8). (4) CaO + H₂O(l) → Ca(OH)₂(aq) (−78); Ca(OH)₂(aq) + CO₂ → CaCO₃(s) + H₂O(l) (−100). (all values kJ/mol as written)'),
  ('ما: حرارة تكوين HI(g)، وحرارة 2 S + 3 O₂ → 2 SO₃، وحرارة 3 C₂H₂ → C₆H₆(l)، وحرارة تكليس الجير CaCO₃ → CaO + CO₂؟', 'What are: ΔfH of HI(g), ΔH of 2 S + 3 O₂ → 2 SO₃, ΔH of 3 C₂H₂ → C₆H₆(l), and ΔH of lime kilning CaCO₃ → CaO + CO₂?'),
  P(k(hi), k(so3, 'kJ'), k(bz, 'kJ'), k(lime, 'kJ')),
  [(P(k(hi*2), k(so3, 'kJ'), k(bz, 'kJ'), k(lime, 'kJ')), 'في HI لم تُقسم النتيجة على 2، وحرارة التكوين لمول واحد.'),
   (P(k(hi), k(-297 - 198, 'kJ'), k(bz, 'kJ'), k(lime, 'kJ')), 'في SO₃ لم تُضرب معادلة SO₂ في 2.'),
   (P(k(hi), k(so3, 'kJ'), k(3*-2601.8 - -6542, 'kJ'), k(-lime, 'kJ')), 'في البنزين أُخذت المعادلتان دون ضبط المعاملات (3 بدل 3/2، و1 بدل ½)، وفي التكليس لم تُعكس الإشارة.')],
  ['(1) (الأولى) − (الثانية): $\\text{H}_2 + \\text{I}_2 \\to 2\\text{HI}$ ⇒ $-184.1 + 234.3 = +50.2$ ⇒ لكل مول +25.1 kJ.',
   f'(2) $2(-297) + (-198) = {so3}$ kJ. (3) $\\tfrac32$(الأسيتيلين) − $\\tfrac12$(البنزين): $1.5(-2601.8) + 3271 = {g(bz, 4)}$ kJ.',
   '(4) التكليس عكس مجموع المعادلتين: $-(-78 - 100) = +178$ kJ.'],
  diff='متوسط'))

hf = ((-704.5 - 1.5) - -106.9 + -484.0)/4; al = -1007.0 + 6*-167.1 + 645.5
L.append(XQ('448',
  ('(1) SiO₂(كوارتز) + 2 F₂ → SiF₄ + O₂ ‏(−704.5)؛ SiO₂(كريستوباليت) → SiO₂(كوارتز) ‏(−1.5)؛ SiO₂(كريستوباليت) + 4 HF → SiF₄ + 2 H₂O(g) ‏(−106.9)؛ 2 H₂ + O₂ → 2 H₂O(g) ‏(−484.0). (2) H₂ + Cl₂ → 2 HCl(g) ‏(−184.8)؛ ½H₂ + ½Cl₂ + aq → HCl(aq) ‏(−167.1)؛ 2 Al + 6 HCl(aq) → Al₂Cl₆(aq) + 3 H₂ ‏(−1007.0)؛ Al₂Cl₆(s) + aq → Al₂Cl₆(aq) ‏(−645.5). (kJ/mol)',
   '(1) SiO₂(quartz) + 2 F₂ → SiF₄ + O₂ (−704.5); SiO₂(cristobalite) → SiO₂(quartz) (−1.5); SiO₂(cristobalite) + 4 HF → SiF₄ + 2 H₂O(g) (−106.9); 2 H₂ + O₂ → 2 H₂O(g) (−484.0). (2) H₂ + Cl₂ → 2 HCl(g) (−184.8); ½H₂ + ½Cl₂ + aq → HCl(aq) (−167.1); 2 Al + 6 HCl(aq) → Al₂Cl₆(aq) + 3 H₂ (−1007.0); Al₂Cl₆(s) + aq → Al₂Cl₆(aq) (−645.5). (kJ/mol)'),
  ('ما حرارة تكوين HF(g) وAl₂Cl₆(s)؟', 'What are the heats of formation of HF(g) and Al₂Cl₆(s)?'),
  P(f'HF {k(hf)}', f'Al₂Cl₆ {k(al)}'),
  [(P(f'HF {k(hf*4)}', f'Al₂Cl₆ {k(al)}'), 'لم تُقسم حرارة 4 HF على 4.'),
   (P(f'HF {k(hf)}', f'Al₂Cl₆ {k(-1007.0 + 3*-184.8 + 645.5)}'), 'في Al₂Cl₆ استُعملت معادلة HCl(g) بدل HCl(aq).'),
   (P(f'HF {k(hf)}', f'Al₂Cl₆ {k(-1007.0 + 6*-167.1 - 645.5)}'), 'لم تُعكس معادلة ذوبان Al₂Cl₆؛ المطلوب الصلب فتُطرح حرارة الذوبان.')],
  ['(1) (1) + (2): SiO₂(ك) + 2 F₂ → SiF₄ + O₂ ‏(−706.0)؛ ناقص (3): $2\\text{F}_2 + 2\\text{H}_2\\text{O} \\to \\text{O}_2 + 4\\text{HF}$ ‏(−599.1).',
   f'زائد (4): $2\\text{{H}}_2 + 2\\text{{F}}_2 \\to 4\\text{{HF}}$ ‏({g(hf*4, 5)}) ⇒ لكل مول {k(hf)}.',
   f'(2) $2\\text{{Al}} + 3\\text{{Cl}}_2$: (3) + 6×(2) − (4) $= -1007.0 - 1002.6 + 645.5 = {g(al, 5)}$ kJ/mol (المعادلة الأولى غير لازمة).'],
  kind='حساب'))

nh = -34.4 - 72.6 - 51.0 - 16.6; ee = -377 + 2*-891 + 1412 + 572; kk = -436 + 16 + 336/2 + 56
FIG = '5-04-hess-nh4cl.png'
levels_png(IMGDIR + FIG, [(0, 0, 'NH₃(g) + HCl(g)'), (1, -34.4, 'NH₃(aq) + HCl(g)'), (2, -107, 'NH₃(aq) + HCl(aq)'), (3, -158, 'NH₄⁺ + Cl⁻ (aq)'), (4, nh, 'NH₄Cl(s)')],
           [(0, 1, '−34.4'), (1, 2, '−72.6'), (2, 3, '−51.0'), (4, 3, '+16.6')], (-200, 30), W=1700)
L.append(XQ('449',
  ('(1) يبيّن الشكل دورة تكوين NH₄Cl(s) من NH₃(g) وHCl(g) عبر المحلول. (2) CH₄ + 2 O₂ → CO₂ + 2 H₂O(l) ‏(−891)؛ 2 CH₄ → C₂H₂ + 3 H₂ ‏(+377)؛ C₂H₄ + 3 O₂ → 2 CO₂ + 2 H₂O(l) ‏(−1412)؛ 2 H₂ + O₂ → 2 H₂O(l) ‏(−572). (3) K + ½Cl₂ → KCl ‏(−436)؛ H₂ + Cl₂ + aq → 2 H⁺ + 2 Cl⁻ ‏(−336)؛ H⁺ + OH⁻ → H₂O(l) ‏(−56)؛ KCl + aq → K⁺ + Cl⁻ ‏(+16). (kJ/mol)',
   '(1) The figure shows the cycle forming NH₄Cl(s) from NH₃(g) and HCl(g) through solution. (2) CH₄ + 2 O₂ → CO₂ + 2 H₂O(l) (−891); 2 CH₄ → C₂H₂ + 3 H₂ (+377); C₂H₄ + 3 O₂ → 2 CO₂ + 2 H₂O(l) (−1412); 2 H₂ + O₂ → 2 H₂O(l) (−572). (3) K + ½Cl₂ → KCl (−436); H₂ + Cl₂ + aq → 2 H⁺ + 2 Cl⁻ (−336); H⁺ + OH⁻ → H₂O(l) (−56); KCl + aq → K⁺ + Cl⁻ (+16). (kJ/mol)'),
  ('ما حرارة: NH₃(g) + HCl(g) → NH₄Cl(s)، وC₂H₂ + H₂ → C₂H₄، وK + H₂O(l) → K⁺ + OH⁻ + ½H₂؟', 'What is ΔH of: NH₃(g) + HCl(g) → NH₄Cl(s), C₂H₂ + H₂ → C₂H₄, and K + H₂O(l) → K⁺ + OH⁻ + ½H₂?'),
  P(k(nh, 'kJ'), k(ee, 'kJ'), k(kk, 'kJ')),
  [(P(k(-34.4 - 72.6 - 51.0 + 16.6, 'kJ'), k(ee, 'kJ'), k(kk, 'kJ')), 'في (1) أُضيفت حرارة ذوبان NH₄Cl بدل طرحها (السهم الأخير معكوس).'),
   (P(k(nh, 'kJ'), k(-377 + 2*-891 + 1412 + 572/2, 'kJ'), k(kk, 'kJ')), 'في (2) أُخذت نصف معادلة الهيدروجين، والمتبقي 2 H₂O → 2 H₂ + O₂ كاملة.'),
   (P(k(nh, 'kJ'), k(ee, 'kJ'), k(-436 + 16 + 336 + 56, 'kJ'), ), 'في (3) أُخذت المعادلة الثانية كاملة بدل نصفها.')],
  ['(1) $-34.4 - 72.6 - 51.0 - 16.6 = -174.6$ kJ (الصلب تحت الأيونات بـ 16.6).',
   f'(2) $\\text{{C}}_2\\text{{H}}_2 + 3\\text{{H}}_2 \\to 2\\text{{CH}}_4$ ‏(−377)، ثم حرق 2 CH₄ ‏(−1782)، ثم عكس احتراق C₂H₄ ‏(+1412)، ثم $2\\text{{H}}_2\\text{{O}} \\to 2\\text{{H}}_2 + \\text{{O}}_2$ ‏(+572) ⇒ {ee} kJ.',
   f'(3) $-436 + 16 + \\tfrac12(336) + 56 = {g(kk)}$ kJ (عكس نصف الثانية وعكس الثالثة).'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'مخطط طاقة: الأمونيا وكلوريد الهيدروجين الغازيان عند الصفر، يذوب كل منهما ثم يتفاعلان في المحلول نزولًا إلى أيونات الأمونيوم والكلوريد عند -158، وكلوريد الأمونيوم الصلب أدنى منها بـ 16.6'}],
  kind='حساب'))

ch4 = -393.8 + 2*-286.0 + 890.9
alc = 4*-1273.6 + 3*ch4 - 12*-286.0 + 1691.3
c2h2 = 2*ch4 + 377.1; cac = -987.0 + c2h2 - 2*-286.0 + 129.1
L.append(XQ('450',
  ('(1) Al₄C₃(s) + 12 H₂O(l) → 4 Al(OH)₃(s) + 3 CH₄(g) ‏(−1691.3)؛ H₂ + ½O₂ → H₂O(l) ‏(−286.0)؛ C + O₂ → CO₂ ‏(−393.8)؛ CH₄ + 2 O₂ → CO₂ + 2 H₂O(l) ‏(−890.9)؛ Al + 1.5 O₂ + 1.5 H₂ → Al(OH)₃ ‏(−1273.6). (2) CaC₂(s) + 2 H₂O(l) → Ca(OH)₂(s) + C₂H₂ ‏(−129.1)؛ 2 CH₄ → C₂H₂ + 3 H₂ ‏(+377.1)؛ Ca + H₂ + O₂ → Ca(OH)₂ ‏(−987.0)، مع المعادلات الثلاث نفسها للماء وCO₂ والميثان. (kJ/mol)',
   '(1) Al₄C₃(s) + 12 H₂O(l) → 4 Al(OH)₃(s) + 3 CH₄(g) (−1691.3); H₂ + ½O₂ → H₂O(l) (−286.0); C + O₂ → CO₂ (−393.8); CH₄ + 2 O₂ → CO₂ + 2 H₂O(l) (−890.9); Al + 1.5 O₂ + 1.5 H₂ → Al(OH)₃ (−1273.6). (2) CaC₂(s) + 2 H₂O(l) → Ca(OH)₂(s) + C₂H₂ (−129.1); 2 CH₄ → C₂H₂ + 3 H₂ (+377.1); Ca + H₂ + O₂ → Ca(OH)₂ (−987.0), with the same three equations for water, CO₂ and methane. (kJ/mol)'),
  ('ما حرارة تكوين كربيد الألومنيوم Al₄C₃ وكربيد الكالسيوم CaC₂؟', 'What are the heats of formation of aluminium carbide Al₄C₃ and calcium carbide CaC₂?'),
  P(f'Al₄C₃ {k(alc)}', f'CaC₂ {k(cac)}'),
  [(P(f'Al₄C₃ {k(alc)}', f'CaC₂ {k(-987.0 + c2h2 - 2*-286.0 - 129.1)}'), 'في CaC₂ أُضيفت حرارة التحلل المائي بدل طرحها.'),
   (P(f'Al₄C₃ {k(4*-1273.6 + 3*-890.9 - 12*-286.0 + 1691.3)}', f'CaC₂ {k(cac)}'), 'في Al₄C₃ استُعملت حرارة احتراق الميثان مكان حرارة تكوينه.'),
   (P(f'Al₄C₃ {k(-alc)}', f'CaC₂ {k(-cac)}'), 'عُكست الإشارة.')],
  [f'ΔfH(CH₄) من الدورة: $-393.8 + 2(-286.0) + 890.9 = {g(ch4)}$ kJ/mol.',
   f'(1) $\\Delta_f H = 4(-1273.6) + 3({g(ch4)}) - 12(-286.0) - (-1691.3) = {g(alc, 4)}$ kJ/mol.',
   f'(2) ΔfH(C₂H₂) $= 2({g(ch4)}) + 377.1 = {g(c2h2, 4)}$؛ $\\Delta_f H(\\text{{CaC}}_2) = -987.0 + {g(c2h2, 4)} + 572.0 + 129.1 = {g(cac)}$ kJ/mol.'],
  kind='حساب'))
write('../questions/5-4.json', 'العمليات الدورية', L)

# ================= 5-5: اختبر نفسك X =================
L = []
wo3 = 17.1 + 1.5*-571.6; wc = (2*wo3 + 2*-393.5 + 2391.6)/2
o2 = -635.1 - 192.6 - 1741.5 - 498.4/2 + 3524.0
L.append(XQ('CY X 1–2',
  ('(1) 2 WC(s) + 5 O₂ → 2 WO₃(s) + 2 CO₂ ‏(−2391.6)؛ WO₃ + 3 H₂ → W + 3 H₂O(l) ‏(−17.1)؛ C + O₂ → CO₂ ‏(−393.5)؛ 2 H₂ + O₂ → 2 H₂O(l) ‏(−571.6). (2) لأكسيد الكالسيوم: طاقة الشبكة 3524.0، حرارة التكوين −635.1، تسامي Ca ‏192.6، طاقة O=O ‏498.4، وCa(g) → Ca²⁺(g) + 2e⁻ ‏1741.5 kJ/mol.',
   '(1) 2 WC(s) + 5 O₂ → 2 WO₃(s) + 2 CO₂ (−2391.6); WO₃ + 3 H₂ → W + 3 H₂O(l) (−17.1); C + O₂ → CO₂ (−393.5); 2 H₂ + O₂ → 2 H₂O(l) (−571.6). (2) For calcium oxide: lattice energy 3524.0, heat of formation −635.1, sublimation of Ca 192.6, O=O bond 498.4, and Ca(g) → Ca²⁺(g) + 2e⁻ 1741.5 kJ/mol.'),
  ('ما حرارة تكوين WO₃ وWC، وحرارة العملية O(g) + 2e⁻ → O²⁻(g)؟', 'What are ΔfH of WO₃ and WC, and ΔH of O(g) + 2e⁻ → O²⁻(g)?'),
  P(f'WO₃ {k(wo3)}', f'WC {k(wc)}', f'O²⁻ {k(o2)}'),
  [(P(f'WO₃ {k(-17.1 + 1.5*-571.6)}', f'WC {k((2*(-17.1 + 1.5*-571.6) + 2*-393.5 + 2391.6)/2)}', f'O²⁻ {k(o2)}'), 'لم تُعكس معادلة اختزال WO₃.'),
   (P(f'WO₃ {k(wo3)}', f'WC {k(wc)}', f'O²⁻ {k(o2 - 249.2)}'), 'في (2) أُخذت طاقة O=O كاملة بدل نصفها.'),
   (P(f'WO₃ {k(17.1 + 3*-571.6)}', f'WC {k((2*(17.1 + 3*-571.6) + 2*-393.5 + 2391.6)/2)}', f'O²⁻ {k(o2)}'), 'استُعملت حرارة 2 H₂O لكل مول ماء (3 × −571.6).')],
  [f'(1) $\\text{{W}} + 3\\text{{H}}_2\\text{{O}} \\to \\text{{WO}}_3 + 3\\text{{H}}_2$ ‏(+17.1) و$3\\text{{H}}_2 + 1.5\\text{{O}}_2 \\to 3\\text{{H}}_2\\text{{O}}$ ‏(−857.4) ⇒ WO₃ {k(wo3)}.',
   f'$-2391.6 = 2({g(wo3, 4)}) + 2(-393.5) - 2\\Delta_f H(\\text{{WC}})$ ⇒ WC {k(wc)}.',
   f'(2) $-635.1 = 192.6 + 1741.5 + 249.2 + X - 3524.0$ ⇒ $X = {g(o2, 4)}$ kJ/mol (ماص بشدة؛ ومع ذلك يستقر O²⁻ في الشبكة بفضل طاقتها).'],
  kind='حساب'))

hp1 = (2*-286 + 196)/2; hp2 = 436 + 500 - (2*377 + 314)
nar = 0.548/150; har = -8.532/nar; far = 5*-393.5 + 5*-285.8 - har
L.append(XQ('CY X 3–4',
  ('(1) 2 H₂O₂(l) → 2 H₂O(l) + O₂ ‏(−196 kJ)؛ ΔfH[H₂O(l)] = −286؛ طاقات الروابط: H–H ‏436، O=O ‏500، O–H في H₂O₂ ‏377، O–O في H₂O₂ ‏314 kJ/mol. (2) الأرابينوز C₅H₁₀O₅ متصاوغ بنيوي للرايبوز: 0.5480 g منه تحترق في مسعر فيتحرّر 8.532 kJ بعد تكثف الماء (H₂O(l) ‏−285.8، CO₂ ‏−393.5 kJ/mol).',
   '(1) 2 H₂O₂(l) → 2 H₂O(l) + O₂ (−196 kJ); ΔfH[H₂O(l)] = −286; bond energies: H–H 436, O=O 500, O–H in H₂O₂ 377, O–O in H₂O₂ 314 kJ/mol. (2) Arabinose C₅H₁₀O₅ is a constitution isomer of ribose: 0.5480 g burned in a calorimeter releases 8.532 kJ after the water condenses (H₂O(l) −285.8, CO₂ −393.5 kJ/mol).'),
  ('ما حرارة تكوين H₂O₂ من معادلة التفكك ومن طاقات الروابط، وما حرارة تكوين الأرابينوز؟', 'What is ΔfH of H₂O₂ from the decomposition equation and from bond energies, and what is ΔfH of arabinose?'),
  P(f'H₂O₂ {k(hp1)} (تفكك)', f'{k(hp2)} (روابط)', f'arabinose {k(far)}'),
  [(P(f'H₂O₂ {k(2*-286 + 196)} (تفكك)', f'{k(hp2)} (روابط)', f'arabinose {k(far)}'), 'لم تُقسم على 2: المعادلة لمولين من H₂O₂.'),
   (P(f'H₂O₂ {k(hp1)} (تفكك)', f'{k(436 + 500 - (377 + 314))} (روابط)', f'arabinose {k(far)}'), 'في حساب الروابط عُدّت رابطة O–H واحدة، وفي H₂O₂ رابطتان.'),
   (P(f'H₂O₂ {k(hp1)} (تفكك)', f'{k(hp2)} (روابط)', f'arabinose {k(5*-393.5 + 5*-241.8 - har)}'), 'في الأرابينوز استُعملت حرارة بخار الماء، والماء تكثّف.')],
  [f'(1) $2\\Delta_f H(\\text{{H}}_2\\text{{O}}_2) = 2(-286) + 196$ ⇒ {k(hp1)}. من الروابط: $\\text{{H}}_2 + \\text{{O}}_2 \\to \\text{{H–O–O–H}}$: $436 + 500 - (2 \\times 377 + 314) = {hp2}$ kJ/mol.',
   'الفرق: طاقات الروابط تخص الغاز (H₂O₂(g))، والقيمة الأولى للسائل (يُضاف التكثّف)، وطاقات الروابط متوسطات تقريبية.',
   f'(2) $\\text{{C}}_5\\text{{H}}_{{10}}\\text{{O}}_5 + 5\\text{{O}}_2 \\to 5\\text{{CO}}_2 + 5\\text{{H}}_2\\text{{O(l)}}$: $n = {g(nar)}$ ⇒ $\\Delta_c H = {g(har, 5)}$ ⇒ $\\Delta_f H = -1967.5 - 1429 + {g(-har, 5)} = {g(far, 5)}$ kJ/mol.'],
  kind='حساب'))

n = 1/VS; x5 = solve([[1, 1, 1], [-2, -5, 1], [891, 2221, 0]], [n, 0.1*n, 11.81]); exc = 0.1*n/(2*x5[0] + 5*x5[1])
xbm = solve([[1, 1, 1], [-2, -5, 1], [803, 2045, 0]], [n, 0.1*n, 11.81]); xb = [v/n for v in xbm]
L.append(XQ('CY X 5',
  ('أُحرق تمامًا 1.00 dm³ (ضغط قياسي، 25 °C) من خليط ميثان–بروبان–أكسجين، وبعد إزالة النواتج كان الغاز المتبقي 10% من الحجم الأصلي (يُشعل عود ثقاب متوهجًا)، وتحرّر 11.81 kJ. (ΔfH: CH₄ ‏−75، C₃H₈ ‏−105، CO₂ ‏−394، H₂O(l) ‏−286 kJ/mol)',
   '1.00 dm³ (standard pressure, 25 °C) of a methane–propane–oxygen mixture was burned completely; after removing the products the remaining gas was 10% of the original (it relights a glowing splint), and 11.81 kJ was liberated. (ΔfH: CH₄ −75, C₃H₈ −105, CO₂ −394, H₂O(l) −286 kJ/mol)'),
  ('ما التركيب الحجمي للخليط الأصلي، ونسبة فائض الأكسجين؟', 'What is the V/V% composition of the original mixture and the % oxygen excess?'),
  P('CH₄ 20.0 : C₃H₈ 5.0 : O₂ 75.0', f'excess {pc(exc)}'),
  [(P('CH₄ 20.0 : C₃H₈ 5.0 : O₂ 75.0', 'excess 10.0%'), 'نُسب المتبقي إلى الحجم الكلي الأصلي، والفائض يُقاس نسبةً إلى الأكسجين المستهلك.'),
   (P('CH₄ 5.0 : C₃H₈ 20.0 : O₂ 75.0', f'excess {pc(exc)}'), 'بُدّل الميثان والبروبان.'),
   (P(' : '.join(['CH₄ ' + g(v*100) if i == 0 else ('C₃H₈ ' + g(v*100) if i == 1 else 'O₂ ' + g(v*100)) for i, v in enumerate(xb)]), f'excess {pc(0.1*n/(2*xbm[0] + 5*xbm[1]))}'), 'استُعملت حرارة الاحتراق مع بخار الماء.')],
  ['CH₄ + 2 O₂ → CO₂ + 2 H₂O(l): $-394 - 572 + 75 = -891$؛ C₃H₈ + 5 O₂: $-1182 - 1144 + 105 = -2221$ kJ/mol.',
   f'$n = 1.00/24.5 = 0.04082$: $a + b + c = 0.04082$، $c - 2a - 5b = 0.004082$ (المتبقي O₂)، $891a + 2221b = 11.81$ ⇒ {g(x5[0])}، {g(x5[1])}، {g(x5[2])} mol.',
   f'الفائض: $0.004082/(2a + 5b) = {pc(exc)}$ من الأكسجين المستهلك.'],
  kind='تحليل'))
write('../questions/5-5.json', 'اختبر نفسك X', L)

# ================= 5-6: اختبر نفسك XI =================
L = []
y1 = solve([[56, 74], [193, 128]], [14.9, 45.0]); y2 = solve([[32, 46], [727, 1368]], [4.5, 121.2])
L.append(XQ('CY XI 1–2',
  ('(1) جير محروق (CaO) خُزّن بعيدًا عن CO₂ لكنه امتص بعض رطوبة الهواء (تحوّل جزء منه إلى Ca(OH)₂)؛ 14.90 g منه تذوب في حمض الهيدروكلوريك فيتحرّر 45.0 kJ. (2) الاحتراق التام لـ 4.50 g من ميثانول–إيثانول يحرّر 121.2 kJ (ماء سائل). (ΔfH: CaO ‏−636، Ca(OH)₂ ‏−987، Ca²⁺(aq) ‏−543، H₂O(l) ‏−286، ميثانول −239، إيثانول −278، CO₂ ‏−394 kJ/mol)',
   '(1) Burnt lime (CaO) stored away from CO₂ has partly taken up moisture from the air (partly transformed into Ca(OH)₂); 14.90 g dissolves in hydrochloric acid releasing 45.0 kJ. (2) Complete combustion of 4.50 g methanol–ethanol releases 121.2 kJ (liquid water). (ΔfH: CaO −636, Ca(OH)₂ −987, Ca²⁺(aq) −543, H₂O(l) −286, methanol −239, ethanol −278, CO₂ −394 kJ/mol)'),
  ('ما نسبة الجير المحروق التي تحوّلت إلى Ca(OH)₂ (بالمول)، والنسبة الكتلية للميثانول في (2)؟', 'What percent of the burnt lime became Ca(OH)₂ (by amount), and what is the w/w% of methanol in (2)?'),
  P(f'(1) {pc(y1[1]/sum(y1))}', f'(2) CH₃OH {pc(y2[0]*32/4.5)}'),
  [(P(f'(1) {pc(y1[1]*74/14.9)}', f'(2) CH₃OH {pc(y2[0]*32/4.5)}'), 'في (1) أُعطيت النسبة الكتلية لـ Ca(OH)₂ في العينة.'),
   (P(f'(1) {pc(y1[1]/sum(y1))}', f'(2) CH₃OH {pc(y2[0]/sum(y2))}'), 'في (2) أُعطيت النسبة المولية.'),
   (P(f'(1) {pc(y1[0]/sum(y1))}', f'(2) CH₃OH {pc(y2[1]*46/4.5)}'), 'أُعطيت نسبة المكوّن الآخر في كلتا الحالتين.')],
  ['(1) $\\text{CaO} + 2\\text{H}^+ \\to \\text{Ca}^{2+} + \\text{H}_2\\text{O}$: $-543 - 286 + 636 = -193$؛ $\\text{Ca(OH)}_2 + 2\\text{H}^+$: $-543 - 572 + 987 = -128$ kJ/mol.',
   f'$56a + 74b = 14.90$، $193a + 128b = 45.0$ ⇒ CaO {g(y1[0])}، Ca(OH)₂ {g(y1[1])} mol ⇒ {pc(y1[1]/sum(y1))}.',
   f'(2) الميثانول: $-394 - 572 + 239 = -727$؛ الإيثانول: $-788 - 858 + 278 = -1368$؛ $32a + 46b = 4.50$، $727a + 1368b = 121.2$ ⇒ {g(y2[0])} و{g(y2[1])} mol.'],
  kind='تحليل'))

npy = 2.55/67; hpy = -90.56/npy
fes = (2*-823 + 8*-297 + 3310)/4
L.append(XQ('CY XI 3–4',
  ('(1) احترق 2.55 g من البيرول C₄H₅N السائل فتحرّر 90.56 kJ، دون سخام أو CO، والماء سائل في النهاية (ΔfH: C₄H₅N(l) ‏+88.4، CO₂ ‏−394.0، H₂O(l) ‏−286.0، NO ‏+90.4، NO₂ ‏+30.5 kJ/mol). (2) البيريت: 4 FeS₂ + 11 O₂ → 2 Fe₂O₃ + 8 SO₂ ‏(−3310)؛ 6 Fe₂O₃ → 4 Fe₃O₄ + O₂ ‏(+466)؛ Fe₃O₄ + 4 H₂ → 3 Fe + 4 H₂O(l) ‏(−26)؛ S + O₂ → SO₂ ‏(−297)؛ 2 H₂ + O₂ → 2 H₂O(l) ‏(−572) kJ/mol.',
   '(1) 2.55 g liquid pyrrole C₄H₅N burned releasing 90.56 kJ, with no soot or CO, the water liquid at the end (ΔfH: C₄H₅N(l) +88.4, CO₂ −394.0, H₂O(l) −286.0, NO +90.4, NO₂ +30.5 kJ/mol). (2) Pyrite: 4 FeS₂ + 11 O₂ → 2 Fe₂O₃ + 8 SO₂ (−3310); 6 Fe₂O₃ → 4 Fe₃O₄ + O₂ (+466); Fe₃O₄ + 4 H₂ → 3 Fe + 4 H₂O(l) (−26); S + O₂ → SO₂ (−297); 2 H₂ + O₂ → 2 H₂O(l) (−572) kJ/mol.'),
  ('ما ناتج النيتروجين في احتراق البيرول، وما حرارة تكوين FeS₂؟', 'What nitrogen product forms when pyrrole burns, and what is ΔfH of FeS₂?'),
  P('N₂ (ΔcH = −2379.4 kJ/mol)', f'FeS₂ {k(fes)}'),
  [(P('NO (ΔcH = −2289 kJ/mol)', f'FeS₂ {k(fes)}'), 'افتُرض أن النيتروجين يتأكسد إلى NO؛ عندها تكون الحرارة 2289 لا 2379.4 المقيسة.'),
   (P('N₂ (ΔcH = −2379.4 kJ/mol)', f'FeS₂ {k((2*-823 + 8*-297 - 3310)/4)}'), 'لم تُعكس معادلة احتراق البيريت.'),
   (P('N₂ (ΔcH = −2379.4 kJ/mol)', f'FeS₂ {k((2*(-1118*4 + 466)/6 + 8*-297 + 3310)/4)}'), 'في Fe₂O₃ أُضيفت حرارة المعادلة الثانية بدل طرحها.')],
  [f'(1) $n = 2.55/67 = {g(npy)}$ ⇒ $\\Delta_c H = {g(hpy, 5)}$ kJ/mol. مع N₂: $4(-394) + 2.5(-286) - 88.4 = -2379.4$ ✓؛ مع NO: $-2289$ ✗.',
   '$\\text{C}_4\\text{H}_5\\text{N} + \\tfrac{21}{4}\\text{O}_2 \\to 4\\text{CO}_2 + \\tfrac52\\text{H}_2\\text{O(l)} + \\tfrac12\\text{N}_2$.',
   '(2) Fe₃O₄: $3\\text{Fe} + 2\\text{O}_2$ = عكس (3) + 2×(5): $+26 - 1144 = -1118$؛ Fe₂O₃: $6x = 4(-1118) - 466$ ⇒ $-823$؛ FeS₂: $4y = 2(-823) + 8(-297) + 3310$ ⇒ $-178$ kJ/mol.'],
  kind='استنتاج'))

L.append(XQ('CY XI 5',
  ('خُلط 0.01 mol من غاز هيدروكربوني مع تسعة أضعاف حجمه من الأكسجين (الظروف نفسها) وأُشعل. بعد التفاعل (في الظروف الأصلية): تحرّر 27.1 kJ، وحجم الخليط الغازي اللامائي 70% من حجم خليط الهيدروكربون والأكسجين، وقلّ إلى 3/7 منه بعد KOH. (H₂O(l) ‏−286، CO₂ ‏−394 kJ/mol)',
   '0.01 mol of a gaseous hydrocarbon was mixed with nine times its volume of oxygen (same conditions) and lit. After the reaction (original conditions): 27.1 kJ was liberated, the anhydrous gas volume was 70% of the hydrocarbon–oxygen mixture, and it fell to 3/7 of that after KOH. (H₂O(l) −286, CO₂ −394 kJ/mol)'),
  ('ما الهيدروكربون، وما حرارة تكوينه؟', 'Which hydrocarbon was burned, and what is its heat of formation?'),
  'C₄H₈ · −10 kJ/mol',
  [('C₄H₁₀ · −296 kJ/mol', 'افتُرض أن الهيدروكربون مشبع (CₙH₂ₙ₊₂) دون حساب الهيدروجين من الأكسجين المستهلك.'),
   ('C₄H₈ · −2710 kJ/mol', 'أُعطيت حرارة الاحتراق لكل مول بدل حرارة التكوين.'),
   ('C₄H₈ · +10 kJ/mol', 'عُكست الإشارة: $\\Delta_f H = \\Sigma\\Delta_f H(\\text{نواتج}) - \\Delta_c H$.')],
  ['الأصل 0.10 mol؛ بعد التفاعل 0.070 mol (CO₂ + O₂)؛ بعد KOH $\\tfrac37 \\times 0.070 = 0.030$ O₂ ⇒ CO₂ 0.040 ⇒ 4 C.',
   'O₂ المستهلك $0.090 - 0.030 = 0.060$ ⇒ لكل مول 6 = $4 + y/4$ ⇒ $y = 8$ ⇒ C₄H₈.',
   '$\\Delta_c H = -27.1/0.01 = -2710$؛ $\\Delta_f H = 4(-394) + 4(-286) + 2710 = -10$ kJ/mol.'],
  kind='استنتاج'))
write('../questions/5-6.json', 'اختبر نفسك XI', L)
