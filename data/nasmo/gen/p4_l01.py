# الجزء 4، الدرس 1: مسائل عامة 1 في المخاليط (341–347) بأسلوب السؤال المطوَّر
from qlib import *
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
VS = 24.5
A = dict(Zn=65.4, Cu=63.5, Mg=24.3, Al=27.0, K=39.1, Na=23.0, Ca=40.1)

# ---- 341 ----
nZn = 3/A['Zn']; nC = 0.02; nHx = 0.9/84
L.append(XQ('341',
  ('في مختبر لمراقبة الجودة: (1) 5.00 g من سبيكة نحاس وخارصين فيها 40% نحاسًا بالكتلة مع فائض من HCl، (2) 5.00 g من خليط CaCO₃ وCaO فيه 40% CaCO₃ بالكتلة مع فائض من HCl، (3) 3.00 g من خليط هكسان وهكسين فيه 30% هكسينًا يُعالج بمحلول بروم في CCl₄ تركيزه 16.0 g/dm³ (إضافة فقط).',
   'In a quality-control laboratory: (1) 5.00 g of a copper–zinc alloy containing 40 w/w% copper with excess HCl; (2) 5.00 g of a CaCO₃–CaO mixture containing 40 w/w% CaCO₃ with excess HCl; (3) 3.00 g of a hexane–hexene mixture containing 30 w/w% hexene treated with bromine in CCl₄ at 16.0 g/dm³ (addition only).'),
  ('ما حجم الغاز في (1) و(2) (ظروف قياسية)، وحجم محلول البروم الذي يزول لونه في (3)؟', 'What volume of gas evolves in (1) and (2) (standard state), and what volume of the bromine solution is decolourised in (3)?'),
  P(f'(1) H₂ {g(nZn*VS)} dm³', f'(2) CO₂ {g(nC*VS)} dm³', f'(3) {g(nHx*160/16*1000)} cm³'),
  [(P(f'(1) H₂ {g(2/A["Cu"]*VS + nZn*VS)} dm³', f'(2) CO₂ {g(nC*VS)} dm³', f'(3) {g(nHx*160/16*1000)} cm³'), 'افتُرض أن النحاس يتفاعل أيضًا مع HCl، وهو لا يطلق الهيدروجين منه.'),
   (P(f'(1) H₂ {g(2/A["Zn"]*VS)} dm³', f'(2) CO₂ {g(0.03*VS)} dm³', f'(3) {g(2.1/84*160/16*1000)} cm³'), 'بُدّلت النسب: أُخذت 40% للمكوّن المتفاعل بدل 60% أو العكس في كل خليط.'),
   (P(f'(1) H₂ {g(nZn*VS)} dm³', f'(2) CO₂ {g(nC*VS + 3/56*VS)} dm³', f'(3) {g(nHx*160/16*1000)} cm³'), 'افتُرض أن CaO يطلق غازًا مع HCl، وهو يعطي ماءً وCaCl₂ فقط.')],
  [f'(1) الخارصين $3.00$ g ⇒ $n = 3.00/65.4 = {g(nZn)}$ ⇒ H₂ $= {g(nZn*VS)}\\ \\text{{dm}}^3$ (النحاس لا يتفاعل).',
   f'(2) CaCO₃ 2.00 g = 0.0200 mol ⇒ CO₂ $= 0.0200\\times24.5 = {g(nC*VS)}\\ \\text{{dm}}^3$.',
   f'(3) الهكسين 0.900 g ⇒ ${g(nHx)}$ mol ⇒ Br₂ ${g(nHx*160)}$ g ⇒ $V = {g(nHx*160)}/16.0 = {g(nHx*10)}\\ \\text{{dm}}^3$.'],
  diff='متوسط', order='asc'))

# ---- 342 + 344 (نسب كمية المادة) ----
M1 = 0.1*A['Cu'] + 0.9*A['Zn']; n1 = 5/M1; h1 = 0.9*n1
M2 = 0.1*A['Mg'] + 0.9*A['Al']; n2 = 3/M2; h2 = 1.5*0.9*n2
M3 = 0.4*A['K'] + 0.6*A['Na']; n3 = 2/M3; h3 = n3/2
M4 = 0.3*A['Zn'] + 0.7*A['Al']; n4 = 4/M4; h4 = 0.3*n4 + 1.5*0.7*n4
L.append(XQ('342, 344',
  ('أربع سبائك تُعطى تراكيبها بنسب كمية المادة (mol%)، وتُعالج كما في الجدول. الحجوم في الظروف القياسية.',
   'Four alloys whose compositions are given as amount-of-substance percentages (n/n%) are treated as in the table. Volumes are in standard state.'),
  ('ما حجم الهيدروجين الناتج في كل حالة؟', 'What volume of hydrogen evolves in each case?'),
  P(f'(1) {g(h1*VS)}', f'(2) {g(h2*VS)}', f'(3) {g(h3*VS)}', f'(4) {g(h4*VS)} dm³'),
  [(P(f'(1) {g(0.9*5/A["Zn"]*VS)}', f'(2) {g(1.5*0.9*3/A["Al"]*VS)}', f'(3) {g(0.6*2/A["Na"]/2*VS + 0.4*2/A["K"]/2*VS)}', f'(4) {g(0.3*4/A["Zn"]*VS + 1.5*0.7*4/A["Al"]*VS)} dm³'), 'عوملت النسب المولية كأنها نسب كتلية.'),
   (P(f'(1) {g(h1*VS)}', f'(2) {g(0.9*n2*VS)}', f'(3) {g(n3*VS)}', f'(4) {g((0.3 + 0.7)*n4*VS)} dm³'), 'أُخذ مول H₂ لكل مول فلز مهما كانت شحنته (Al يعطي 1.5 H₂، وK وNa 0.5).'),
   (P(f'(1) {g(h1*VS)}', f'(2) {g(h2*VS + 0.1*n2*VS)}', f'(3) {g(h3*VS)}', f'(4) {g(h4*VS)} dm³'), 'في (2) افتُرض أن المغنيسيوم يذوب في NaOH، وهو لا يتفاعل معه.')],
  [f'الكتلة المولية المتوسطة: (1) $0.1\\times63.5 + 0.9\\times65.4 = {g(M1, 4)}$ ⇒ $n = {g(n1)}$، Zn 90% ⇒ H₂ ${g(h1)}$ mol.',
   f'(2) $\\bar{{M}} = {g(M2, 4)}$ ⇒ $n = {g(n2)}$؛ مع NaOH يتفاعل Al فقط: H₂ $= 1.5\\times0.9n = {g(h2)}$.',
   f'(3) K–Na مع الماء: $\\bar{{M}} = {g(M3, 4)}$، H₂ $= n/2 = {g(h3)}$. (4) Zn–Al مع HCl: $\\bar{{M}} = {g(M4, 4)}$، H₂ $= 0.3n + 1.05n = {g(h4)}$ mol.'],
  stimulus={'headers': ['السبيكة · Alloy', 'التركيب · n/n%', 'الكتلة · mass', 'الكاشف · reagent'],
            'rows': [['(1) Cu–Zn', 'Cu 10%', '5.00 g', 'HCl (excess)'], ['(2) Mg–Al', 'Mg : Al = 1 : 9', '3.00 g', 'NaOH (excess)'],
                     ['(3) K–Na', 'K 40%', '2.00 g', 'H₂O'], ['(4) Zn–Al', 'Zn 30%', '4.00 g', 'HCl (excess)']]},
  kind='تحليل'))

# ---- 343 + 344-C ----
h = 2/A['Zn'] + 1.5*3/A['Al']; nCa = 0.003; nMg = 0.7/84.3
Mp = 0.2*58 + 0.8*44; np_ = 3/Mp
L.append(XQ('343, 344-C',
  ('(1) 5.00 g من سبيكة خارصين وألومنيوم نسبة كتلتيهما 2 : 3 مع فائض من NaOH. (2) 1.00 g من خليط CaCO₃ وMgCO₃ فيه 30% CaCO₃ بالكتلة مع فائض من HCl. (3) اختزال 3.00 g من خليط بروبانال وإيثانال فيه 20 mol% بروبانال بالهيدروجين. الحجوم في الظروف القياسية.',
   '(1) 5.00 g of a zinc–aluminium alloy with mass ratio 2 : 3 with excess NaOH. (2) 1.00 g of a CaCO₃–MgCO₃ mixture containing 30 w/w% CaCO₃ with excess HCl. (3) Reduction of 3.00 g of a propanal–ethanal mixture containing 20 n/n% propanal with hydrogen. Volumes in standard state.'),
  ('ما حجم الغاز الناتج في (1) و(2)، وحجم الهيدروجين اللازم في (3)؟', 'What volume of gas evolves in (1) and (2), and what volume of hydrogen is needed in (3)?'),
  P(f'(1) {g(h*VS)} dm³', f'(2) {g((nCa + nMg)*VS*1000)} cm³', f'(3) {g(np_*VS)} dm³'),
  [(P(f'(1) {g(1.5*3/A["Al"]*VS)} dm³', f'(2) {g((nCa + nMg)*VS*1000)} cm³', f'(3) {g(np_*VS)} dm³'), 'افتُرض أن الخارصين لا يذوب في NaOH، وهو مذبذب يطلق الهيدروجين منه.'),
   (P(f'(1) {g(h*VS)} dm³', f'(2) {g(1/100*VS*1000)} cm³', f'(3) {g(np_*VS)} dm³'), 'حُسب الخليط كله كأنه CaCO₃.'),
   (P(f'(1) {g(h*VS)} dm³', f'(2) {g((nCa + nMg)*VS*1000)} cm³', f'(3) {g(3/(0.2*44 + 0.8*58)*VS)} dm³'), 'بُدّلت النسبتان في (3): البروبانال 20% لا 80%.')],
  [f'(1) Zn 2.00 g و Al 3.00 g؛ كلاهما يذوب في NaOH: H₂ $= 2.00/65.4 + 1.5\\times3.00/27.0 = {g(h)}$ mol ⇒ ${g(h*VS)}\\ \\text{{dm}}^3$.',
   f'(2) CaCO₃ $0.300/100 = 0.00300$، MgCO₃ $0.700/84.3 = {g(nMg)}$ ⇒ CO₂ $= {g(nCa + nMg)}$ mol ⇒ ${g((nCa + nMg)*VS*1000)}\\ \\text{{cm}}^3$.',
   f'(3) $\\bar{{M}} = 0.2\\times58 + 0.8\\times44 = {g(Mp)}$ ⇒ $n = {g(np_)}$ mol، ولكل ألدهيد H₂ واحد ⇒ ${g(np_*VS)}\\ \\text{{dm}}^3$.'],
  diff='متوسط'))

# ---- 345 (A+B) ----
def mixc(d, MM):
    T = sum(d.values()); W = sum(MM[k]*v for k, v in d.items())
    return P(*[f'{k} {pc(v/T)}' for k, v in d.items()]), P(*[f'{k} {pc(MM[k]*v/W)}' for k, v in d.items()])
MM = {'Cr₂O₃': 152.0, 'KNO₃': 101.1, 'K₂CrO₄': 194.2, 'KNO₂': 85.1, 'KOH': 56.1, 'MnO₂': 86.9, 'K₂MnO₄': 197.1}
a_n, a_w = mixc({'Cr₂O₃': 0.75, 'KNO₃': 0.25, 'K₂CrO₄': 0.5, 'KNO₂': 0.75}, MM)
b_n, b_w = mixc({'MnO₂': 0.5, 'KNO₃': 0.5, 'K₂MnO₄': 0.5, 'KNO₂': 0.5}, MM)
L.append(XQ('345',
  ('في صناعة الأصباغ تُسخَّن كميات متساوية بالمول من مواد صلبة حتى يكتمل التفاعل ويخرج بخار الماء كله: (1) KOH وCr₂O₃ وKNO₃: Cr₂O₃ + 3 KNO₃ + 4 KOH → 2 K₂CrO₄ + 3 KNO₂ + 2 H₂O. (2) KOH وMnO₂ وKNO₃: MnO₂ + KNO₃ + 2 KOH → K₂MnO₄ + KNO₂ + H₂O.',
   'In the pigment industry equal amounts (in moles) of solids are heated until the reaction is complete and all the water vapour leaves: (1) KOH, Cr₂O₃ and KNO₃: Cr₂O₃ + 3 KNO₃ + 4 KOH → 2 K₂CrO₄ + 3 KNO₂ + 2 H₂O. (2) KOH, MnO₂ and KNO₃: MnO₂ + KNO₃ + 2 KOH → K₂MnO₄ + KNO₂ + H₂O.'),
  ('ما التركيب المولي للناتج الصلب في كل حالة؟', 'What is the n/n% composition of the solid product in each case?'),
  P(f'(1) {a_n}', f'(2) {b_n}'),
  [(P('(1) K₂CrO₄ 40.0% · KNO₂ 60.0%', '(2) K₂MnO₄ 50.0% · KNO₂ 50.0%'), 'افتُرض أن المواد كلها تفاعلت، والكميات المتساوية لا تطابق المعاملات: KOH هو المحدد.'),
   (P(f'(1) {mixc({"Cr₂O₃": 0.75, "KNO₃": 0.25, "K₂CrO₄": 0.5, "KNO₂": 0.75, "H₂O": 0.5}, {**MM, "H₂O": 18})[0]}', f'(2) {mixc({"MnO₂": 0.5, "KNO₃": 0.5, "K₂MnO₄": 0.5, "KNO₂": 0.5, "H₂O": 0.5}, {**MM, "H₂O": 18})[0]}'), 'أُبقي بخار الماء في الناتج، والمطلوب الناتج الصلب بعد خروجه.'),
   (P(f'(1) {a_n}', '(2) MnO₂ 33.3% · KNO₃ 33.3% · K₂MnO₄ 16.7% · KNO₂ 16.7%'), 'في (2) أُخذ ξ = 0.25 بدل 0.5 (عُدّ معامل KOH 4 كما في (1)).')],
  ['لمول واحد من كل مادة: (1) KOH هو المحدد ($1/4 < 1/3 < 1$) ⇒ $\\xi = 0.25$: يُستهلك Cr₂O₃ 0.25 وKNO₃ 0.75 وKOH 1.',
   f'يبقى Cr₂O₃ 0.75 وKNO₃ 0.25، ويتكوّن K₂CrO₄ 0.50 وKNO₂ 0.75 (المجموع 2.25) ⇒ {a_n}؛ وبالكتلة: {a_w}.',
   f'(2) KOH محدد ⇒ $\\xi = 0.5$: يبقى MnO₂ 0.5 وKNO₃ 0.5، ويتكوّن K₂MnO₄ 0.5 وKNO₂ 0.5 ⇒ 25% لكل منها؛ وبالكتلة: {b_w}.'],
  kind='تحليل'))

# ---- 346 (A+B) ----
L.append(XQ('346',
  ('(1) خُلطت كتلتان متساويتان من مسحوق الحديد والكبريت وسُخّنتا (Fe + S → FeS). (2) أُشعل خليط فيه 80% كبريتًا و20% خارصينًا بالكتلة (Zn + S → ZnS). ما تركيب الناتج بالكتلة: (أ) إذا لم يتسامَ شيء من الكبريت، (ب) إذا تسامى 40% من فائض الكبريت في (1) ونصفه في (2)؟ (Fe = 56، S = 32)',
   '(1) Equal masses of iron and sulfur powder were mixed and heated (Fe + S → FeS). (2) A mixture of 80 w/w% sulfur and 20 w/w% zinc was lit (Zn + S → ZnS). What is the composition of the product by mass (a) if no sulfur sublimes, (b) if 40% of the sulfur excess sublimes in (1) and half of it in (2)? (Fe = 56, S = 32)'),
  ('ما النسبة الكتلية لـ FeS ولـ ZnS في الحالتين؟', 'What is the mass percentage of FeS and of ZnS in the two cases?'),
  P('(1) FeS (أ) 78.6% (ب) 85.9%', f'(2) ZnS (أ) {pc(0.30581*97.4/100)} (ب) {pc(0.30581*97.4/(100 - 1.09709*32))}'),
  [(P('(1) FeS (أ) 57.1% (ب) 69.0%', f'(2) ZnS (أ) {pc(0.30581/2.5)} (ب) {pc(0.30581/(0.30581 + 1.09709))}'), 'هذه النسب بكمية المادة لا بالكتلة.'),
   (P('(1) FeS (أ) 100% (ب) 100%', f'(2) ZnS (أ) {pc(0.30581*97.4/100)} (ب) {pc(0.30581*97.4/(100 - 1.09709*32))}'), 'افتُرض في (1) أن الكتلتين المتساويتين تتفاعلان كليًا، والكبريت فائض (1.75 mol لكل mol Fe).'),
   (P('(1) FeS (أ) 78.6% (ب) 82.1%', f'(2) ZnS (أ) {pc(0.30581*97.4/100)} (ب) {pc(0.30581*97.4/(100 - 2.19419*32*0.25))}'), 'طُرح من الكبريت نصف النسبة المطلوبة (20% وربع الفائض).')],
  ['(1) لكل 56 g من كل منهما: Fe 1.00 mol وS 1.75 mol ⇒ FeS 1.00 mol (88 g) وS فائض 0.75 mol (24 g) ⇒ FeS $88/112 = 78.6\\%$.',
   '(ب) يتسامى $0.4\\times24 = 9.6$ g ⇒ FeS $88/102.4 = 85.9\\%$.',
   f'(2) لكل 100 g: Zn $20/65.4 = 0.306$ mol ⇒ ZnS 29.8 g، وS فائض 70.2 g ⇒ (أ) 29.8%؛ (ب) يبقى 35.1 g من الكبريت ⇒ ZnS {pc(0.30581*97.4/(100 - 1.09709*32))}.'],
  kind='تحليل'))

# ---- 347 (A+B) ----
n = {'KOH': 1/56.1, 'Cr₂O₃': 1/152.0, 'KNO₃': 1/101.1}
xi = min(n['KOH']/4, n['KNO₃']/3, n['Cr₂O₃'])
d1 = {'KOH': n['KOH'] - 4*xi, 'Cr₂O₃': n['Cr₂O₃'] - xi, 'K₂CrO₄': 2*xi, 'KNO₂': 3*xi}
c_n, c_w = mixc(d1, MM)
xi2 = min(n['KOH']/2, n['KNO₃'], 1/86.9)
d2 = {'MnO₂': 1/86.9 - xi2, 'KNO₃': n['KNO₃'] - xi2, 'K₂MnO₄': xi2, 'KNO₂': xi2}
e_n, e_w = mixc(d2, MM)
L.append(XQ('347',
  ('تُسخَّن كتل متساوية من المواد الصلبة حتى يكتمل التفاعل ويخرج الماء كله (المعادلتان كما في المسألة السابقة): (1) KOH وCr₂O₃ وKNO₃، (2) KOH وMnO₂ وKNO₃.',
   'Equal masses of the solids are heated until the reaction is complete and all the water leaves (equations as in the previous problem): (1) KOH, Cr₂O₃ and KNO₃; (2) KOH, MnO₂ and KNO₃.'),
  ('ما التركيب الكتلي للناتج الصلب في كل حالة؟', 'What is the w/w% composition of the solid product in each case?'),
  P(f'(1) {c_w}', f'(2) {e_w}'),
  [(P(f'(1) {a_w}', f'(2) {b_w}'), 'هذه نتيجة الكميات المتساوية بالمول لا الكتل المتساوية.'),
   (P(f'(1) {c_n}', f'(2) {e_n}'), 'هذه النسب بكمية المادة لا بالكتلة.'),
   (P(f'(1) {mixc({"KOH": n["KOH"] - 4*xi, "Cr₂O₃": n["Cr₂O₃"] - xi, "K₂CrO₄": 2*xi, "KNO₂": 3*xi, "H₂O": 2*xi}, {**MM, "H₂O": 18})[1]}', f'(2) {mixc({"MnO₂": 1/86.9 - xi2, "KNO₃": n["KNO₃"] - xi2, "K₂MnO₄": xi2, "KNO₂": xi2, "H₂O": xi2}, {**MM, "H₂O": 18})[1]}'), 'أُبقي الماء في الناتج، والمطلوب الناتج بعد خروج بخار الماء.')],
  [f'(1) لكل 1.00 g: KOH {g(n["KOH"])}، Cr₂O₃ {g(n["Cr₂O₃"])}، KNO₃ {g(n["KNO₃"])} mol؛ المحدد KNO₃ ($n/3$ أصغر) ⇒ $\\xi = {g(xi)}$.',
   f'يبقى KOH وCr₂O₃، ويتكوّن K₂CrO₄ $2\\xi$ وKNO₂ $3\\xi$ ⇒ {c_w}.',
   f'(2) المحدد KOH ($n/2 = {g(n["KOH"]/2)}$) ⇒ $\\xi = {g(xi2)}$ ⇒ {e_w}.'],
  kind='تحليل'))

write('../questions/4-1.json', 'مسائل عامة 1', L)
