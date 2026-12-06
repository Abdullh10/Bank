# الجزء 4، الدرس 2: مسائل عامة 2 — مكوّن واحد يتفاعل (348–356) بأسلوب السؤال المطوَّر
from qlib import *
from figlib import flow_png
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'
VS, VN = 24.5, 22.41

# ---- 348 ----
mC = 6.2/44*12; nCa = 0.2801/VN; dCO2 = 1.05/44
L.append(XQ('348',
  ('في مختبر لتحليل المواد الخام: (1) أُحرقت 2.50 g من الفحم البني، وامتُص CO₂ الناتج في محلول NaOH فزادت كتلته 6.20 g. (2) 1.00 g من كربيد الكالسيوم (CaC₂) التجاري يطلق مع الماء 280.1 cm³ من الأسيتيلين في الظروف العادية (الشوائب لا تطلق غازًا). (3) سُخّنت 3.50 g من حجر جيري فبقي 2.45 g من مادة صلبة (كتلة الشوائب لا تتغير).',
   'In a raw-materials laboratory: (1) 2.50 g of brown coal was burned and the CO₂ absorbed in NaOH solution, increasing its mass by 6.20 g. (2) 1.00 g of commercial calcium carbide (CaC₂) evolves 280.1 cm³ acetylene in normal state with water (the impurity evolves no gas). (3) 3.50 g limestone was heated and 2.45 g solid remained (the impurity mass does not change).'),
  ('ما نسبة الكربون في الفحم، ونسبة الشوائب في الكربيد وفي الحجر الجيري (بالكتلة)؟', 'What is the carbon content of the coal, and the impurity content of the carbide and of the limestone (w/w%)?'),
  P(f'(1) C {pc(mC/2.5)}', f'(2) {pc(1 - nCa*64.1)}', f'(3) {pc(1 - dCO2*100/3.5)}'),
  [(P(f'(1) C {pc(12/44)}', f'(2) {pc(1 - nCa*64.1)}', f'(3) {pc(1 - dCO2*100/3.5)}'), 'قُسمت كتلة الكربون على زيادة كتلة المحلول (6.20 g) بدل كتلة العينة (2.50 g).'),
   (P(f'(1) C {pc(mC/2.5)}', f'(2) {pc(1 - 0.2801/VS*64.1)}', f'(3) {pc(1 - dCO2*100/3.5)}'), 'في (2) استُعمل الحجم المولاري 24.5 لغاز في الظروف العادية.'),
   (P(f'(1) C {pc(mC/2.5)}', f'(2) {pc(1 - nCa*64.1)}', f'(3) {pc(1 - 2.45/3.5)}'), 'في (3) عُدّت الكتلة المتبقية كلها شوائب، وهي CaO والشوائب معًا.')],
  [f'(1) $m(\\text{{C}}) = 6.20\\times12/44 = {g(mC)}$ g ⇒ ${pc(mC/2.5)}$.',
   f'(2) $n(\\text{{C}}_2\\text{{H}}_2) = 0.2801/22.41 = {g(nCa)}$ = $n(\\text{{CaC}}_2)$ ⇒ $m = {g(nCa*64.1)}$ g ⇒ الشوائب ${pc(1 - nCa*64.1)}$.',
   f'(3) CO₂ المنطلق $= 1.05$ g ⇒ ${g(dCO2)}$ mol = CaCO₃ ${g(dCO2*100)}$ g ⇒ الشوائب ${pc(1 - dCO2*100/3.5)}$.'],
  diff='متوسط'))

# ---- 349 ----
r = [('(1)', 'C₆H₁₄–C₆H₁₂', 1.00, 0.76/160, 84, 86, 'Br₂ 0.76 g'),
     ('(2)', 'C₈H₁₈–C₈H₁₆', 2.50, 0.2188/VS, 112, 114, 'HCl 218.8 cm³'),
     ('(3)', 'C₆H₁₂ (حلقي) – C₅H₈', 2.00, 2.35/160/2, 68, 84, 'Br₂ 2.35 g')]
res = []
for lab, _, m, n, Mr, Mo, _ in r:
    mr = n*Mr; no = (m - mr)/Mo; res.append((mr/m, n/(n + no)))
L.append(XQ('349',
  ('في كل خليط من الجدول يتفاعل مكوّن واحد فقط بالإضافة: (1) هكسان وهكسين مع البروم، (2) أوكتان وأوكتين مع HCl (ظروف قياسية)، (3) هكسان حلقي وأيزوبرين مع البروم.',
   'In each mixture of the table only one component reacts by addition: (1) hexane and hexene with bromine, (2) octane and octene with HCl (standard state), (3) cyclohexane and isoprene with bromine.'),
  ('ما النسبة الكتلية والمولية للمكوّن غير المشبع في كل خليط؟', 'What are the w/w% and n/n% of the unsaturated component in each mixture?'),
  P(*[f'{lab} {pc(w)} w · {pc(x)} n' for (lab, *_), (w, x) in zip(r, res)]),
  [(P(*[f'{lab} {pc(x)} w · {pc(w)} n' for (lab, *_), (w, x) in zip(r, res)]), 'بُدّلت النسبتان الكتلية والمولية.'),
   (P(f'(1) {pc(res[0][0])} w · {pc(res[0][1])} n', f'(2) {pc(res[1][0])} w · {pc(res[1][1])} n', f'(3) {pc(2.35/160*68/2)} w · {pc((2.35/160)/((2.35/160) + (2 - 2.35/160*68)/84))} n'), 'في (3) نُسي أن الأيزوبرين يضيف جزيئي بروم، فضوعفت كميته.'),
   (P(f'(1) {pc(res[0][0])} w · {pc(res[0][1])} n', f'(2) {pc(0.2188/VN*112/2.5)} w · {pc(res[1][1])} n', f'(3) {pc(res[2][0])} w · {pc(res[2][1])} n'), 'في (2) استُعمل الحجم المولاري 22.41 للحساب الكتلي.')],
  [f'(1) Br₂ $= 0.76/160 = 0.00475$ mol = الهكسين ⇒ $0.399$ g ⇒ {pc(res[0][0])}؛ الهكسان $0.601/86 = 0.00699$ ⇒ {pc(res[0][1])} مولًا.',
   f'(2) HCl $= 0.2188/24.5 = {g(r[1][3])}$ = الأوكتين ⇒ ${g(r[1][3]*112)}$ g ⇒ {pc(res[1][0])}؛ بالمول {pc(res[1][1])}.',
   f'(3) Br₂ $= 2.35/160 = 0.01469$ ⇒ الأيزوبرين $0.00734$ mol (رابطتان) ⇒ $0.499$ g ⇒ {pc(res[2][0])}؛ بالمول {pc(res[2][1])}.'],
  stimulus={'headers': ['الخليط · Mixture', 'الكتلة · mass', 'الكاشف · reagent'],
            'rows': [[x[0] + ' ' + x[1], f'{x[2]:.2f} g', x[6]] for x in r]},
  kind='تحليل'))

# ---- 349-D + 350 ----
npy = 9.55/160/4; ne = 0.2663/VS*2; nal = 4.91/108/2
L.append(XQ('349-D, 350',
  ('محاليل في الأسيتون، والأسيتون لا يتفاعل: (1) 3.00 g من خليط البيرول والأسيتون تتفاعل مع 9.55 g من البروم مع التبريد (C₄H₄NH + 4 Br₂ → C₄Br₄NH + 4 HBr). (2) 3.00 g من خليط الإيثانول والأسيتون تطلق 266.3 cm³ من الهيدروجين (ظروف قياسية) مع الصوديوم. (3) 2.00 g من خليط الإيثانال والأسيتون ترسّب 4.91 g من الفضة.',
   'Solutions in acetone, which does not react: (1) 3.00 g of a pyrrole–acetone mixture reacts with 9.55 g bromine under cooling (C₄H₄NH + 4 Br₂ → C₄Br₄NH + 4 HBr). (2) 3.00 g of an ethanol–acetone mixture evolves 266.3 cm³ hydrogen (standard state) with sodium. (3) 2.00 g of an ethanal–acetone mixture precipitates 4.91 g silver.'),
  ('ما النسبة الكتلية للمكوّن المتفاعل في كل خليط؟', 'What is the mass percentage of the reacting component in each mixture?'),
  P(f'(1) {pc(npy*67/3)}', f'(2) {pc(ne*46/3)}', f'(3) {pc(nal*44/2)}'),
  [(P(f'(1) {pc(9.55/160*67/3)}', f'(2) {pc(ne*46/3)}', f'(3) {pc(nal*44/2)}'), 'في (1) أُخذ جزيء بروم واحد لكل جزيء بيرول بدل أربعة.'),
   (P(f'(1) {pc(npy*67/3)}', f'(2) {pc(ne/2*46/3)}', f'(3) {pc(nal*2*44/2)}'), 'أُخذ مول H₂ لكل مول إيثانول (والصحيح مولان)، وAg واحد لكل ألدهيد (والصحيح اثنان).'),
   (P(f'(1) {pc(npy*67/3)}', f'(2) {pc(ne*46/3)}', f'(3) {pc(nal*58/2)}'), 'في (3) استُعملت الكتلة المولية للأسيتون (58) بدل الإيثانال (44).')],
  [f'(1) Br₂ $= 9.55/160 = {g(9.55/160)}$ ⇒ البيرول $= {g(npy)}$ mol ⇒ ${g(npy*67)}$ g ⇒ {pc(npy*67/3)}.',
   f'(2) H₂ $= 0.2663/24.5 = {g(ne/2)}$ ⇒ الإيثانول $= {g(ne)}$ mol ⇒ ${g(ne*46)}$ g ⇒ {pc(ne*46/3)}.',
   f'(3) Ag $= 4.91/108 = {g(2*nal)}$ ⇒ الإيثانال ${g(nal)}$ mol ⇒ ${g(nal*44)}$ g ⇒ {pc(nal*44/2)}.'],
  kind='تحليل'))

# ---- 351 ----
nH = 3.675/VS; mAl = nH/1.5*27; nH2 = 1.245/VN; mAl2 = nH2/1.5*27
L.append(XQ('351',
  ('(1) 3.20 g من مسحوق سبيكة نحاس وألومنيوم تتفاعل مع HCl فينطلق 3.675 dm³ من الهيدروجين (ظروف قياسية). (2) 2.50 g من سبيكة مغنيسيوم وألومنيوم تذوب في فائض من NaOH فينطلق 1.245 dm³ من الهيدروجين (ظروف عادية).',
   '(1) 3.20 g of a copper–aluminium alloy powder reacts with hydrochloric acid, evolving 3.675 dm³ hydrogen (standard state). (2) 2.50 g of a magnesium–aluminium alloy is dissolved in excess NaOH, evolving 1.245 dm³ hydrogen (normal state).'),
  ('ما كتلة النحاس في (1)، والنسبة الكتلية للألومنيوم في السبيكتين؟', 'What mass of copper is in (1), and the aluminium mass percentage in the two alloys?'),
  P(f'(1) Cu {g(3.2 - mAl)} g · Al {pc(mAl/3.2)}', f'(2) Al {pc(mAl2/2.5)}'),
  [(P(f'(1) Cu {g(3.2 - nH/3*27)} g · Al {pc(nH/3*27/3.2)}', f'(2) Al {pc(nH2/3*27/2.5)}'), 'أُخذت 3 جزيئات H₂ لكل ذرة Al بدل 3 لكل ذرتين (2 Al → 3 H₂).'),
   (P(f'(1) Cu {g(3.2 - mAl)} g · Al {pc(mAl/3.2)}', f'(2) Al {pc(1 - mAl2/2.5)}'), 'في (2) عُدّ المغنيسيوم المتفاعل مع NaOH، والذي يذوب هو الألومنيوم.'),
   (P(f'(1) Cu {g(3.2 - mAl)} g · Al {pc(mAl/3.2)}', f'(2) Al {pc(1.245/VS/1.5*27/2.5)}'), 'في (2) استُعمل الحجم المولاري 24.5 لغاز في الظروف العادية.')],
  [f'(1) النحاس لا يتفاعل: 2 Al + 6 HCl → 2 AlCl₃ + 3 H₂؛ H₂ $= 3.675/24.5 = 0.150$ ⇒ Al 0.100 mol = 2.70 g ⇒ Cu 0.50 g، وAl {pc(mAl/3.2)}.',
   f'(2) مع NaOH يذوب Al فقط: H₂ $= 1.245/22.41 = {g(nH2)}$ ⇒ Al ${g(nH2/1.5)}$ mol = ${g(mAl2)}$ g ⇒ {pc(mAl2/2.5)} (والمغنيسيوم {pc(1 - mAl2/2.5)}).'],
  diff='متوسط'))

# ---- 352 ----
nAgCl = 0.2453/143.5; nMgO = 0.3316/40.3
L.append(XQ('352',
  ('(1) أُذيب 5.00 g من نترات الصوديوم الملوثة بكلوريد الصوديوم في الماء، وأُضيف فائض من AgNO₃ فترسّب 245.3 mg. (2) أُذيب 3.0000 g من خليط MgSO₄ وAl₂(SO₄)₃ في الماء، وأُضيف فائض من NaOH، ثم سُخّن الراسب فتحول إلى أكسيد فلز كتلته 0.3316 g. (Mg = 24.3)',
   '(1) 5.00 g sodium nitrate contaminated with sodium chloride was dissolved in water; excess silver nitrate gave a 245.3 mg precipitate. (2) 3.0000 g of a MgSO₄–Al₂(SO₄)₃ mixture was dissolved in water and excess NaOH added; the precipitate was heated to a metal oxide of mass 0.3316 g. (Mg = 24.3)'),
  ('ما النسبة الكتلية لـ NaCl في (1) ولـ MgSO₄ في (2)؟', 'What is the mass percentage of NaCl in (1) and of MgSO₄ in (2)?'),
  P(f'(1) NaCl {pc(nAgCl*58.5/5)}', f'(2) MgSO₄ {pc(nMgO*120.4/3)}'),
  [(P(f'(1) NaCl {pc(0.2453/5)}', f'(2) MgSO₄ {pc(nMgO*120.4/3)}'), 'عُدّت كتلة الراسب AgCl كتلةَ NaCl.'),
   (P(f'(1) NaCl {pc(nAgCl*58.5/5)}', f'(2) MgSO₄ {pc(0.3316/58.3*120.4/3)}'), 'عُدّت الكتلة 0.3316 g كتلة Mg(OH)₂، وهي كتلة MgO بعد التسخين.'),
   (P(f'(1) NaCl {pc(nAgCl*58.5/5)}', f'(2) MgSO₄ {pc(1 - 0.3316/102*342.2/3)}'), 'عُدّ الأكسيد Al₂O₃، وفائض NaOH يذيب هيدروكسيد الألومنيوم فلا يبقى في الراسب إلا Mg(OH)₂.')],
  [f'(1) AgCl $= 0.2453/143.5 = {g(nAgCl)}$ mol = NaCl ⇒ ${g(nAgCl*58.5)}$ g ⇒ {pc(nAgCl*58.5/5)}.',
   'فائض NaOH يذيب Al(OH)₃ (مذبذب) ⇒ الراسب Mg(OH)₂ فقط ⇒ الأكسيد MgO.',
   f'(2) MgO $= 0.3316/40.3 = {g(nMgO)}$ mol = MgSO₄ ⇒ ${g(nMgO*120.4)}$ g ⇒ {pc(nMgO*120.4/3)}.'],
  kind='تحليل'))

# ---- 353 + 354 ----
L.append(XQ('353–354',
  ('من التحليل العنصري إلى التركيب: (1) نترات صوديوم ملوثة بـ NaCl فيها 3.03% كلور. (2) بنزين ملوث بالكلوروبنزين فيه 3.16% كلور. (3) خليط KCl وCaCl₂ فيه 5.00% بوتاسيوم. (4) خليط KI وKNO₃ كتلته تساوي كتلة الراسب المتكوّن مع فائض AgNO₃. (5) خليط MgCl₂ وBaCl₂ كتلته تساوي كتلة الراسب المتكوّن مع فائض H₂SO₄.',
   'From elemental analysis to composition: (1) sodium nitrate contaminated with NaCl containing 3.03 w/w% chlorine. (2) Benzene contaminated with chlorobenzene containing 3.16 w/w% chlorine. (3) A KCl–CaCl₂ mixture containing 5.00 w/w% potassium. (4) A KI–KNO₃ mixture whose mass equals that of the precipitate formed with excess AgNO₃. (5) A MgCl₂–BaCl₂ mixture whose mass equals that of the precipitate formed with excess sulfuric acid.'),
  ('ما النسبة الكتلية للمكوّن الأول المذكور في كل خليط؟', 'What is the mass percentage of the first-named contaminant/component in each case?'),
  P('(1) NaCl 4.99%', '(2) C₆H₅Cl 10.0%', f'(3) KCl {pc(0.05*74.6/39.1)}', f'(4) KNO₃ {pc(1 - 166/235)}', f'(5) BaCl₂ {pc(208.2/233.4)}'),
  [(P('(1) NaCl 3.03%', '(2) C₆H₅Cl 3.16%', '(3) KCl 5.00%', f'(4) KNO₃ {pc(1 - 166/235)}', f'(5) BaCl₂ {pc(208.2/233.4)}'), 'عُدّت نسبة العنصر نسبة المركّب نفسه.'),
   (P('(1) NaCl 4.99%', '(2) C₆H₅Cl 10.0%', f'(3) KCl {pc(0.05*74.6/39.1)}', f'(4) KNO₃ {pc(166/235)}', f'(5) BaCl₂ {pc(1 - 208.2/233.4)}'), 'في (4) و(5) بُدّلت النسبتان: $166/235$ هي نسبة KI لا KNO₃.'),
   (P('(1) NaCl 4.99%', '(2) C₆H₅Cl 10.0%', f'(3) KCl {pc(0.05*74.6/39.1)}', f'(4) KNO₃ {pc(1 - 166/(235 + 101.1))}', f'(5) BaCl₂ {pc(208.2/(233.4 + 95.3))}'), 'أُضيفت كتلة المكوّن غير المتفاعل إلى كتلة الراسب.')],
  ['(1) NaCl $= 3.03\\times58.5/35.5 = 4.99\\%$. (2) C₆H₅Cl $= 3.16\\times112.5/35.5 = 10.0\\%$. (3) KCl $= 5.00\\times74.6/39.1 = 9.54\\%$.',
   '(4) KI → AgI فقط: $m(\\text{KI})\\times235/166 = m_{كلي}$ ⇒ KI $= 166/235 = 70.6\\%$ ⇒ KNO₃ 29.4%.',
   '(5) BaCl₂ → BaSO₄ فقط: $m(\\text{BaCl}_2)\\times233.4/208.2 = m_{كلي}$ ⇒ BaCl₂ 89.2%.'],
  kind='تحليل'))

# ---- 355 + 356 ----
nH = 0.5513/VS; mCa = nH*40.1; nO = (1.05 - mCa)/56.1; nO2 = (1.05 - 0.5513/VN*40.1)/56.1
x = 19.23/16; mO = 100 - x*40.1; y = mO/56.1
z = 15/44; k = (100 - z*100)/56.1
L.append(XQ('355–356',
  ('عيّنات من الكالسيوم والجير المحروق تُخزَّن مدة: (1) 1.56 g من جير محروق (CaO) فيه CaCO₃ مع فائض HCl تطلق 245.0 cm³ من CO₂. (2) 1.05 g من كالسيوم تأكسد جزئيًا تطلق مع HCl ‏551.3 cm³ من الهيدروجين. (3) عينة كالسيوم مؤكسدة جزئيًا أُحرقت تمامًا فزادت كتلتها 19.23%. (4) جير محروق فيه CaCO₃ سُخّن حتى ثبتت كتلته فنقصت 15.0%. (الحجوم في الظروف القياسية.)',
   'Calcium and burnt-lime samples were stored for a while: (1) 1.56 g burnt lime (CaO) containing CaCO₃ evolves 245.0 cm³ CO₂ with excess HCl. (2) 1.05 g of partly oxidised calcium evolves 551.3 cm³ hydrogen with HCl. (3) A partly oxidised calcium sample was completely burned and its mass rose by 19.23%. (4) Burnt lime containing CaCO₃ was heated to constant mass and lost 15.0%. (Volumes in standard state.)'),
  ('ما النسبة المئوية (بالمول) لما تحوّل من المادة الأصلية في كل حالة: CaO إلى كربونات في (1) و(4)، وCa إلى أكسيد في (2) و(3)؟', 'What percentage (by moles) of the original substance was transformed in each case: CaO to carbonate in (1) and (4), Ca to oxide in (2) and (3)?'),
  P('(1) 50.0%', f'(2) {pc(nO/(nO + nH))}', f'(3) {pc(y/(x + y))}', f'(4) {pc(z/(z + k))}'),
  [(P('(1) 64.1%', f'(2) {pc((1.05 - mCa)/1.05)}', f'(3) {pc(mO/100)}', '(4) 34.1%'), 'هذه نسب كتلية للمكوّن الثاني في العينة لا نسب ما تحوّل بالمول.'),
   (P('(1) 50.0%', f'(2) {pc(nO/(nO + nH))}', f'(3) {pc(x/(x + y))}', f'(4) {pc(z/(z + k))}'), 'في (3) أُخذت نسبة الكالسيوم الذي لم يتأكسد بدل الذي تأكسد.'),
   (P('(1) 50.0%', f'(2) {pc(nO2/(nO2 + 0.5513/VN))}', f'(3) {pc(y/(x + y))}', f'(4) {pc(z/(z + k))}'), 'في (2) استُعمل الحجم المولاري العادي 22.41 والمطلوب ظروف قياسية.')],
  ['(1) CO₂ 0.0100 mol ⇒ CaCO₃ 1.00 g؛ CaO $0.56$ g = 0.0100 mol ⇒ تحوّل $0.01/0.02 = 50.0\\%$.',
   f'(2) H₂ $= {g(nH)}$ = Ca ⇒ ${g(mCa)}$ g؛ CaO $= {g(1.05 - mCa)}$ g = ${g(nO)}$ mol ⇒ {pc(nO/(nO + nH))}. (3) لكل 100 g: الزيادة = أكسجين الكالسيوم الحر ⇒ Ca $= 19.23/16 = {g(x)}$ mol، CaO ${g(y)}$ mol ⇒ {pc(y/(x + y))}.',
   f'(4) لكل 100 g: CO₂ 15.0 g = {g(z)} mol = CaCO₃ (34.1 g)؛ CaO $65.9/56.1 = {g(k)}$ ⇒ {pc(z/(z + k))}.'],
  kind='تحليل'))

write('../questions/4-2.json', 'مسائل عامة 2', L)
