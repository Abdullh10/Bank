# الجزء 4، الدرس 4: مخاليط من مركّبين — مركّبات غير عضوية (371–382) بأسلوب السؤال المطوَّر
from qlib import *
from figlib import curve_png
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'
VS, VN = 24.5, 22.41

def S(a11, a12, b1, a21, a22, b2):
    """حل نظام خطي 2×2 بطريقة كرامر."""
    d = a11*a22 - a12*a21
    x, y = (b1*a22 - a12*b2)/d, (a11*b2 - b1*a21)/d
    assert x > 0 and y > 0, (x, y); return x, y

def comp(x, y, M1, M2):
    """(نسبة مولية، نسبة كتلية) للمكوّن الأول."""
    return x/(x + y), x*M1/(x*M1 + y*M2)

# ---- 371 + 378: فلزات مع حمض أو ماء ----
al, mg = S(1, 1, 13.5, 1.5, 1, 17.0)
cah, nah = S(1, 1, 3.45, 2, 1, 4.00)
li, ca = S(7.0, 40.0, 0.668, 0.5, 1, 0.441/VS)
zn, alb = S(65.4, 27.0, 1.00, 1, 1.5, 0.538/VN)
L.append(XQ('371, 378',
  ('(1) سبيكة ألومنيوم–مغنيسيوم كميتها 13.5 mmol تطلق 17.0 mmol من H₂ مع حمض الهيدروكلوريك. (2) خليط هيدريد الكالسيوم وهيدريد الصوديوم كميته 3.45 mol يطلق 4.00 mol من H₂ مع الماء. (3) 668.0 mg من خليط ليثيوم–كالسيوم يطلق مع الماء 441.0 cm³ من H₂ (قياسية؛ Li = 7.0، Ca = 40.0). (4) 1.00 g من سبيكة خارصين–ألومنيوم تطلق 538.0 cm³ من H₂ (عادية) مع HCl.',
   '(1) 13.5 mmol aluminium–magnesium alloy evolves 17.0 mmol hydrogen from hydrochloric acid. (2) 3.45 mol calcium hydride–sodium hydride mixture evolves 4.00 mol hydrogen from water. (3) 668.0 mg lithium–calcium mixture evolves 441.0 cm³ hydrogen in water (standard; Li = 7.0, Ca = 40.0). (4) 1.00 g zinc–aluminium alloy evolves 538.0 cm³ hydrogen (normal) from HCl.'),
  ('ما كمية الألومنيوم في (1)، وكمية NaH في (2)، والنسبة المولية لـ Li في (3) ولـ Zn في (4)؟', 'What amount of Al is in (1), of NaH in (2), and what is the n/n% of Li in (3) and of Zn in (4)?'),
  P(f'(1) {g(al, 2)} mmol', f'(2) {g(nah)} mol', f'(3) {pc(li/(li + ca))}', f'(4) {pc(zn/(zn + alb))}'),
  [(P(f'(1) {g(mg, 2)} mmol', f'(2) {g(cah, 2)} mol', f'(3) {pc(ca/(li + ca))}', f'(4) {pc(alb/(zn + alb))}'), 'بُدّل المكوّنان في كل حالة.'),
   (P(f'(1) {g(al, 2)} mmol', f'(2) {g(nah)} mol', f'(3) {pc(li*7/0.668)}', f'(4) {pc(zn*65.4)}'), 'في (3) و(4) أُعطيت النسبة الكتلية لا المولية.'),
   (P(f'(1) {g(al, 2)} mmol', f'(2) {g(3.45/2)} mol', f'(3) {pc(li/(li + ca))}', f'(4) {pc(zn/(zn + alb))}'), 'في (2) افتُرض تساوي كميتي الهيدريدين دون حل المعادلتين.')],
  [f'(1) $a + b = 13.5$ و$1.5a + b = 17.0$ (Al يعطي 1.5 H₂) ⇒ Al {g(al, 2)} mmol. (2) CaH₂ + 2 H₂O → 2 H₂: $2a + b = 4.00$، $a + b = 3.45$ ⇒ CaH₂ {g(cah, 2)}، NaH {g(nah)} mol.',
   f'(3) H₂ $= 0.4410/24.5 = 0.0180$: $0.5a + b = 0.0180$، $7a + 40b = 0.668$ ⇒ Li {g(li)}، Ca {g(ca)} mol ⇒ Li {pc(li/(li + ca))}.',
   f'(4) H₂ $= 0.538/22.41 = {g(0.538/VN)}$: $a + 1.5b$، $65.4a + 27b = 1.00$ ⇒ Zn {g(zn)} mol ⇒ {pc(zn/(zn + alb))}.'],
  diff='متوسط'))

# ---- 372: الكتلة المولية المتوسطة ----
n1 = 2.018/VS; z1, m1 = S(1, 1, n1, 65.4, 24.3, 2.80)
n2 = 2*0.6403/VN; k2, a2 = S(1, 1, n2, 39.1, 23.0, 1.60)
n3 = 1.225/VS; c3, m3 = S(1, 1, n3, 100.1, 84.3, 4.76)
n4 = 0.557/VS; h4, c4 = S(1, 1, n4, 84.0, 106.0, 2.26)
T = [(z1, m1, 65.4, 24.3), (k2, a2, 39.1, 23.0), (c3, m3, 100.1, 84.3), (h4, c4, 84.0, 106.0)]
W = [comp(*t)[1] for t in T]; N = [comp(*t)[0] for t in T]
L.append(XQ('372',
  ('من حجم الغاز الناتج نعرف الكمية الكلية للخليط: (1) 2.80 g خارصين–مغنيسيوم تطلق 2.018 dm³ من H₂ (قياسية) مع HCl. (2) 1.60 g بوتاسيوم–صوديوم تطلق 640.3 cm³ من H₂ (عادية) مع الماء. (3) 4.76 g كربونات الكالسيوم–كربونات المغنيسيوم تطلق 1.225 dm³ من CO₂ (قياسية) مع HCl. (4) 2.26 g هيدروجين كربونات الصوديوم–كربونات الصوديوم تطلق 557.0 cm³ من CO₂ (قياسية).',
   'The gas volume gives the total amount of the mixture: (1) 2.80 g zinc–magnesium evolves 2.018 dm³ H₂ (standard) with HCl. (2) 1.60 g potassium–sodium evolves 640.3 cm³ H₂ (normal) from water. (3) 4.76 g calcium carbonate–magnesium carbonate evolves 1.225 dm³ CO₂ (standard) with HCl. (4) 2.26 g sodium hydrogen carbonate–sodium carbonate evolves 557.0 cm³ CO₂ (standard).'),
  ('ما النسبة الكتلية للمكوّن الأول في كل خليط؟', 'What is the w/w% of the first-named component in each mixture?'),
  P(*[f'({i + 1}) {pc(w)}' for i, w in enumerate(W)]),
  [(P(*[f'({i + 1}) {pc(w)}' for i, w in enumerate(N)]), 'هذه النسب المولية لا الكتلية.'),
   (P(*[f'({i + 1}) {pc(1 - w)}' for i, w in enumerate(W)]), 'أُعطيت نسبة المكوّن الثاني.'),
   (P(f'(1) {pc(comp(*S(1, 1, 2.018/VN, 65.4, 24.3, 2.80), 65.4, 24.3)[1])}', f'(2) {pc(W[1])}', f'(3) {pc(W[2])}', f'(4) {pc(W[3])}'), 'في (1) استُعمل الحجم المولي العادي 22.41 بدل القياسي 24.5.')],
  [f'(1) $n = 2.018/24.5 = {g(n1)}$ ⇒ $\\bar{{M}} = {g(2.80/n1)}$؛ $65.4a + 24.3b = 2.80$ ⇒ Zn {pc(W[0])}. (2) كل فلز قلوي يعطي ½ H₂ ⇒ $n = 2(0.6403/22.41) = {g(n2)}$ ⇒ $\\bar{{M}} = {g(1.60/n2)}$ ⇒ K {pc(W[1])}.',
   f'(3) كل كربونات تعطي CO₂ واحدًا ⇒ $n = {g(n3)}$ ⇒ CaCO₃ {pc(W[2])}.',
   f'(4) NaHCO₃ وNa₂CO₃ يعطي كل منهما CO₂ واحدًا ⇒ $n = {g(n4)}$؛ $84a + 106b = 2.26$ ⇒ NaHCO₃ {pc(W[3])}.'],
  kind='تحليل'))

# ---- 373 + 379-A: تحويل الهاليدات ----
nk = 2*3.00/174.3; kc, kb = S(1, 1, nk, 74.6, 119.0, 3.00)
nn = 5.74/143.4; k5, na5 = S(1, 1, nn, 74.6, 58.5, 2.53)
n9 = (1.7980 - 1.5000)/12.55; k9, na9 = S(1, 1, n9, 74.6, 58.5, 1.5000)
ws = k9/2*174.3/1.798
R = [comp(kc, kb, 74.6, 119.0), comp(k5, na5, 74.6, 58.5), comp(k9, na9, 74.6, 58.5)]
L.append(XQ('373, 379-A',
  ('يلخّص الجدول ثلاث تجارب على خلائط هاليدات بوتاسيوم وصوديوم (K = 39.1، Cl = 35.5، Br = 79.9، Ag = 107.9، Na = 23.0، S = 32.1).',
   'The table summarises three experiments on potassium/sodium halide mixtures (K = 39.1, Cl = 35.5, Br = 79.9, Ag = 107.9, Na = 23.0, S = 32.1).'),
  ('ما النسبة المولية لـ KCl في كل خليط، والنسبة الكتلية لـ K₂SO₄ في ناتج (3)؟', 'What is the n/n% of KCl in each mixture, and the w/w% of K₂SO₄ in the product of (3)?'),
  P(f'(1) {pc(R[0][0])}', f'(2) {pc(R[1][0])}', f'(3) {pc(R[2][0])}', f'K₂SO₄ {pc(ws)}'),
  [(P(f'(1) {pc(R[0][1])}', f'(2) {pc(R[1][1])}', f'(3) {pc(R[2][1])}', f'K₂SO₄ {pc(R[2][1])}'), 'أُعطيت النسب الكتلية، وافتُرض أن نسبة K₂SO₄ في الناتج تساوي نسبة KCl في الأصل.'),
   (P(f'(1) {pc(1 - R[0][0])}', f'(2) {pc(1 - R[1][0])}', f'(3) {pc(1 - R[2][0])}', f'K₂SO₄ {pc(1 - ws)}'), 'أُعطيت نسبة المكوّن الآخر.'),
   (P(f'(1) {pc(R[0][0])}', f'(2) {pc(R[1][1])}', f'(3) {pc(R[2][0])}', f'K₂SO₄ {pc(ws)}'), 'في (2) أُعطيت النسبة الكتلية لـ KCl بدل المولية.')],
  [f'(1) $n(\\text{{K}}) = 2 \\times 3.00/174.3 = {g(nk)}$ = كمية الهاليدات؛ $74.6a + 119.0b = 3.00$ ⇒ KCl {pc(R[0][0])}.',
   f'(2) AgCl $= 5.74/143.4 = {g(nn)}$؛ $74.6a + 58.5b = 2.53$ ⇒ KCl {pc(R[1][0])}.',
   f'(3) كل مول هاليد يزيد كتلته $48.05 - 35.5 = 12.55$ g عند تحوّله إلى نصف مول كبريتات ⇒ $n = 0.298/12.55 = {g(n9)}$ ⇒ KCl {pc(R[2][0])}؛ K₂SO₄ $= {g(k9/2)} \\times 174.3 = {g(k9/2*174.3)}$ g ⇒ {pc(ws)}.'],
  stimulus={'headers': ['التجربة / Experiment', 'الخليط / Mixture', 'المعالجة / Treatment', 'الناتج / Product'],
            'rows': [['(1)', 'KCl + KBr, 3.00 g', 'conc. H₂SO₄, heat', 'K₂SO₄ 3.00 g'],
                     ['(2)', 'KCl + NaCl, 2.53 g', 'excess AgNO₃', 'AgCl 5.74 g'],
                     ['(3)', 'KCl + NaCl, 1.5000 g', 'conc. H₂SO₄, heat', 'K₂SO₄ + Na₂SO₄ 1.7980 g']]},
  kind='تحليل'))

# ---- 374 + 375-C: تغيّر الكتلة بالنسبة المئوية ----
no = 0.567/16; ca4, mg4 = S(1, 1, no, 40.1, 24.3, 1.00)
nc = 0.51/44.0; cc, mc = S(1, 1, nc, 100.1, 84.3, 1.00)
ncu = 0.548/79.5; cl, so = S(1, 1, ncu, 134.5, 159.6, 1.00)
R4 = [comp(ca4, mg4, 40.1, 24.3), comp(cc, mc, 100.1, 84.3), comp(cl, so, 134.5, 159.6)]
FIG = '4-04-carbonate-residue.png'
res = lambda w: 100*(w*56.1/100.1 + (1 - w)*40.3/84.3)
curve_png(IMGDIR + FIG, [('CaCO₃–MgCO₃', [(x, res(x/100)) for x in range(0, 101, 5)], '#1f6feb')], (0, 100), (46, 58), 10, 2,
          'w/w% CaCO₃ in mixture', 'residue after heating (% of original)', smooth=False)
L.append(XQ('374, 375-C',
  ('(1) عند حرق خليط كالسيوم–مغنيسيوم تزداد كتلة الصلب بنسبة 56.7%. (2) يبيّن الشكل كتلة المتبقي بعد تسخين خليط CaCO₃–MgCO₃ حتى ثبات الكتلة بدلالة نسبة CaCO₃؛ وُجد أن المتبقي 49.0% من الأصل. (3) خليط CuCl₂–CuSO₄ لا مائي رُسّب نحاسه بهيدروكسيد الصوديوم ثم سُخّن الراسب حتى ثبات الكتلة، فكان الصلب الأسود 54.8% من كتلة الأصل.',
   '(1) When a calcium–magnesium mixture burns, the mass of the solid increases by 56.7%. (2) The figure shows the residue after heating a CaCO₃–MgCO₃ mixture to constant mass versus its CaCO₃ content; the residue was 49.0% of the original. (3) The copper in an anhydrous CuCl₂–CuSO₄ mixture was precipitated with NaOH and heated to constant mass; the black solid was 54.8% of the original mass.'),
  ('ما النسبة الكتلية للمكوّن الأول في كل خليط؟', 'What is the w/w% of the first-named component in each mixture?'),
  P(f'(1) Ca {pc(R4[0][1])}', f'(2) CaCO₃ {pc(R4[1][1])}', f'(3) CuCl₂ {pc(R4[2][1])}'),
  [(P(f'(1) Ca {pc(R4[0][0])}', f'(2) CaCO₃ {pc(R4[1][0])}', f'(3) CuCl₂ {pc(R4[2][0])}'), 'هذه النسب المولية لا الكتلية.'),
   (P(f'(1) Ca {pc(1 - R4[0][1])}', f'(2) CaCO₃ {pc(1 - R4[1][1])}', f'(3) CuCl₂ {pc(1 - R4[2][1])}'), 'أُعطيت نسبة المكوّن الثاني.'),
   (P(f'(1) Ca {pc(R4[0][1])}', f'(2) CaCO₃ {pc(comp(*S(1, 1, 0.49/44.0, 100.1, 84.3, 1.00), 100.1, 84.3)[1])}', f'(3) CuCl₂ {pc(R4[2][1])}'), 'في (2) عُدّت 49.0% كتلة CO₂ المنطلق، والصحيح أنها المتبقي فالمنطلق 51.0%.')],
  [f'لكل 1.00 g: (1) O المضاف $0.567/16 = {g(no)}$ mol = كمية الفلزين؛ $40.1a + 24.3b = 1.00$ ⇒ Ca {pc(R4[0][1])}.',
   f'(2) CO₂ المنطلق $0.510/44.0 = {g(nc)}$ mol = كمية الكربونات ⇒ CaCO₃ {pc(R4[1][1])} (يوافق قراءة الشكل عند 49%).',
   f'(3) CuO $0.548/79.5 = {g(ncu)}$ mol = كمية Cu؛ $134.5a + 159.6b = 1.00$ ⇒ CuCl₂ {pc(R4[2][1])}.'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'خط مستقيم يبين نسبة المتبقي بعد التسخين من نحو 47.8% عند صفر كربونات كالسيوم إلى نحو 56% عند 100%'}],
  kind='تحليل'))

# ---- 375-A, 375-B: الترسيب ----
nfe = 2*1.33/159.6; f2, f3 = S(1, 1, nfe, 126.8, 162.2, 2.50)
nba = 7.06/233.4; bo, bc = S(1, 1, nba, 153.3, 197.3, 5.37)
R5 = [comp(f2, f3, 126.8, 162.2), comp(bo, bc, 153.3, 197.3)]
fx = comp(*S(1, 1, 1.33/71.8, 126.8, 162.2, 2.50), 126.8, 162.2)
L.append(XQ('375-A, 375-B',
  ('(1) أُذيب 2.50 g من خليط FeCl₂–FeCl₃ لا مائي في الماء، ورُسّب الحديد كله بهيدروكسيد الصوديوم، ثم عولج الراسب بفوق أكسيد الهيدروجين حتى توقّف تغيّر اللون، ورُشّح وسُخّن حتى ثبات الكتلة، فنتج 1.33 g من صلب بنّي محمر. (2) أُذيب 5.37 g من خليط BaO–BaCO₃ في فائض من حمض النيتريك، ثم رُسّب بحمض الكبريتيك 7.06 g (Ba = 137.3).',
   '(1) 2.50 g anhydrous FeCl₂–FeCl₃ was dissolved in water; all the iron was precipitated with NaOH, then treated with H₂O₂ until no colour change, filtered and heated to constant mass: 1.33 g reddish-brown solid. (2) 5.37 g BaO–BaCO₃ was dissolved in excess nitric acid, then 7.06 g precipitate was deposited with sulphuric acid (Ba = 137.3).'),
  ('ما تركيب الخليطين الأصليين؟', 'What is the composition of the original mixtures?'),
  P(f'(1) FeCl₂ {pc(R5[0][0])} n/n · {pc(R5[0][1])} w/w', f'(2) BaO {pc(R5[1][0])} n/n · {pc(R5[1][1])} w/w'),
  [(P(f'(1) FeCl₂ {pc(1 - R5[0][0])} n/n · {pc(1 - R5[0][1])} w/w', f'(2) BaO {pc(1 - R5[1][0])} n/n · {pc(1 - R5[1][1])} w/w'), 'أُعطيت نسبة المكوّن الثاني.'),
   (P(f'(1) FeCl₂ {pc(R5[0][1])} n/n · {pc(R5[0][0])} w/w', f'(2) BaO {pc(R5[1][1])} n/n · {pc(R5[1][0])} w/w'), 'بُدّلت النسبة المولية بالكتلية.'),
   (P(f'(1) FeCl₂ {pc(fx[0])} n/n · {pc(fx[1])} w/w', f'(2) BaO {pc(R5[1][0])} n/n · {pc(R5[1][1])} w/w'), 'في (1) عُدّ الصلب الناتج FeO، والأكسدة بـ H₂O₂ تجعل الحديد كله Fe(III) فالناتج Fe₂O₃.')],
  [f'(1) الصلب البني Fe₂O₃: $1.33/159.6 = {g(1.33/159.6)}$ mol ⇒ Fe $= {g(nfe)}$ mol؛ $126.8a + 162.2b = 2.50$ ⇒ FeCl₂ {g(f2)}، FeCl₃ {g(f3)} mol.',
   f'(2) الراسب BaSO₄: $7.06/233.4 = {g(nba)}$ mol = كمية الباريوم؛ $153.3a + 197.3b = 5.37$ ⇒ BaO {g(bo)}، BaCO₃ {g(bc)} mol.',
   'الحمض يذيب BaO وBaCO₃ معًا (مع انطلاق CO₂)، فكل الباريوم ينتهي في BaSO₄.'],
  kind='تحليل'))

# ---- 376 + 377: محتوى عنصر ----
E = [comp(*S(1, 1, 50.94/35.5, 74.6, 58.5, 100), 74.6, 58.5), comp(*S(1, 1, 24.44/23.0, 58.5, 102.9, 100), 58.5, 102.9),
     comp(*S(1, 3, 46.75/16, 40.3, 102.0, 100), 40.3, 102.0), comp(*S(2, 3, 76.48/35.5, 95.3, 133.5, 100), 95.3, 133.5)]
L.append(XQ('376–377',
  ('نسبة عنصر واحد في خليط من مركّبين تكفي لتحديد تركيبه: (1) الكلور في خليط KCl–NaCl ‏50.94%. (2) الصوديوم في خليط NaCl–NaBr ‏24.44%. (3) الأكسجين في خليط MgO–Al₂O₃ ‏46.75%. (4) الكلور في خليط MgCl₂–AlCl₃ ‏76.48% (كلها بالكتلة).',
   'The content of one element fixes the composition of a two-component mixture: (1) chloride in KCl–NaCl is 50.94%; (2) sodium in NaCl–NaBr is 24.44%; (3) oxygen in MgO–Al₂O₃ is 46.75%; (4) chlorine in MgCl₂–AlCl₃ is 76.48% (all w/w%).'),
  ('ما النسبة المولية للمكوّن الأول في كل خليط؟', 'What is the n/n% of the first-named component in each mixture?'),
  P(*[f'({i + 1}) {pc(e[0])}' for i, e in enumerate(E)]),
  [(P(*[f'({i + 1}) {pc(e[1])}' for i, e in enumerate(E)]), 'هذه النسب الكتلية لا المولية.'),
   (P(*[f'({i + 1}) {pc(1 - e[0])}' for i, e in enumerate(E)]), 'أُعطيت نسبة المكوّن الثاني.'),
   (P(f'(1) {pc(E[0][0])}', f'(2) {pc(E[1][0])}', f'(3) {pc(E[2][1])}', f'(4) {pc(E[3][1])}'), 'في (3) و(4) أُعطيت النسبة الكتلية بدل المولية.')],
  ['لكل 100 g: (1) Cl $= 50.94/35.5 = 1.435$ mol = كمية الملحين؛ $74.6a + 58.5b = 100$. (2) Na $= 24.44/23.0 = 1.063$ mol؛ $58.5a + 102.9b = 100$.',
   '(3) O $= 46.75/16 = 2.922$ mol $= a + 3b$؛ $40.3a + 102.0b = 100$.',
   '(4) Cl $= 76.48/35.5 = 2.154$ mol $= 2a + 3b$؛ $95.3a + 133.5b = 100$.'],
  kind='تحليل'))

# ---- 379-B, 379-C, 382-A: معادلتان كتليتان ----
c9, m9 = S(100.1, 84.3, 0.88, 219.1, 203.3, 2.07)
bb, kk = S(208.3, 119.0, 5.00, 286.8, 187.8, 7.50)
fz, zz = S(87.8, 97.4, 2.34, 79.8, 81.4, 2.02)
mfz = fz*55.8 + zz*65.4
b_bad = S(208.3, 119.0, 5.00, 143.4, 187.8, 7.50)
L.append(XQ('379-B, 379-C, 382-A',
  ('(1) أُذيب 0.88 g من خليط CaCO₃–MgCO₃ في حمض الهيدروكلوريك ثم رُكّز المحلول، فنتج 2.07 g من بلورات مائية (كل كلوريد يتبلور مع 6 H₂O). (2) رُسّبت هاليدات 5.00 g من خليط BaCl₂–KBr فنتج 7.50 g من هاليدات الفضة. (3) خليط حديد–خارصين يعطي مع فائض الكبريت 2.34 g من الكبريتيدات (FeS، ZnS)، وتعطي العينة نفسها بالحرق في الأكسجين 2.02 g من الأكاسيد (Fe₂O₃، ZnO).',
   '(1) 0.88 g CaCO₃–MgCO₃ was dissolved in hydrochloric acid and the solution condensed: 2.07 g hydrated product (each chloride crystallises with 6 H₂O). (2) All halide ions from 5.00 g BaCl₂–KBr gave 7.50 g silver halide. (3) An iron–zinc mixture gives 2.34 g sulphides (FeS, ZnS) with excess sulphur; the same sample gives 2.02 g oxides (Fe₂O₃, ZnO) when burned in oxygen.'),
  ('ما النسبة المولية للمكوّن الأول في (1) و(2)، وكتلة الخليط في (3)؟', 'What is the n/n% of the first component in (1) and (2), and the mass of the mixture in (3)?'),
  P(f'(1) CaCO₃ {pc(c9/(c9 + m9))}', f'(2) BaCl₂ {pc(bb/(bb + kk))}', f'(3) {g(mfz)} g'),
  [(P(f'(1) CaCO₃ {pc(c9*100.1/0.88)}', f'(2) BaCl₂ {pc(bb*208.3/5)}', f'(3) {g(mfz)} g'), 'أُعطيت النسب الكتلية في (1) و(2).'),
   (P(f'(1) CaCO₃ {pc(c9/(c9 + m9))}', f'(2) BaCl₂ {pc(b_bad[0]/sum(b_bad))}', f'(3) {g(mfz)} g'), 'في (2) عُدّ BaCl₂ يعطي AgCl واحدًا، وفيه أيونا كلوريد.'),
   (P(f'(1) CaCO₃ {pc(m9/(c9 + m9))}', f'(2) BaCl₂ {pc(kk/(bb + kk))}', f'(3) {g(mfz)} g'), 'بُدّل المكوّنان في (1) و(2).')],
  [f'(1) $100.1a + 84.3b = 0.88$ و$219.1a + 203.3b = 2.07$ (CaCl₂·6H₂O وMgCl₂·6H₂O) ⇒ $a = {g(c9)}$، $b = {g(m9)}$.',
   f'(2) BaCl₂ → 2 AgCl ($286.8$ g)، KBr → AgBr ($187.8$ g): $208.3a + 119.0b = 5.00$، $286.8a + 187.8b = 7.50$ ⇒ $a = {g(bb)}$، $b = {g(kk)}$.',
   f'(3) لكل مول Fe: FeS ‏87.8 وFe₂O₃ ‏79.8؛ لكل مول Zn: ZnS ‏97.4 وZnO ‏81.4 ⇒ Fe {g(fz)}، Zn {g(zz)} mol ⇒ الكتلة {g(mfz)} g.'],
  kind='تحليل'))

# ---- 380 + 374-C: علاقات كتلية بين الأصل والراسب ----
r0 = 13.2/2.9                     # 374-C: KCl/NaCl
rA = (187.8 - 169.9)/(169.9 - 143.4)  # 380-A: KCl/KBr
rB = (238 - 187.8)/(143.4 - 117)    # 380-B: NaCl/KBr
rC = (187.8 - 169.9)/(2*169.9 - 286.8)  # 380-C: BaCl2/KBr
L.append(XQ('374-C, 380',
  ('لا نعرف كتلة أي عينة، بل علاقة بين كتلتين فقط: (1) كتلة خليط KCl–NaCl نصف كتلة AgCl المترسّب منه. (2) لترسيب هاليدات خليط KCl–KBr يلزم من AgNO₃ كتلة تساوي كتلة الراسب. (3) كتلة الراسب من خليط NaCl–KBr ضعف كتلة الخليط. (4) لترسيب هاليدات خليط BaCl₂–KBr يلزم من AgNO₃ كتلة تساوي كتلة الراسب.',
   'No sample mass is known, only a relation between two masses: (1) the mass of a KCl–NaCl mixture is half the mass of AgCl precipitated from it; (2) precipitating the halides of a KCl–KBr mixture needs a mass of AgNO₃ equal to the mass of the precipitate; (3) the precipitate from a NaCl–KBr mixture is twice the mass of the mixture; (4) precipitating the halides of a BaCl₂–KBr mixture needs a mass of AgNO₃ equal to the precipitate.'),
  ('ما النسبة المولية للمكوّن الأول في كل خليط؟', 'What is the n/n% of the first-named component in each mixture?'),
  P(*[f'({i + 1}) {pc(r/(1 + r))}' for i, r in enumerate([r0, rA, rB, rC])]),
  [(P(*[f'({i + 1}) {pc(1/(1 + r))}' for i, r in enumerate([r0, rA, rB, rC])]), 'أُعطيت نسبة المكوّن الثاني.'),
   (P(f'(1) {pc(r0*74.6/(r0*74.6 + 58.5))}', f'(2) {pc(rA*74.6/(rA*74.6 + 119))}', f'(3) {pc(rB*58.5/(rB*58.5 + 119))}', f'(4) {pc(rC*208.3/(rC*208.3 + 119))}'), 'هذه النسب الكتلية لا المولية.'),
   (P(f'(1) {pc(r0/(1 + r0))}', f'(2) {pc(rA/(1 + rA))}', f'(3) {pc(rB/(1 + rB))}', f'(4) {pc(rA/(1 + rA))}'), 'في (4) عُدّ BaCl₂ يحتاج AgNO₃ واحدًا ويعطي AgCl واحدًا.')],
  ['لمول $a$ من الأول و$b$ من الثاني: (1) $74.6a + 58.5b = \\tfrac12 \\times 143.4(a + b)$ ⇒ $2.9a = 13.2b$.',
   '(2) $169.9(a + b) = 143.4a + 187.8b$ ⇒ $26.5a = 17.9b$. (3) $143.4a + 187.8b = 2(58.5a + 119b)$ ⇒ $26.4a = 50.2b$.',
   '(4) BaCl₂ يحتاج مولين من AgNO₃ ويعطي 2 AgCl: $169.9(2a + b) = 286.8a + 187.8b$ ⇒ $53.0a = 17.9b$.'],
  kind='استنتاج'))

# ---- 381 + 382-B ----
zq, mq = S(1, 1, 8.820/VS, 1, 1.35, 10.878/VS)
fe, mgb = S(1, 1, 1.225/VS, 162.2, 95.3, 6.768)
sr, ba = S(183.7, 233.4, 5.3355, 452.8/3, 601.9/3, 4.5188)
msb = 2*(sr*158.6 + ba*208.3)
L.append(XQ('381, 382-B',
  ('(1) خليط خارصين–مغنيسيوم يطلق 8.820 dm³ من H₂ (قياسية) مع حمض مخفف، وخليط خارصين–ألومنيوم له الكتلة نفسها وفيه كتلة الخارصين نفسها يطلق 10.878 dm³. (2) عينة حديد–مغنيسيوم تطلق 1.225 dm³ من H₂ مع HCl، وعينة مماثلة تؤكسَد بالكلور فتعطي 6.768 g من الكلوريدات. (3) قُسم محلول خليط SrCl₂–BaCl₂ قسمين متساويين: الأول مع H₂SO₄ أعطى 5.3355 g، والثاني مع فوسفات الصوديوم أعطى 4.5188 g (Sr = 87.6، P = 31.0).',
   '(1) A zinc–magnesium mixture evolves 8.820 dm³ H₂ (standard) from dilute acid; a zinc–aluminium mixture of the same mass and the same mass of zinc evolves 10.878 dm³. (2) An iron–magnesium sample evolves 1.225 dm³ H₂ with HCl; an identical sample oxidised by chlorine gives 6.768 g metal chloride. (3) A SrCl₂–BaCl₂ solution was split into two equal parts: the first with H₂SO₄ gave 5.3355 g, the second with sodium phosphate gave 4.5188 g (Sr = 87.6, P = 31.0).'),
  ('ما كتلة الخليط في (1)، والنسبة الكتلية للحديد في (2)، وكتلة خليط الكلوريدات في (3)؟', 'What is the mass of the mixture in (1), the w/w% of iron in (2), and the mass of the chloride mixture in (3)?'),
  P(f'(1) {g(zq*65.4 + mq*24.3, 4)} g', f'(2) Fe {pc(fe*55.8/(fe*55.8 + mgb*24.3))}', f'(3) {g(msb)} g'),
  [(P(f'(1) {g(zq*65.4 + mq*24.3, 4)} g', f'(2) Fe {pc(fe/(fe + mgb))}', f'(3) {g(msb/2)} g'), 'في (2) أُعطيت النسبة المولية، وفي (3) نُسي أن كل قسم نصف المحلول.'),
   (P(f'(1) {g(zq*65.4, 4)} g', f'(2) Fe {pc(fe*55.8/(fe*55.8 + mgb*24.3))}', f'(3) {g(msb)} g'), 'في (1) أُعطيت كتلة الخارصين وحده لا كتلة الخليط.'),
   (P(f'(1) {g(zq*65.4 + mq*24.3, 4)} g', f'(2) Fe {pc(comp(*S(1, 1, 1.225/VN, 162.2, 95.3, 6.768), 55.8, 24.3)[1])}', f'(3) {g(msb)} g'), 'في (2) استُعمل الحجم المولي العادي 22.41 بدل القياسي 24.5.')],
  [f'(1) Al بكتلة Mg نفسها يعطي $\\tfrac{{24.3}}{{27.0}} \\times 1.5 = 1.35$ مول H₂ لكل مول Mg: $z + m = 0.360$، $z + 1.35m = 0.444$ ⇒ Mg {g(mq)}، Zn {g(zq)} mol ⇒ الكتلة {g(zq*65.4 + mq*24.3, 4)} g (منها Zn {g(zq*65.4)} g).',
   f'(2) مع HCl يتكوّن Fe²⁺: $a + b = 0.0500$؛ مع الكلور FeCl₃ (162.2) وMgCl₂ (95.3): $162.2a + 95.3b = 6.768$ ⇒ Fe {g(fe)} mol.',
   f'(3) في كل قسم: $183.7x + 233.4y = 5.3355$ و$150.9x + 200.6y = 4.5188$ (ثلث كتلة الفوسفات لكل مول فلز) ⇒ $x = {g(sr)}$، $y = {g(ba)}$ ⇒ الخليط كله $2(158.6x + 208.3y) = {g(msb)}$ g.'],
  kind='تحليل'))

write('../questions/4-4.json', 'مخاليط من مركبين: مركبات غير عضوية', L)
