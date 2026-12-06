# الجزء 3، الدرس 3: صيغ الهيدروكربونات من نواتج احتراقها (282–290) بأسلوب السؤال المطوَّر
from qlib import *
from figlib import curve_png
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'
VS, VN = 24.5, 22.41

# ---- 282 (A+B) ----
L.append(XQ('282',
  ('في درس عن الوقود كتب الطلاب المعادلة العامة للاحتراق التام لكل من الألكانات مفتوحة السلسلة CₙH₂ₙ₊₂ والألكينات مفتوحة السلسلة CₙH₂ₙ.',
   'In a lesson on fuels the students wrote the general equation of complete combustion for open-chain alkanes CₙH₂ₙ₊₂ and for open-chain olefins CₙH₂ₙ.'),
  ('ما عدد مولات الأكسجين اللازمة لكل مول في كل سلسلة؟', 'How many moles of oxygen are needed per mole in each series?'),
  P('الألكان · alkane: (3n + 1)/2', 'الألكين · olefin: 3n/2'),
  [(P('الألكان · alkane: (3n + 2)/2', 'الألكين · olefin: 3n/2'), 'عُدّ كل H₂ يحتاج O₂ كاملًا بدل نصفه في أحد الحدود.'),
   (P('الألكان · alkane: (2n + 1)/2', 'الألكين · olefin: n'), 'أُهمل الأكسجين اللازم للماء، أو عُدّ كل جزيء ماء يحتاج ذرة أكسجين من O₂ كاملة.'),
   (P('الألكان · alkane: 3n/2', 'الألكين · olefin: (3n + 1)/2'), 'بُدّلت المعادلتان.')],
  ['CₙH₂ₙ₊₂ + $\\frac{3n + 1}{2}$ O₂ → n CO₂ + (n + 1) H₂O: ذرات الأكسجين $2n + (n + 1) = 3n + 1$.',
   'CₙH₂ₙ + $\\frac{3n}{2}$ O₂ → n CO₂ + n H₂O: ذرات الأكسجين $2n + n = 3n$.'],
  level='فهم', diff='سهل', kind='مفهوم'))

# ---- 283 (A+B) ----
L.append(XQ('283',
  ('في محطة لتحليل غازات العادم يُقاس عدد جزيئات الماء إلى عدد جزيئات CO₂ الناتجة عن الاحتراق التام لوقودين: البروبان والهكسان.',
   'In an exhaust-gas station the ratio of water to carbon dioxide molecules from complete combustion is measured for two fuels: propane and hexane.'),
  ('ما نسبة H₂O : CO₂ لكل منهما؟', 'What is the H₂O : CO₂ ratio for each?'),
  P('C₃H₈ 4 : 3', 'C₆H₁₄ 7 : 6'),
  [(P('C₃H₈ 8 : 3', 'C₆H₁₄ 14 : 6'), 'عُدّت ذرات الهيدروجين بدل جزيئات الماء (كل جزيء ماء فيه ذرتا هيدروجين).'),
   (P('C₃H₈ 3 : 4', 'C₆H₁₄ 6 : 7'), 'قُلبت النسبة (CO₂ : H₂O).'),
   (P('C₃H₈ 4 : 3', 'C₆H₁₄ 6 : 6'), 'استُعملت للهكسان صيغة الألكين C₆H₁₂.')],
  ['البروبان: C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O ⇒ نسبة الماء إلى CO₂ هي 4 : 3.',
   'الهكسان: C₆H₁₄ + 9.5 O₂ → 6 CO₂ + 7 H₂O ⇒ النسبة 7 : 6 (لكل ألكان $(n + 1) : n$).'],
  level='تطبيق', diff='سهل', order='shuffle'))

# ---- 284 (A+B) ----
nP = 0.3/VN; nN = 1.2/128
L.append(XQ('284',
  ('(1) احترق 300 cm³ من البروبان احتراقًا تامًا في الظروف العادية. (2) احترق 1.20 g من النونان (C₉H₂₀) احتراقًا تامًا.',
   '(1) 300 cm³ propane was burned completely in normal state. (2) 1.20 g nonane (C₉H₂₀) was burned completely.'),
  ('ما حجم CO₂ وكتلة الماء في (1) (ظروف عادية)، وحجم CO₂ في (2) (ظروف قياسية) وكتلة الماء؟',
   'What volume of CO₂ and mass of water form in (1) (normal state), and what volume of CO₂ (standard state) and mass of water in (2)?'),
  P(f'(1) 900 cm³ · {g(nP*4*18)} g', f'(2) {g(nN*9*VS*1000)} cm³ · {g(nN*10*18)} g'),
  [(P(f'(1) 900 cm³ · {g(nP*3*18)} g', f'(2) {g(nN*9*VS*1000)} cm³ · {g(nN*9*18)} g'), 'أُخذ عدد جزيئات الماء مساويًا لعدد ذرات الكربون.'),
   (P(f'(1) 900 cm³ · {g(nP*8*18)} g', f'(2) {g(nN*9*VS*1000)} cm³ · {g(nN*20*18)} g'), 'عُدّ كل ذرة H جزيء ماء.'),
   (P(f'(1) 300 cm³ · {g(nP*4*18)} g', f'(2) {g(nN*VS*1000)} cm³ · {g(nN*10*18)} g'), 'أُخذ حجم CO₂ مساويًا لحجم الوقود (نُسي معامل الكربون).')],
  [f'(1) C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O ⇒ $V(\\text{{CO}}_2) = 3\\times300 = 900\\ \\text{{cm}}^3$؛ $n = 0.300/22.41 = {g(nP)}$ ⇒ $m(\\text{{H}}_2\\text{{O}}) = 4\\times{g(nP)}\\times18 = {g(nP*72)}\\ \\text{{g}}$.',
   f'(2) $n = 1.20/128 = {g(nN)}$؛ C₉H₂₀ → 9 CO₂ + 10 H₂O ⇒ $V = 9\\times{g(nN)}\\times24.5 = {g(nN*9*VS)}\\ \\text{{dm}}^3$، $m = 10\\times{g(nN)}\\times18 = {g(nN*180)}\\ \\text{{g}}$.'],
  diff='متوسط', order='asc',
  note='(تكييف: في المرجع «أول أكسيد الكربون»، والاحتراق التام يعطي CO₂.)'))

# ---- 285 (A+B) ----
L.append(XQ('285',
  ('(1) احترق 10 cm³ من ألكان غازي مفتوح السلسلة فتكوّن 30 cm³ من CO₂ في الظروف نفسها. (2) خُلط 20 cm³ من ألكان غازي آخر مع الأكسجين وأُشعل؛ بعد تكثيف الماء والعودة إلى الظروف الأصلية بقي 100 cm³، نقصت إلى 60 cm³ في محلول KOH.',
   '(1) 10 cm³ of a gaseous open-chain alkane gave 30 cm³ CO₂ in the same state. (2) 20 cm³ of another gaseous alkane was mixed with oxygen and ignited; after condensing the water and restoring the original state 100 cm³ remained, reduced to 60 cm³ by KOH solution.'),
  ('ما الألكانان، وما حجم الأكسجين الابتدائي في (2)؟', 'Which alkanes are they, and what was the initial oxygen volume in (2)?'),
  P('(1) C₃H₈', '(2) C₂H₆', 'O₂ 130 cm³'),
  [(P('(1) C₃H₈', '(2) C₃H₈', 'O₂ 160 cm³'), 'عُدّ الحجم المتبقي بعد KOH (60) حجمَ CO₂.'),
   (P('(1) C₃H₈', '(2) C₂H₆', 'O₂ 60 cm³'), 'عُدّ الأكسجين المتبقي هو الابتدائي، ونُسي المستهلك (70 cm³).'),
   (P('(1) C₃H₈', '(2) C₂H₆', 'O₂ 70 cm³'), 'حُسب الأكسجين المستهلك فقط ونُسي الفائض المتبقي (60 cm³).')],
  ['(1) $V(\\text{CO}_2)/V = 3$ ⇒ C₃H₈ (بروبان).',
   '(2) KOH يمتص CO₂: $100 - 60 = 40$ ⇒ $40/20 = 2$ ⇒ C₂H₆ (إيثان)، والمتبقي 60 cm³ أكسجين فائض.',
   'C₂H₆ + 3.5 O₂: المستهلك $3.5\\times20 = 70$ ⇒ الابتدائي $70 + 60 = 130\\ \\text{cm}^3$.'],
  ))

# ---- 286 (A+B) ----
n1 = 0.1/VS; c1 = 0.7184/44; n2 = 0.25/VS; c2 = 1.7959/44
L.append(XQ('286',
  ('في مختبر لتحليل الغاز الطبيعي (الحجوم في الظروف القياسية): (1) احترق 100 cm³ من ألكان غازي، وبعد تكثيف بخار الماء مُرّر الناتج في محلول KOH فزادت كتلته 718.4 mg. (2) احترق 250 cm³ من ألكادايين غازي في فائض من الأكسجين، فزادت كتلة محلول KOH بمقدار 1.7959 g.',
   'In a natural-gas laboratory (volumes in standard state): (1) 100 cm³ of a gaseous alkane was burned; after condensing the water vapour the product was led through KOH solution, whose mass increased by 718.4 mg. (2) 250 cm³ of a gaseous diolefin was burned in excess oxygen and the KOH solution gained 1.7959 g.'),
  ('ما الهيدروكربونان؟', 'Which hydrocarbons were burned?'),
  P('(1) C₄H₁₀', '(2) C₄H₆'),
  [(P('(1) C₄H₁₀', '(2) C₄H₈'), 'أُخذت للدايين صيغة الألكين، وعدد الكربون وحده لا يحدد الهيدروجين: الدايين CₙH₂ₙ₋₂.'),
   (P('(1) C₄H₈', '(2) C₄H₆'), 'استُعملت للألكان صيغة CₙH₂ₙ؛ عدد الكربون صحيح لكن الألكان CₙH₂ₙ₊₂.'),
   (P('(1) C₇H₁₆', '(2) C₇H₁₂'), 'عُدّت زيادة الكتلة ماءً وCO₂ معًا وقُسمت على 18.')],
  [f'(1) $n(\\text{{CO}}_2) = 0.7184/44 = {g(c1, 4)}$؛ $n(\\text{{alkane}}) = 0.100/24.5 = {g(n1, 4)}$ ⇒ $n = {g(c1/n1, 3)}$ ⇒ C₄H₁₀.',
   f'(2) $n(\\text{{CO}}_2) = 1.7959/44 = {g(c2, 4)}$؛ $n = 0.250/24.5 = {g(n2, 4)}$ ⇒ ${g(c2/n2, 3)}$ ⇒ CₙH₂ₙ₋₂ ⇒ C₄H₆ (بيوتاديين).'],
  diff='متوسط'))

# ---- 287 (A+B) ----
nA = 0.1/VN; wA = 0.241/18; nB = 0.3/VS; wB = 0.661/18
L.append(XQ('287',
  ('(1) احترق 100 cm³ من ألكان غازي مفتوح السلسلة في الظروف العادية، فتكوّن 241.0 mg من الماء. (2) احترق 300 cm³ من ألكين غازي في الظروف القياسية، فتكوّن 661 mg من الماء.',
   '(1) 100 cm³ of a gaseous open-chain alkane in normal state was burned, forming 241.0 mg water. (2) 300 cm³ of a gaseous olefin in standard state was burned, forming 661 mg water.'),
  ('ما الهيدروكربونان؟', 'Which hydrocarbons were burned?'),
  P('(1) C₃H₈', '(2) C₃H₆'),
  [(P('(1) C₂H₆', '(2) C₃H₆'), 'أُخذ عدد جزيئات الماء (3) عددَ ذرات الكربون في الألكان، والصحيح $n + 1 = 3$.'),
   (P('(1) C₃H₈', '(2) C₆H₁₂'), 'عُدّ كل ذرة H جزيء ماء: ضوعف عدد الكربون.'),
   (P('(1) C₃H₈', '(2) C₂H₄'), 'استُعملت للألكين علاقة الألكان (الماء $= n + 1$) فخرج $n = 2$.')],
  [f'(1) $n(\\text{{H}}_2\\text{{O}}) = 0.2410/18 = {g(wA, 4)}$؛ $n(\\text{{alkane}}) = 0.100/22.41 = {g(nA, 4)}$ ⇒ الماء لكل جزيء $= {g(wA/nA, 3)} = n + 1$ ⇒ C₃H₈.',
   f'(2) $n(\\text{{H}}_2\\text{{O}}) = 0.661/18 = {g(wB)}$؛ $n = 0.300/24.5 = {g(nB)}$ ⇒ ${g(wB/nB, 3)} = n$ ⇒ C₃H₆ (بروبين).'],
  diff='متوسط'))

# ---- 288 (A، B، C) مع الشكل ----
FIG = '3-03-water-per-gram.png'
curve_png(IMGDIR + FIG,
  [('CnH2n+2', [(n, 18*(n + 1)/(14*n + 2)) for n in range(1, 11)], '#1f6fb2'),
   ('CnH2n', [(n, 18/14) for n in range(2, 11)], '#2e9e5b')],
  (0, 10), (1.2, 2.3), 1, 0.1, 'Number of carbon atoms, n', 'Mass of water from 1.00 g fuel (g)')
nB9 = (18 - 2*1.406)/(1.406*14 - 18)
L.append(XQ('288',
  ('يبيّن الشكل كتلة الماء الناتجة عن الاحتراق التام لـ 1.00 g من ألكان أو ألكين مفتوح السلسلة بدلالة عدد ذرات الكربون. (1) احترق 1.00 g من ألكان فتكوّن 1.50 g من الماء. (2) احترق ألكان آخر فكانت كتلة الماء أكبر من كتلته بنسبة 40.6%. (3) احترق 1.00 g من ألكين فتكوّن 1.29 g من الماء.',
   'The figure shows the mass of water formed by complete combustion of 1.00 g of an open-chain alkane or olefin versus the number of carbon atoms. (1) 1.00 g of an alkane gave 1.50 g water. (2) For another alkane the mass of water was 40.6% more than its own mass. (3) 1.00 g of an olefin gave 1.29 g water.'),
  ('ما الهيدروكربون في كل حالة؟', 'Which hydrocarbon was burned in each case?'),
  P('(1) C₅H₁₂', '(2) C₉H₂₀', '(3) لا يمكن التحديد · cannot be determined'),
  [(P('(1) C₅H₁₂', '(2) C₉H₂₀', '(3) C₃H₆'), 'كل ألكين يعطي $18n/14n = 1.29$ g ماءً لكل 1.00 g مهما كان $n$ (الخط الأفقي)، فلا يحدد الماء الألكين.'),
   (P('(1) C₅H₁₂', '(2) C₈H₁₈', '(3) لا يمكن التحديد · cannot be determined'), 'قُرئت القيمة من الشكل تقريبًا: C₈H₁₈ يعطي 1.42 g وC₉H₂₀ يعطي 1.41 g، فالألكانات الكبيرة متقاربة ويلزم الحساب الدقيق.'),
   (P('(1) C₆H₁₄', '(2) C₉H₂₀', '(3) لا يمكن التحديد · cannot be determined'), 'C₆H₁₄ يعطي 1.47 g لا 1.50 g: القيم متقاربة فيلزم الحساب الدقيق.')],
  ['(1) $18(n + 1)/(14n + 2) = 1.50$ ⇒ $18n + 18 = 21n + 3$ ⇒ $n = 5$ ⇒ C₅H₁₂.',
   f'(2) $18(n + 1) = 1.406(14n + 2)$ ⇒ $n = {g(nB9, 3)}$ ⇒ C₉H₂₀.',
   '(3) CₙH₂ₙ → n H₂O: $18n/14n = 1.286$ ثابتة ⇒ كل الألكينات تعطي 1.29 g، فلا يمكن تحديده.'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'منحنيان لكتلة الماء من احتراق 1.00 g بدلالة عدد ذرات الكربون: الألكانات تتناقص من 2.25 g عند n = 1 نحو 1.3 g، والألكينات خط أفقي عند 1.29 g'}],
  kind='تحليل'))

# ---- 289 (A+B) ----
nA6 = (18 - 2*4.5349)/(4.5349*14 - 62)
L.append(XQ('289',
  ('(1) احترق 1.0000 g من ألكان مفتوح السلسلة، فكانت الكتلة الكلية للنواتج (CO₂ وH₂O) 4.5349 g. (2) احترق 0.50 g من ألكيل بنزين (CₙH₂ₙ₋₆) فكانت كتلة CO₂ والماء الناتجين 2.10 g.',
   '(1) 1.0000 g of a saturated open-chain hydrocarbon was burned; the total mass of the products (CO₂ and H₂O) was 4.5349 g. (2) 0.50 g of an alkylbenzene (CₙH₂ₙ₋₆) was burned, giving 2.10 g of carbon dioxide and water in total.'),
  ('ما الهيدروكربون في (1)، وما الصيغة الجزيئية لمشتق البنزين في (2)؟', 'Which hydrocarbon was burned in (1), and what is the molecular formula of the benzene derivative in (2)?'),
  P('(1) C₆H₁₄', '(2) C₉H₁₂'),
  [(P('(1) C₆H₁₄', '(2) C₇H₈'), 'استُعمل لماء مشتق البنزين $n$ جزيئًا بدل $n - 3$.'),
   (P('(1) C₅H₁₂', '(2) C₉H₁₂'), 'C₅H₁₂ يعطي 4.556 g لا 4.535 g: الفرق صغير فيلزم الحساب بأربعة أرقام معنوية.'),
   (P('(1) C₆H₁₂', '(2) C₉H₁₂'), 'استُعملت صيغة الألكين، ونسبة النواتج إلى الوقود للألكين ثابتة (4.43) لا تعطي 4.53.')],
  [f'(1) لكل مول: النواتج $44n + 18(n + 1) = 62n + 18$ ⇒ $(62n + 18)/(14n + 2) = 4.5349$ ⇒ $n = {g(nA6, 3)}$ ⇒ C₆H₁₄.',
   '(2) CₙH₂ₙ₋₆ → n CO₂ + (n − 3) H₂O: $(62n - 54)/(14n - 6) = 4.20$ ⇒ $3.2n = 28.8$ ⇒ $n = 9$ ⇒ C₉H₁₂ (مثل بروبيل بنزين أو ثلاثي ميثيل بنزين).'],
  ))

# ---- 290 (A+B) ----
c = 3.07/44; w = 1.465/18; nh = w - c
c2 = 3.92/VS; w2 = 2.52/18; nd = c2 - w2
L.append(XQ('290',
  ('(1) احتراق كمية من ألكان مفتوح السلسلة أعطى 3.07 g من CO₂ و1.465 g من الماء. (2) احتراق كمية من ألكادايين مفتوح السلسلة أعطى 3.92 dm³ من CO₂ (ظروف قياسية) و2.52 g من الماء.',
   '(1) Burning some saturated open-chain hydrocarbon gave 3.07 g carbon dioxide and 1.465 g water. (2) Burning some open-chain diene gave 3.92 dm³ carbon dioxide (standard state) and 2.52 g water.'),
  ('ما الهيدروكربونان، وما الكتلة المحترقة من كل منهما؟', 'Which hydrocarbons are they, and what mass of each was burned?'),
  P(f'(1) C₆H₁₄ · {g(nh*86)} g', f'(2) C₈H₁₄ · {g(nd*110)} g'),
  [(P(f'(1) C₆H₁₄ · {g(nh*86)} g', f'(2) C₄H₇ · {g(nd*110)} g'), 'C₄H₇ صيغة أولية فقط؛ عدد ذرات H في الهيدروكربون زوجي ⇒ C₈H₁₄.'),
   (P(f'(1) C₆H₁₄ · {g(w*86)} g', f'(2) C₈H₁₄ · {g(w2*110)} g'), 'عُدّت كمية الهيدروكربون مساوية لكمية الماء.'),
   (P(f'(1) C₆H₁₄ · {g(nh*86)} g', f'(2) C₅H₈ · {g((3.92/VN - w2)*68)} g'), 'استُعمل الحجم المولاري العادي 22.41 للجزء (2) فخرج $n = 5$.')],
  [f'(1) $n(\\text{{CO}}_2) = 3.07/44 = {g(c)}$، $n(\\text{{H}}_2\\text{{O}}) = 1.465/18 = {g(w)}$؛ للألكان: $n(\\text{{H}}_2\\text{{O}}) - n(\\text{{CO}}_2) = n(\\text{{alkane}}) = {g(nh)}$.',
   f'⇒ عدد الكربون $= {g(c)}/{g(nh)} = {g(c/nh, 3)}$ ⇒ C₆H₁₄، و$m = {g(nh)}\\times86 = {g(nh*86)}\\ \\text{{g}}$.',
   f'(2) $n(\\text{{CO}}_2) = 3.92/24.5 = {g(c2)}$، $n(\\text{{H}}_2\\text{{O}}) = 2.52/18 = {g(w2)}$؛ للدايين: $n(\\text{{CO}}_2) - n(\\text{{H}}_2\\text{{O}}) = n = {g(nd)}$ ⇒ $n_C = 8$ ⇒ C₈H₁₄ (الأولية C₄H₇)، و$m = {g(nd)}\\times110 = {g(nd*110)}\\ \\text{{g}}$.'],
  ))

write('../questions/3-3.json', 'صيغ الهيدروكربونات من نواتج احتراقها', L)
