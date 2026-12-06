# الجزء 3، الدرس 5: صيغ الهيدروكربونات من كمية الأكسجين اللازمة لاحتراقها (299–306) بأسلوب السؤال المطوَّر
from qlib import *
from figlib import flow_png
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'

# ---- 299 + 300 ----
L.append(XQ('299–300',
  ('في محطة لتعبئة غاز الطهي: (1) يحترق 1.000 dm³ من البروبان و350 cm³ من البيوتان احتراقًا تامًا (الحجوم كلها في الظروف نفسها). (2) يحتاج 20 cm³ من ألكان غازي إلى 130 cm³ من الأكسجين، ويحتاج 1.0 dm³ من ألكين غازي إلى 4.5 dm³.',
   'In a cooking-gas filling station: (1) 1.000 dm³ propane and 350 cm³ butane burn completely (all volumes in the same state). (2) 20 cm³ of a gaseous alkane needs 130 cm³ oxygen, and 1.0 dm³ of a gaseous olefin needs 4.5 dm³.'),
  ('ما حجم O₂ اللازم وCO₂ الناتج للبيوتان، وما الهيدروكربونان في (2)؟', 'What volume of O₂ is needed and of CO₂ formed for the butane, and which are the hydrocarbons in (2)?'),
  P('C₄H₁₀: O₂ 2275 cm³ · CO₂ 1400 cm³', 'C₄H₁₀ · C₃H₆'),
  [(P('C₄H₁₀: O₂ 2275 cm³ · CO₂ 1400 cm³', 'C₆H₁₄ · C₃H₆'), 'في (2) استُعملت للألكان العلاقة $3n/2 = 6.5$ (صيغة الألكين).'),
   (P('C₄H₁₀: O₂ 4550 cm³ · CO₂ 1400 cm³', 'C₄H₁₀ · C₃H₆'), 'استُعمل المعامل 13 من المعادلة المضاعفة 2 C₄H₁₀ + 13 O₂ دون القسمة على 2.'),
   (P('C₄H₁₀: O₂ 2275 cm³ · CO₂ 1750 cm³', 'C₄H₁₀ · C₃H₆'), 'أُخذ حجم CO₂ من عدد ذرات الهيدروجين ÷ 2 (5) بدل عدد الكربون (4).')],
  ['البروبان للمقارنة: C₃H₈ + 5 O₂ → 3 CO₂ ⇒ 5.000 و3.000 dm³. البيوتان: C₄H₁₀ + 6.5 O₂ → 4 CO₂ ⇒ $6.5\\times350 = 2275$ و$4\\times350 = 1400\\ \\text{cm}^3$.',
   '(2) الألكان: $(3n + 1)/2 = 130/20 = 6.5$ ⇒ $n = 4$ (بيوتان).',
   'الألكين: $3n/2 = 4.5$ ⇒ $n = 3$ (بروبين).'],
  diff='متوسط'))

# ---- 301 ----
L.append(XQ('301',
  ('هيدروكربونان غازيان في الظروف القياسية: (1) يحتاج 25 cm³ منه إلى 200 cm³ من الأكسجين، ولا يزيل لون ماء البروم. (2) يحتاج 10 cm³ منه إلى 25 cm³ من الأكسجين، ويزيل لون ماء البروم بسرعة.',
   'Two hydrocarbon gases in standard state: (1) 25 cm³ needs 200 cm³ oxygen and does not decolourise bromine water; (2) 10 cm³ needs 25 cm³ oxygen and decolourises bromine water rapidly.'),
  ('ما الهيدروكربونان؟', 'Which compounds are they?'),
  P('(1) 2,2-ثنائي ميثيل بروبان (نيوبنتان) C₅H₁₂', '(2) الإيثاين C₂H₂'),
  [(P('(1) البنتان العادي C₅H₁₂', '(2) الإيثاين C₂H₂'), 'البنتان العادي سائل في الظروف القياسية (يغلي عند 36 °C)؛ الغازي الوحيد من C₅H₁₂ هو النيوبنتان (يغلي عند 9.5 °C).'),
   (P('(1) الهكسان الحلقي C₆H₁₂', '(2) الإيثاين C₂H₂'), 'C₆H₁₂ يحتاج 9 حجوم من الأكسجين لا 8، وهو سائل.'),
   (P('(1) 2,2-ثنائي ميثيل بروبان (نيوبنتان) C₅H₁₂', '(2) الإيثين C₂H₄'), 'الإيثين يحتاج 3 حجوم من الأكسجين لا 2.5.')],
  ['CₓHᵧ يحتاج $x + y/4$ حجمًا من O₂. (1) $200/25 = 8$؛ مشبع ⇒ ألكان: $(3n + 1)/2 = 8$ ⇒ $n = 5$ (الحلقي: $3n/2 = 8$ لا حل صحيحًا له).',
   'C₅H₁₂ الغازي عند 25 °C هو النيوبنتان (درجة غليانه 9.5 °C).',
   '(2) $x + y/4 = 2.5$ وغير مشبع ⇒ $x = 2$، $y = 2$: الإيثاين HC≡CH.'],
  kind='استنتاج'))

# ---- 302 + 303 مع الشكل ----
FIG = '3-05-eudiometer-koh.png'
flow_png(IMGDIR + FIG, [['Gas + O₂', 'V₀'], ['Spark', 'burn'], ['Condense H₂O', 'V₁ = CO₂ + O₂ left'], ['KOH', 'V₂ = O₂ left'], ], ['', '', ''], H=460)
data = [('(1)', 10, 100, 85, 45, 'C₄H₆'), ('(2)', 10, 80, 70, 40, 'C₃H₄'), ('(3)', 15, 50, 42.5, 12.5, 'C₂H₂'), ('(4)', 10, 60, 45, 5, 'C₄H₆')]
L.append(XQ('302–303',
  ('يبيّن الشكل تحليلًا حجميًا: يُخلط الهيدروكربون الغازي بالأكسجين ويُشعل، ثم يُكثف الماء ويُعاد إلى الظروف الأصلية (V₁)، ثم يُمرّر الغاز في KOH (V₂). نتائج أربع تجارب في الجدول (cm³).',
   'The figure shows a volumetric analysis: the hydrocarbon gas is mixed with oxygen and sparked, the water is condensed and the original state restored (V₁), then the gas is led through KOH (V₂). The results of four runs are in the table (cm³).'),
  ('ما الهيدروكربون في كل تجربة؟', 'Which hydrocarbon was burned in each run?'),
  P(*[f'{r} {f}' for r, *_, f in data]),
  [(P('(1) C₄H₁₀', '(2) C₃H₈', '(3) C₂H₆', '(4) C₄H₁₀'), 'افتُرض أنها ألكانات، وحُسب الكربون فقط من CO₂.'),
   (P('(1) C₄H₆', '(2) C₃H₄', '(3) C₂H₂', '(4) C₄H₂'), 'في (4) عُدّ V₁ (45) حجمَ الأكسجين المستهلك، والمستهلك $60 - 5 = 55$.'),
   (P('(1) C₄H₆', '(2) C₂H₄', '(3) C₂H₂', '(4) C₄H₆'), 'في (2) عُدّ V₂ (40) حجمَ CO₂، والنقص في KOH هو CO₂: $70 - 40 = 30$.')],
  ['CO₂ $= V_1 - V_2$؛ الأكسجين المستهلك $= V(\\text{O}_2)_0 - V_2$؛ ثم $x = $ CO₂/V و$x + y/4 = $ O₂/V.',
   '(1) CO₂ 40 ⇒ $x = 4$؛ O₂ $100 - 45 = 55$ ⇒ $5.5 = 4 + y/4$ ⇒ $y = 6$. (2) CO₂ 30 ⇒ $x = 3$؛ O₂ 40 ⇒ $y = 4$.',
   '(3) CO₂ 30 ⇒ $x = 2$؛ O₂ 37.5 ⇒ $2.5 = 2 + y/4$ ⇒ $y = 2$. (4) CO₂ 40 ⇒ $x = 4$؛ O₂ 55 ⇒ $y = 6$.'],
  stimulus={'headers': ['التجربة · Run', 'V(gas)', 'V(O₂)₀', 'V₁', 'V₂'],
            'rows': [[r, str(a), str(b), f'{c:g}', f'{d:g}'] for r, a, b, c, d, _ in data]},
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'مخطط تحليل حجمي: غاز مع أكسجين بحجم V0، ثم شرارة، ثم تكثيف الماء فيبقى V1 من CO2 والأكسجين المتبقي، ثم KOH فيبقى V2 من الأكسجين المتبقي'}],
  kind='تحليل',
  note='(302: 15 cm³ مع 52.5 cm³ O₂ وCO₂ 30 cm³ ⇒ C₂H₆؛ 20 cm³ مع 150 cm³ O₂ وCO₂ 100 cm³ ⇒ C₅H₁₀، بالطريقة نفسها.)'))

# ---- 304 (A+B) ----
L.append(XQ('304',
  ('مسألتان تحتاجان لمحة ذكاء: (1) أُحرقت كمية من ألكيل بنزين (CₙH₂ₙ₋₆) في 200 cm³ من الأكسجين النقي، فبقي بعد تكثيف الماء 170 cm³ نقصت إلى 65 cm³ في KOH. (2) أُحرقت كمية من ألكان في 1.000 dm³ من الأكسجين النقي، فبقي 725 cm³ نقصت بمقدار 500 cm³ في KOH.',
   'Two problems needing a spark of genius: (1) some alkylbenzene (CₙH₂ₙ₋₆) was burned in 200 cm³ pure oxygen; after condensing the water 170 cm³ remained, reduced to 65 cm³ by KOH. (2) some alkane was burned in 1.000 dm³ pure oxygen; 725 cm³ remained, reduced by 500 cm³ in KOH.'),
  ('ما الهيدروكربونان؟', 'Which hydrocarbons were burned?'),
  P('(1) C₇H₈ تولوين · toluene', '(2) C₁₀H₂₂'),
  [(P('(1) C₇H₈ تولوين · toluene', '(2) C₅H₁₂'), 'في (2) افتُرض أن حجم الألكان 100 cm³ دون اشتقاقه من معادلتي الكربون والأكسجين.'),
   (P('(1) C₆H₆ بنزين · benzene', '(2) C₁₀H₂₂'), 'افتُرض في (1) أن المركّب البنزين نفسه دون حل المعادلتين: C₆H₆ يعطي CO₂ : O₂ = 6 : 7.5 لا 105 : 135.'),
   (P('(1) C₇H₈ تولوين · toluene', '(2) C₁₀H₂₀'), 'في (2) أُخذت صيغة الألكين، ومعها لا تتحقق المعادلتان: $1.5\\times500 = 750 \\ne 775$.')],
  ['(1) CO₂ $= 170 - 65 = 105$، O₂ المستهلك $= 200 - 65 = 135$. لحجم $a$: $an = 105$ و$a(1.5n - 1.5) = 135$ ⇒ $157.5 - 1.5a = 135$ ⇒ $a = 15$ ⇒ $n = 7$: التولوين.',
   '(2) CO₂ 500، O₂ المستهلك $1000 - 225 = 775$: $an = 500$ و$a(3n + 1)/2 = 775$ ⇒ $750 + a/2 = 775$ ⇒ $a = 50$ ⇒ $n = 10$: C₁₀H₂₂.'],
  kind='استنتاج'))

# ---- 305 (A+B) ----
L.append(XQ('305',
  ('(1) خُلط 40 cm³ من هيدروكربون مع 40 cm³ من الهيدروجين و200 cm³ من الأكسجين. بعد الاحتراق وتكثيف الماء بقي خليط من CO₂ والأكسجين فقط، كثافته 1.785 g/dm³ في الظروف العادية. (2) خُلط 20 cm³ من هيدروكربون مع 20 cm³ من النيتروجين و40 cm³ من الأكسجين، فبقي بعد الاحتراق وتكثيف الماء 40 cm³ نقصت إلى النصف في KOH.',
   '(1) 40 cm³ of a hydrocarbon was mixed with 40 cm³ hydrogen and 200 cm³ oxygen. After combustion and condensation the remaining mixture contained only CO₂ and oxygen, with a density of 1.785 g/dm³ in normal state. (2) 20 cm³ of a hydrocarbon was mixed with 20 cm³ nitrogen and 40 cm³ oxygen; after combustion and condensation 40 cm³ remained, halved by KOH.'),
  ('ما الهيدروكربونان؟', 'Which hydrocarbons were burned?'),
  P('(1) C₂H₆', '(2) CH₄'),
  [(P('(1) C₂H₄', '(2) CH₄'), 'نُسي الأكسجين الذي استهلكه الهيدروجين (20 cm³).'),
   (P('(1) C₂H₆', '(2) C₂H₄'), 'في (2) عُدّ الباقي بعد KOH (20) أكسجينًا فائضًا، وهو النيتروجين المضاف.'),
   (P('(1) C₃H₈', '(2) CH₄'), 'في (1) استُعمل الحجم المولاري القياسي 24.5 فخرجت $\\bar{M} = 43.7$ وكاد الخليط يكون CO₂ وحده.')],
  ['(1) $\\bar{M} = 1.785\\times22.41 = 40.0$ ⇒ CO₂ : O₂ = 2 : 1. CO₂ $= 40x$، O₂ المتبقي $= 200 - 20 - 40(x + y/4)$.',
   '$40x = 2(180 - 40x - 10y)$ ⇒ $6x + y = 18$ ⇒ $x = 2$، $y = 6$: C₂H₆.',
   '(2) CO₂ = 20 ⇒ $x = 1$؛ الباقي 20 = النيتروجين ⇒ الأكسجين كله استُهلك: $x + y/4 = 40/20 = 2$ ⇒ $y = 4$: CH₄.'],
  kind='استنتاج'))

# ---- 306 (A+B) ----
L.append(XQ('306',
  ('(1) 50 cm³ من خليط ألكان وألكين مفتوحَي السلسلة لهما عدد ذرات الكربون نفسه خُلط مع 250 cm³ من الأكسجين؛ بعد الاحتراق وتكثيف الماء بقي 180 cm³، نقصت إلى 80 cm³ في محلول قلوي. (2) خليط من ثلاثة مكونات (ألكانات و/أو ألكينات)، اثنان لهما عدد الكربون نفسه والثالث يزيد كربونًا واحدًا. 10 cm³ منه مع 60 cm³ من الأكسجين أعطت 46.0 cm³، نقصت إلى 25.0 cm³ في محلول قلوي.',
   '(1) 50 cm³ of a mixture of an open-chain paraffin and olefin with the same number of carbon atoms was mixed with 250 cm³ oxygen; after combustion and condensation 180 cm³ remained, reduced to 80 cm³ by alkaline solution. (2) A three-component mixture (paraffins and/or olefins), two with the same number of carbon atoms and the third with one more. 10 cm³ of it with 60 cm³ oxygen gave 46.0 cm³, reduced to 25.0 cm³ by alkaline solution.'),
  ('ما تركيب كل خليط بالحجم؟', 'What is the percentage by volume composition of each mixture?'),
  P('(1) C₂H₆ 80% · C₂H₄ 20%', '(2) C₂H₆ 60% · C₂H₄ 30% · C₃H₈ 10% أو · or C₂H₆ 70% · C₂H₄ 20% · C₃H₆ 10%'),
  [(P('(1) C₂H₆ 80% · C₂H₄ 20%', '(2) C₂H₆ 60% · C₂H₄ 30% · C₃H₈ 10% فقط · only'), 'للمكوّن الثالث احتمالان (البروبان أو البروبين) وكلاهما يحقق المعطيات.'),
   (P('(1) C₂H₆ 20% · C₂H₄ 80%', '(2) C₂H₆ 60% · C₂H₄ 30% · C₃H₈ 10% أو · or C₂H₆ 70% · C₂H₄ 20% · C₃H₆ 10%'), 'بُدّلت نسبتا الإيثان والإيثين: الإيثان يحتاج أكسجينًا أكثر (3.5).'),
   (P('(1) C₂H₆ 80% · C₂H₄ 20%', '(2) C₂H₆ 45% · C₂H₄ 45% · C₃H₈ 10%'), 'قُسمت الكمية بين المكوّنين الأولين بالتساوي دون معادلة الأكسجين.')],
  ['(1) CO₂ $= 100$ ⇒ $n = 2$؛ O₂ المستهلك $250 - 80 = 170$: $3.5a + 3b = 170$، $a + b = 50$ ⇒ $a = 40$: إيثان 80%، إيثين 20%.',
   '(2) CO₂ 21.0 ⇒ متوسط الكربون 2.1 ⇒ زوج C₂ و10% من C₃؛ O₂ المستهلك $60 - 25 = 35$.',
   'مع البروبان (5): $3.5a + 3b = 30$، $a + b = 9$ ⇒ $a = 6$؛ مع البروبين (4.5): $3.5a + 3b = 30.5$ ⇒ $a = 7$. الحلان صحيحان.'],
  kind='تحليل'))

write('../questions/3-5.json', 'صيغ الهيدروكربونات من كمية الأكسجين اللازمة لاحتراقها', L)
