# الجزء 2، الدرس 6: مسائل مخاليط الغازات 4 — تفاعلات داخل الخليط الغازي (231–235) بأسلوب السؤال المطوَّر
from qlib import *
from figlib import curve_png
VS, VN = 24.5, 22.41
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'
TWO = 'للمسألة حلّان: الغاز الفائض قد يكون أيًّا من المتفاعلين.'

# ---- 231-A: H₂ + O₂ → يبقى النصف ----
k = 0.5/3
L.append(XQ('231-A',
  ('في تجربة صفية بمقياس الغازات أُشعل خليط من الهيدروجين والأكسجين بشرارة. بعد تكثيف الماء والعودة إلى الظروف الأصلية صار حجم الغاز الجاف المتبقي نصف حجم الخليط الأصلي.',
   'In a class eudiometer experiment a hydrogen–oxygen mixture was sparked. After condensing the water and returning to the original state the remaining dry gas was half the volume of the original mixture.'),
  ('ما التركيب الحجمي الممكن للخليط الأصلي؟', 'What are the possible percentage by volume compositions of the original mixture?'),
  P(f'H₂ {pc(2*k + 0.5)}', f'O₂ {pc(k)}', 'أو · or', f'H₂ {pc(2*k)}', f'O₂ {pc(k + 0.5)}'),
  [(P(f'H₂ {pc(2*k + 0.5)}', f'O₂ {pc(k)}', 'فقط · only'), 'أُهمل الحل الثاني الذي يكون فيه الأكسجين فائضًا.'),
   (P('H₂ 66.7%', 'O₂ 33.3%'), 'هذه النسبة الحسابية 2 : 1، وعندها لا يبقى غاز أصلًا.'),
   (P('H₂ 75.0%', 'O₂ 25.0%', 'أو · or', 'H₂ 25.0%', 'O₂ 75.0%'), 'عُدّ النقص (50%) كله ماءً من الهيدروجين وحده، دون أن ثلثه أكسجين وثلثيه هيدروجين.')],
  ['2 H₂ + O₂ → 2 H₂O(l): كل 3 حجوم متفاعلة تختفي من الغاز (الماء يُكثَّف).',
   f'النقص $= 0.50$ من الحجم، فالمتفاعل: H₂ $= {g(2*k)}$ وO₂ $= {g(k)}$.',
   f'الباقي 0.50 هو الغاز الفائض: إن كان H₂ فالتركيب H₂ ${pc(2*k + 0.5)}$ وO₂ ${pc(k)}$، وإن كان O₂ فـ H₂ ${pc(2*k)}$ وO₂ ${pc(k + 0.5)}$.', TWO],
  kind='استنتاج'))

# ---- 231-B: يبقى 80% (شكل) ----
FIG = '2-06-h2-o2-remaining.png'
curve_png(IMGDIR + FIG, [('', [(0, 100), (200/3, 0), (100, 100)], '#1f6fb2')], (0, 100), (0, 100), 10, 10,
          'H₂ in original mixture (% V/V)', 'Remaining dry gas (% of original)', smooth=False)
k = 0.2/3
L.append(XQ('231-B',
  ('يبيّن الشكل حجم الغاز الجاف المتبقي (نسبةً من الحجم الأصلي) بعد إشعال خليط من H₂ وO₂ وتكثيف الماء، بدلالة نسبة الهيدروجين في الخليط. في تجربة كان الغاز المتبقي 80% من الخليط الأصلي.',
   'The figure shows the remaining dry gas (as a percentage of the original volume) after sparking an H₂–O₂ mixture and condensing the water, as a function of the hydrogen content. In one run the remaining gas was 80% of the original mixture.'),
  ('ما التركيب الممكن للخليط الأصلي؟', 'What are the possible compositions of the original mixture?'),
  P(f'H₂ {pc(2*k)}', 'أو · or', f'H₂ {pc(2*k + 0.8)}'),
  [(P('H₂ 20.0%', 'أو · or', 'H₂ 80.0%'), 'عُدّ النقص (20%) هيدروجينًا كله، أو الباقي (80%) هيدروجينًا كله.'),
   (P(f'H₂ {pc(2*k + 0.8)}', 'فقط · only'), 'أُهمل الفرع الأيسر من الشكل (الأكسجين فائض).'),
   (P(f'H₂ {pc(0.2/2)}', 'أو · or', f'H₂ {pc(0.2/2 + 0.8)}'), 'قُسم النقص على 2 بدل 3 (نُسي أن الأكسجين المتفاعل يختفي أيضًا).')],
  ['الخط الأفقي عند 80% يقطع الشكل في نقطتين: واحدة على كل فرع.',
   f'النقص 0.20 = $3k$ ⇒ H₂ المتفاعل $= {g(2*k)}$ وO₂ $= {g(k)}$.',
   f'إن كان O₂ فائضًا: H₂ ${pc(2*k)}$ وO₂ ${pc(k + 0.8)}$؛ وإن كان H₂ فائضًا: H₂ ${pc(2*k + 0.8)}$ وO₂ ${pc(k)}$.', TWO],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'شكل على هيئة حرف V: حجم الغاز المتبقي يتناقص خطيًا من 100% عند 0% هيدروجين إلى صفر عند 66.7% هيدروجين، ثم يزداد خطيًا إلى 100% عند 100% هيدروجين'}],
  kind='استنتاج', order='asc'))

# ---- 231-C: H₂ + Cl₂، KI ----
L.append(XQ('231-C',
  ('في مصنع لحمض الهيدروكلوريك أُشعل خليط من الهيدروجين والكلور، ثم مُرّر الناتج في الماء فذاب الغاز القابل للذوبان. الغاز الجاف المتبقي لا يغيّر لون محلول KI، وحجمه 20% من حجم الخليط الأصلي (في الظروف الأصلية).',
   'In a hydrochloric acid plant a hydrogen–chlorine mixture was ignited and the product passed through water, dissolving the soluble component. The remaining dry gas does not change the colour of KI solution, and its volume is 20% of the original mixture (original state).'),
  ('ما التركيب الحجمي للخليط الأصلي؟', 'What is the percentage by volume composition of the original mixture?'),
  P('H₂ 60.0%', 'Cl₂ 40.0%'),
  [(P('H₂ 40.0%', 'Cl₂ 60.0%'), 'عُدّ الغاز المتبقي كلورًا، لكن الكلور يؤكسد I⁻ فيغيّر لون KI.'),
   (P('H₂ 20.0%', 'Cl₂ 80.0%'), 'عُدّ الغاز المتبقي هو الهيدروجين كله في الخليط.'),
   (P('H₂ 50.0%', 'Cl₂ 50.0%', 'أو · or', 'H₂ 60.0%', 'Cl₂ 40.0%'), 'لا حل ثانيًا: اختبار KI يستبعد بقاء الكلور.')],
  ['H₂ + Cl₂ → 2 HCl، وHCl يذوب في الماء.',
   'الغاز المتبقي لا يغيّر لون KI، فليس كلورًا (Cl₂ + 2 I⁻ → 2 Cl⁻ + I₂ يعطي لونًا بنيًا)، إذن هو H₂ الفائض = 20%.',
   'المتفاعل 80% بنسبة 1 : 1: H₂ 40% وCl₂ 40%، فالخليط H₂ $40 + 20 = 60\\%$ وCl₂ $40\\%$.'],
  kind='استنتاج', diff='متوسط'))

# ---- 232-A و232-B: CO + O₂ ----
for ref, rem, story in [('232-A', 0.70, ('في مختبر لمحولات العادم الحفّازة أُحرق خليط من أول أكسيد الكربون والأكسجين، فصار حجم الغاز بعد التفاعل (في الظروف الأصلية) 70% من حجم الخليط الأصلي.',
                                           'In a catalytic-converter laboratory a mixture of carbon monoxide and oxygen was burned; after reaction the gas volume (original state) was 70% of the original mixture.')),
                        ('232-B', 0.90, ('أُحرق خليط من CO وO₂ في جهاز اختبار، فنقص حجم الغاز بعد التفاعل بنسبة 10% عن الخليط الأصلي (في الظروف الأصلية).',
                                           'A CO–O₂ mixture was burned in a test rig; after reaction the gas volume was 10% less than the original mixture (original state).'))]:
    o = 1 - rem; co = 2*o
    L.append(XQ(ref, story,
      ('ما التركيب الحجمي الممكن للخليط الأصلي؟', 'What are the possible percentage by volume compositions of the original mixture?'),
      P(f'CO {pc(1 - o)}', f'O₂ {pc(o)}', 'أو · or', f'CO {pc(co)}', f'O₂ {pc(1 - co)}'),
      [(P(f'CO {pc(2*(1 - rem)*2/3)}', f'O₂ {pc(1 - 2*(1 - rem)*2/3)}', 'أو · or', f'CO {pc(1 - (1 - rem)*2/3)}', f'O₂ {pc((1 - rem)*2/3)}'), 'عومل التفاعل كأن النواتج تختفي (النقص = 3 حجوم) كما في احتراق H₂، مع أن CO₂ غاز يبقى.'),
       (P(f'CO {pc(co)}', f'O₂ {pc(1 - co)}', 'فقط · only'), 'أُهمل الحل الذي يكون فيه CO فائضًا.'),
       (P(f'CO {pc(1 - rem)}', f'O₂ {pc(rem)}', 'أو · or', f'CO {pc(rem)}', f'O₂ {pc(1 - rem)}'), 'عُدّ النقص حجم CO المحترق بدل حجم O₂ المستهلك.')],
      ['2 CO + O₂ → 2 CO₂: كل 3 حجوم متفاعلة تعطي حجمين، فالنقص = حجم O₂ المستهلك.',
       f'النقص $= {g(o, 2)}$ ⇒ O₂ المتفاعل $= {g(o, 2)}$ وCO المتفاعل $= {g(co, 2)}$.',
       f'إن نفد O₂: الخليط O₂ ${pc(o)}$ وCO ${pc(1 - o)}$ (فائض CO)؛ وإن نفد CO: الخليط CO ${pc(co)}$ وO₂ ${pc(1 - co)}$.', TWO],
      kind='استنتاج'))

# ---- 233-A: الكثافة 1.358 g/dm³ (قياسية) ----
Mb = 1.358*VS
y1 = (Mb - 32)/12; a1 = y1/(1 + y1/2)           # O₂ فائض: CO₂ = a، الكلي = 1 − a/2
y2 = (Mb - 28)/16; b2 = y2/(2 + y2)              # CO فائض: CO₂ = 2b، الكلي = 1 − b
L.append(XQ('233-A',
  ('في تجربة لمعايرة مجس غازات أُحرق خليط من CO وO₂، فكانت كثافة الغاز الناتج 1.358 g/dm³ في الظروف القياسية (24.5 dm³/mol).',
   'In an experiment to calibrate a gas sensor a CO–O₂ mixture was burned; the density of the gas formed was 1.358 g/dm³ in standard state (24.5 dm³/mol).'),
  ('ما التركيب الحجمي الممكن للخليط الأصلي؟', 'What are the possible percentage by volume compositions of the original mixture?'),
  P(f'CO {pc(a1)}', 'أو · or', f'CO {pc(1 - b2)}'),
  [(P(f'CO {pc(y1)}', 'أو · or', f'CO {pc(1 - y2)}'), 'عُدّت نسبة CO₂ في الغاز الناتج نسبةَ CO في الخليط الأصلي، مع أن الحجم الكلي يتغير بالتفاعل.'),
   (P(f'CO {pc(a1)}', 'فقط · only'), 'أُهمل الحل الذي يكون فيه CO فائضًا.'),
   (P(f'CO {pc(1 - (1.358*VN - 28)/16/(2 + (1.358*VN - 28)/16))}', 'فقط · only'), 'حُسبت الكتلة المولية بالحجم المولاري العادي 22.41 dm³/mol (30.4 g/mol)، فلا يصلح إلا حل CO الفائض.')],
  [f'$\\bar{{M}} = 1.358\\times24.5 = {g(Mb, 4)}\\ \\text{{g/mol}}$، والغاز الناتج CO₂ مع الفائض (O₂ أو CO).',
   f'O₂ فائض: $44y + 32(1 - y) = {g(Mb, 4)}$ ⇒ $y = {g(y1)}$؛ ولخليط فيه $a$ CO: $a/(1 - a/2) = {g(y1)}$ ⇒ CO ${pc(a1)}$.',
   f'CO فائض: $44y + 28(1 - y) = {g(Mb, 4)}$ ⇒ $y = {g(y2)}$؛ ولخليط فيه $b$ O₂: $2b/(1 - b) = {g(y2)}$ ⇒ O₂ ${pc(b2)}$ وCO ${pc(1 - b2)}$.', TWO],
  kind='استنتاج', diff='صعب', order='asc'))

# ---- 233-B+C (جدول) ----
MbB = 0.1224/0.1*VS; yB = (MbB - 28)/16; bB = yB/(2 + yB)
L.append(XQ('233-BC',
  ('يقارن مختبر نتيجتين لحرق خليطين من CO وO₂ (الجدول). (1) كتلة 100.0 cm³ من الغاز الناتج في الظروف القياسية 122.4 mg. (2) الكثافة النسبية للغاز الناتج إلى الأكسجين 1.375.',
   'A laboratory compares the results of burning two CO–O₂ mixtures (table). (1) 100.0 cm³ of the gas formed weighs 122.4 mg in standard state. (2) The relative density of the gas formed referred to oxygen is 1.375.'),
  ('ما نسبة الأكسجين في كل خليط أصلي؟', 'What is the percentage of oxygen in each original mixture?'),
  P(f'(1) O₂ {pc(bB)}', '(2) O₂ 33.3%'),
  [(P(f'(1) O₂ {pc(1 - (MbB - 32)/12)}' if MbB > 32 else f'(1) O₂ {pc(yB)}', '(2) O₂ 33.3%'), 'عُدّت نسبة CO₂ في الغاز الناتج نسبةَ O₂ في الخليط.'),
   (P(f'(1) O₂ {pc(bB)}', '(2) O₂ 50.0%'), 'في (2) الغاز الناتج CO₂ نقي (44 g/mol)، فالخليط حسابي 2 : 1 لا 1 : 1.'),
   (P(f'(1) O₂ {pc(((0.1224/0.1*VN) - 28)/16/(2 + ((0.1224/0.1*VN) - 28)/16))}' if 0.1224/0.1*VN > 28 else '(1) O₂ 0%', '(2) O₂ 33.3%'), 'حُسبت الكتلة المولية بالحجم المولاري العادي (فتخرج أقل من 28 g/mol).')],
  [f'(1) $\\bar{{M}} = (0.1224/0.1000)\\times24.5 = {g(MbB, 4)}$؛ أقل من 32 فالفائض CO لا O₂: $44y + 28(1 - y) = {g(MbB, 4)}$ ⇒ $y(\\text{{CO}}_2) = {g(yB)}$.',
   f'لخليط فيه $b$ O₂: CO₂ $= 2b$ والكلي $1 - b$ ⇒ $2b/(1 - b) = {g(yB)}$ ⇒ $b = {g(bB)}$.',
   '(2) $\\bar{M} = 1.375\\times32 = 44.0$ = كتلة CO₂، فلا فائض: الخليط حسابي CO : O₂ = 2 : 1، أي O₂ 33.3%.'],
  stimulus={'headers': ['التجربة · Run', 'القياس بعد الاحتراق · Measurement after combustion'],
            'rows': [['1', 'm(100.0 cm³, 25 °C) = 122.4 mg'], ['2', 'd(O₂) = 1.375']]}))

# ---- 234-A: CO + CO₂ + O₂ ----
M1, M2 = 1.3380*29, 1.4083*29; dec = 1 - M1/M2; co = 2*dec; c = (M1 - 28*co - 32*(1 - co))/12
L.append(XQ('234-A',
  ('في وحدة لمعالجة غاز العادم يمر خليط من CO وCO₂ وO₂ على محفّز فيحترق CO كله، ويبقى الأكسجين فائضًا. الكثافة النسبية للخليط إلى الهواء ($M_\\text{air} = 29$ g/mol) 1.3380 قبل المحفّز، و1.4083 بعده.',
   'In an exhaust-treatment unit a mixture of CO, CO₂ and O₂ passes over a catalyst and all the CO burns, with oxygen remaining in excess. The relative density of the mixture referred to air ($M_\\text{air} = 29$ g/mol) is 1.3380 before the catalyst and 1.4083 after it.'),
  ('ما التركيب الحجمي للخليط الأصلي؟', 'What is the percentage by volume composition of the original mixture?'),
  P(f'CO {pc(co)}', f'CO₂ {pc(c)}', f'O₂ {pc(1 - co - c)}'),
  [(P(f'CO {pc(dec)}', f'CO₂ {pc((M1 - 28*dec - 32*(1 - dec))/12)}', f'O₂ {pc(1 - dec - (M1 - 28*dec - 32*(1 - dec))/12)}'), 'عُدّ النقص في كمية المادة حجمَ CO بدل حجم O₂ المستهلك (نصف CO).'),
   (P(f'CO {pc(co)}', f'CO₂ {pc(1 - co - c)}', f'O₂ {pc(c)}'), 'بُدّل CO₂ وO₂ عند حل معادلة الكتلة المولية.'),
   (P(f'CO {pc(2*(M2 - M1)/290)}', f'CO₂ {pc((M1 - 28*2*(M2 - M1)/290 - 32*(1 - 2*(M2 - M1)/290))/12)}', f'O₂ {pc(1 - 2*(M2 - M1)/290 - (M1 - 28*2*(M2 - M1)/290 - 32*(1 - 2*(M2 - M1)/290))/12)}'), 'عومل الفرق بين الكثافتين النسبيتين (0.0703) كأنه نسبة O₂ المستهلك مباشرة.')],
  [f'الكتلة محفوظة: $n_2/n_1 = \\bar{{M}}_1/\\bar{{M}}_2 = {g(M1, 5)}/{g(M2, 5)} = {g(M1/M2, 4)}$، فالنقص ${g(dec)}$ لكل 1 mol.',
   f'2 CO + O₂ → 2 CO₂: النقص = O₂ المستهلك، فـ CO $= 2\\times{g(dec)} = {g(co)}$.',
   f'$28\\times{g(co)} + 44c + 32({g(1 - co)} - c) = {g(M1, 5)}$ ⇒ $c(\\text{{CO}}_2) = {g(c)}$، والباقي O₂ ${g(1 - co - c)}$.'],
  order='asc'))

# ---- 234-B: H₂ + N₂ + O₂ ----
L.append(XQ('234-B',
  ('في تجربة على خليط من H₂ وN₂ وO₂ كثافته النسبية إلى الأكسجين 0.75، أُشعل الخليط ثم بُرّد بسرعة (فلم تتكون أمونيا) وأُزيل الماء السائل. الكثافة النسبية للغاز المتبقي إلى الأكسجين 0.91.',
   'In an experiment on an H₂–N₂–O₂ mixture whose relative density referred to oxygen is 0.75, the mixture was ignited, then cooled quickly (no ammonia formed) and the liquid water removed. The relative density of the remaining gas referred to oxygen is 0.91.'),
  ('ما التركيب الحجمي للخليط الأصلي؟', 'What is the percentage by volume composition of the original mixture?'),
  P('H₂ 20%', 'N₂ 50%', 'O₂ 30%'),
  [(P('H₂ 20%', 'N₂ 30%', 'O₂ 50%'), 'بُدّل N₂ وO₂ عند الحل.'),
   (P('H₂ 20%', 'N₂ 52%', 'O₂ 28%'), 'عُدّت نسبة O₂ في الغاز المتبقي (28%) نسبتَه في الخليط الأصلي.'),
   (P('H₂ 40%', 'N₂ 30%', 'O₂ 30%'), 'افتُرض أن الأكسجين هو الذي نفد (الهيدروجين فائض)، وهذا مستحيل لأن $\\bar{M}_2 = 29.1 > 28$.')],
  ['$\\bar{M}_1 = 0.75\\times32 = 24.0$ و$\\bar{M}_2 = 0.91\\times32 = 29.1\\ \\text{g/mol}$. لأن $\\bar{M}_2 > 28$ فالغاز المتبقي N₂ وO₂: الهيدروجين نفد والأكسجين فائض.',
   'نسبة O₂ في الغاز المتبقي: $(29.1 - 28)/4 = 0.28$.',
   'الخليط ($h$ H₂، $n$ N₂، $o$ O₂): $2h + 28n + 32o = 24$، وبعد الاحتراق O₂ المتبقي $o - h/2$ ويشكّل 28% من $(n + o - h/2)$.',
   'بالحل مع $h + n + o = 1$: $h \\approx 0.20$، $n \\approx 0.50$، $o \\approx 0.30$ (تحقُّق: $\\bar{M}_1 = 0.4 + 14 + 9.6 = 24.0$، وبعده $(14 + 6.4)/0.70 = 29.1$ ✓).'],
  kind='حساب'))

# ---- 234-C: CO + N₂ + O₂ (عادية) ----
M1, M2 = 1.3208*VN, 1.4676*VN; dec = 1 - M1/M2; co = 2*dec; n = (28*co + 32*(1 - co) - M1)/4; o = 1 - co - n
L.append(XQ('234-C',
  ('غاز مداخن يحتوي CO وN₂ وO₂ كثافته 1.3208 g/dm³ في الظروف العادية. بعد مروره على محفّز احتراق ارتفعت كثافته إلى 1.4676 g/dm³ في الظروف نفسها.',
   'A flue gas containing CO, N₂ and O₂ has a density of 1.3208 g/dm³ in normal state. After passing over a combustion catalyst its density rose to 1.4676 g/dm³ in the same state.'),
  ('ما التركيب الحجمي للغاز الأصلي؟', 'What is the percentage by volume composition of the original gas?'),
  P(f'CO {pc(co)}', f'N₂ {pc(n)}', f'O₂ {pc(o)}'),
  [(P(f'CO {pc(dec)}', f'N₂ {pc((28*dec + 32*(1 - dec) - M1)/4)}', f'O₂ {pc(1 - dec - (28*dec + 32*(1 - dec) - M1)/4)}'), 'عُدّ النقص في كمية المادة حجمَ CO بدل حجم O₂ المستهلك.'),
   (P(f'CO {pc(co)}', f'N₂ {pc(o + 0.1)}', f'O₂ {pc(n - 0.1)}'), 'عُدّ O₂ المتبقي بعد الاحتراق (0.30) نسبةَ O₂ في الغاز الأصلي.'),
   (P(f'CO {pc(co)}', f'N₂ {pc(1 - co)}', 'O₂ 0%'), 'لأن CO وN₂ لهما الكتلة المولية نفسها (28) ظُن أن الأكسجين غير موجود، مع أن احتراق CO يحتاجه.')],
  [f'$\\bar{{M}}_1 = 1.3208\\times22.41 = {g(M1, 4)}$ و$\\bar{{M}}_2 = 1.4676\\times22.41 = {g(M2, 4)}\\ \\text{{g/mol}}$؛ لا يُزال شيء فالكتلة محفوظة.',
   f'$n_2/n_1 = {g(M1, 4)}/{g(M2, 4)} = {g(M1/M2, 3)}$ ⇒ O₂ المستهلك $= {g(dec, 2)}$ وCO $= {g(co, 2)}$.',
   f'CO وN₂ كتلتهما 28: $28(1 - o) + 32o = {g(M1, 4)}$ ⇒ $o(\\text{{O}}_2) = {g(o, 2)}$، وN₂ $= {g(n, 2)}$.'],
  order='asc'))

# ---- 235-A و235-B: الغاز الساخن (مع بخار الماء) ----
M1, M2 = 28.4, 29.9; dec = 1 - M1/M2; co = 2*dec; m = (28*co + 32*(1 - co) - M1)/16
L.append(XQ('235-A',
  ('في مفاعل تجريبي يحتوي خليطًا من الميثان وCO وفائض من الأكسجين، الكتلة المولية المتوسطة 28.4 g/mol. بعد الاحتراق ارتفعت الكتلة المولية المتوسطة للغاز الساخن (وفيه بخار الماء) إلى 29.9 g/mol.',
   'An experimental reactor contains methane, CO and excess oxygen with an average molar mass of 28.4 g/mol. After combustion the average molar mass of the hot gas (including water vapour) rose to 29.9 g/mol.'),
  ('ما التركيب الحجمي للخليط الأصلي؟', 'What is the percentage by volume composition of the original mixture?'),
  P(f'CH₄ {pc(m)}', f'CO {pc(co)}', f'O₂ {pc(1 - m - co)}'),
  [(P(f'CH₄ {pc(dec)}', f'CO {pc(co)}', f'O₂ {pc(1 - dec - co)}'), 'نُسب النقص في كمية المادة إلى احتراق الميثان، مع أن CH₄ + 2 O₂ → CO₂ + 2 H₂O(g) لا يغيّر عدد المولات.'),
   (P(f'CH₄ {pc(m)}', f'CO {pc(dec)}', f'O₂ {pc(1 - m - dec)}'), 'عُدّ النقص حجمَ CO بدل نصفه.'),
   (P(f'CH₄ {pc(co)}', f'CO {pc(m)}', f'O₂ {pc(1 - m - co)}'), 'بُدّل CH₄ وCO.')],
  [f'الكتلة محفوظة (الماء بخار لم يُزل): $n_2/n_1 = 28.4/29.9 = {g(M1/M2, 4)}$، فالنقص ${g(dec, 3)}$ لكل 1 mol.',
   f'احتراق CH₄ لا يغيّر عدد المولات (3 → 3)، و2 CO + O₂ → 2 CO₂ ينقصها بحجم O₂، فـ CO $= 2\\times{g(dec, 3)} = {g(co, 2)}$.',
   f'$16m + 28\\times{g(co, 2)} + 32(1 - {g(co, 2)} - m) = 28.4$ ⇒ $m(\\text{{CH}}_4) = {g(m, 2)}$، وO₂ ${pc(1 - m - co)}$.'],
  order='asc'))

M1, M2 = 24.60, 25.89; dec = 1 - M1/M2; h = 2*dec; m = (2*h + 32*(1 - h) - M1)/16
L.append(XQ('235-B',
  ('خليط من الميثان والهيدروجين وفائض من الأكسجين كتلته المولية المتوسطة 24.60 g/mol. بعد الاحتراق صارت الكتلة المولية المتوسطة للغاز الساخن (وفيه بخار الماء) 25.89 g/mol.',
   'A mixture of methane, hydrogen and excess oxygen has an average molar mass of 24.60 g/mol. After combustion the average molar mass of the hot gas (including water vapour) is 25.89 g/mol.'),
  ('ما التركيب الحجمي للخليط الأصلي؟', 'What is the percentage by volume composition of the original mixture?'),
  P(f'CH₄ {pc(m)}', f'H₂ {pc(h)}', f'O₂ {pc(1 - m - h)}'),
  [(P(f'CH₄ {pc(m)}', f'H₂ {pc(dec)}', f'O₂ {pc(1 - m - dec)}'), 'عُدّ النقص حجمَ H₂ بدل نصفه (2 H₂ + O₂ → 2 H₂O ينقص بحجم O₂).'),
   (P(f'CH₄ {pc(h)}', f'H₂ {pc(m)}', f'O₂ {pc(1 - m - h)}'), 'بُدّل CH₄ وH₂.'),
   (P(f'CH₄ {pc((32 - M1)/16)}', 'H₂ 0%', f'O₂ {pc(1 - (32 - M1)/16)}'), 'أُهمل تغيّر عدد المولات فعُدّ الخليط ميثانًا وأكسجينًا فقط.')],
  [f'الكتلة محفوظة: $n_2/n_1 = 24.60/25.89 = {g(M1/M2, 4)}$، فالنقص ${g(dec, 3)}$ لكل 1 mol.',
   f'احتراق CH₄ لا يغيّر عدد المولات، و2 H₂ + O₂ → 2 H₂O(g) ينقصها بحجم O₂ المستهلك، فـ H₂ $= 2\\times{g(dec, 3)} = {g(h, 2)}$.',
   f'$16m + 2\\times{g(h, 2)} + 32(1 - {g(h, 2)} - m) = 24.60$ ⇒ $m(\\text{{CH}}_4) = {g(m, 3)}$، وO₂ ${pc(1 - m - h)}$.'],
  order='asc'))

write('../questions/2-6.json', 'مسائل مخاليط الغازات 4', L)
