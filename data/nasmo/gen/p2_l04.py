# الجزء 2، الدرس 4: مسائل مخاليط الغازات 3 — التحليل الحجمي للغازات (219–223) بأسلوب السؤال المطوَّر
# 222-B تُركت: معطياتها متناقضة (لا حل موجبًا لخليط CH₄ وH₂ بهذه الحجوم).
from qlib import *
from figlib import flow_png
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
IMGDIR = '../../../public/qimg/nasmo/'
KOH = 'محلول KOH المركز يمتص CO₂ فقط (CO₂ + 2 KOH → K₂CO₃ + H₂O)، فالنقص في الحجم = حجم CO₂.'

# ---- 219 (A+B): CO + H₂ من نسبة النواتج ----
L.append(XQ('219',
  ('يحلّل مختبر عينتين من «غاز التخليق» (CO + H₂) بحرقهما وقياس النواتج. في العينة الأولى كانت كمية الماء الناتج 1.2 ضعف كمية CO₂، وفي الثانية كانت كمية CO₂ الناتج 1.6 ضعف كمية الماء.',
   'A laboratory analyses two samples of “synthesis gas” (CO + H₂) by burning them and measuring the products. In the first sample the amount of water formed was 1.2 times that of CO₂; in the second, the amount of CO₂ formed was 1.6 times that of water.'),
  ('ما النسبة الحجمية للهيدروجين في كل عينة؟', 'What is the percentage by volume of hydrogen in each sample?'),
  P(f'(1) H₂ {g(1.2/2.2*100)}%', f'(2) H₂ {g(1/2.6*100)}%'),
  [(P(f'(1) H₂ {g(1/2.2*100)}%', f'(2) H₂ {g(1.6/2.6*100)}%'), 'قُلبت النسبتان: حُسبت نسبة CO بدل H₂.'),
   (P(f'(1) H₂ {g(2.4/3.4*100)}%', f'(2) H₂ {g(0.5/1.5*100)}%'), 'افتُرض أن جزيء H₂ يعطي جزيئين من الماء (أو أن CO يعطي نصف جزيء CO₂).'),
   (P('(1) H₂ 120%', '(2) H₂ 62.5%'), 'عُدّت النسبة بين النواتج نسبة مئوية مباشرة دون تحويلها إلى كسر من الخليط.')],
  ['CO + 0.5 O₂ → CO₂ وH₂ + 0.5 O₂ → H₂O: كل mol CO يعطي 1 mol CO₂، وكل mol H₂ يعطي 1 mol H₂O.',
   f'العينة 1: $n(\\text{{H}}_2) : n(\\text{{CO}}) = 1.2 : 1$، فـ $x(\\text{{H}}_2) = 1.2/2.2 = {g(1.2/2.2*100)}\\%$.',
   f'العينة 2: $n(\\text{{CO}}) : n(\\text{{H}}_2) = 1.6 : 1$، فـ $x(\\text{{H}}_2) = 1/2.6 = {g(1/2.6*100)}\\%$.'],
  diff='متوسط'))

# ---- 220 (A+B): CO + CH₄ وCH₄ + H₂ ----
L.append(XQ('220',
  ('في مصنع للأسمدة يُحلَّل غازان: (1) خليط من CO والميثان أعطى بالاحتراق كمية CO₂ تساوي 1.2 ضعف كمية الماء، (2) خليط من الميثان والهيدروجين أعطى كمية ماء تساوي 2.2 ضعف كمية CO₂.',
   'In a fertiliser plant two gases are analysed: (1) a mixture of CO and methane gave on combustion an amount of CO₂ 1.2 times that of water; (2) a mixture of methane and hydrogen gave an amount of water 2.2 times that of CO₂.'),
  ('ما نسبة الميثان بالحجم في كل خليط؟', 'What is the percentage by volume of methane in each mixture?'),
  P(f'(1) CH₄ {g(1/2.4*100)}%', f'(2) CH₄ {g(1/1.2*100)}%'),
  [(P(f'(1) CH₄ {g(1/2.2*100)}%', f'(2) CH₄ {g(1/2.2*100)}%'), 'أُخذ الميثان يعطي جزيء ماء واحدًا (والصحيح 2 H₂O).'),
   (P(f'(1) CH₄ {g(1.4/2.4*100)}%', f'(2) CH₄ {g(0.2/1.2*100)}%'), 'حُسبت نسبة المكوّن الآخر (CO أو H₂) بدل الميثان.'),
   (P(f'(1) CH₄ {g(1/2.2*100)}%', f'(2) CH₄ {g(1/1.2*100)}%'), 'في الخليط الأول أُهمل أن CO₂ يأتي من الغازين معًا (CO وCH₄).')],
  ['CH₄ + 2 O₂ → CO₂ + 2 H₂O، CO + 0.5 O₂ → CO₂، H₂ + 0.5 O₂ → H₂O.',
   'الخليط 1 ($a$ CO، $b$ CH₄): $n(\\text{CO}_2) = a + b$ و$n(\\text{H}_2\\text{O}) = 2b$؛ $a + b = 1.2\\times2b$ ⇒ $a = 1.4b$، فـ $x(\\text{CH}_4) = 1/2.4 = ' + g(1/2.4*100) + '\\%$.',
   'الخليط 2 ($b$ CH₄، $c$ H₂): $n(\\text{CO}_2) = b$ و$n(\\text{H}_2\\text{O}) = 2b + c = 2.2b$ ⇒ $c = 0.2b$، فـ $x(\\text{CH}_4) = 1/1.2 = ' + g(1/1.2*100) + '\\%$.'],
  order='asc'))

# ---- 221-A: الشكل ----
FIG = '2-04-eudiometer-co-h2.png'
flow_png(IMGDIR + FIG, [['Start', '10.0 cm³ (CO + H₂)', '+ excess O₂'], ['After burning', 'water condensed', '10.0 cm³'], ['After KOH', '4.0 cm³']], ['spark', 'conc. KOH'], H=440)
L.append(XQ('221-A',
  ('في تجربة بمقياس الغازات (الإيديومتر) خُلط 10.0 cm³ من خليط CO وH₂ مع فائض من الأكسجين وأُشعل بشرارة، ثم كُثّف الماء ومُرّر الغاز في محلول KOH مركز. كل الحجوم مقيسة في الظروف الأصلية، ويبيّن الشكل نتائج القياس.',
   'In a eudiometer experiment 10.0 cm³ of a CO–H₂ mixture was mixed with excess oxygen and sparked; the water was condensed and the gas passed through concentrated KOH solution. All volumes are measured in the original state; the figure shows the results.'),
  ('ما الغاز الذي يتفاعل مع KOH، وما نسبة CO في الخليط، وما حجم الأكسجين الفائض؟', 'Which gas reacts with KOH, what is the percentage of CO in the mixture, and what volume of oxygen was in excess?'),
  P('CO₂', 'CO 60.0%', 'O₂ 4.0 cm³'),
  [(P('O₂', 'CO 40.0%', 'O₂ 6.0 cm³'), 'KOH لا يمتص الأكسجين؛ هو يمتص الغاز الحمضي CO₂.'),
   (P('CO₂', 'CO 40.0%', 'O₂ 4.0 cm³'), 'عُدّ الحجم المتبقي بعد KOH (4.0 cm³) حجم CO₂ بدل النقص (6.0 cm³).'),
   (P('CO₂', 'CO 60.0%', 'O₂ 10.0 cm³'), 'عُدّ الغاز الجاف كله (10.0 cm³) أكسجينًا فائضًا، مع أن فيه CO₂.')],
  [KOH,
   'النقص $10.0 - 4.0 = 6.0\\ \\text{cm}^3$ هو CO₂، وكل حجم CO يعطي حجمًا مساويًا من CO₂، فـ $V(\\text{CO}) = 6.0$ أي $60.0\\%$، وH₂ $4.0\\ \\text{cm}^3$.',
   'الغاز المتبقي بعد KOH (4.0 cm³) هو الأكسجين الفائض (الماء كُثّف).'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'مخطط ثلاث مراحل: البداية 10.0 cm³ من CO وH₂ مع فائض من O₂، ثم بعد الإشعال بشرارة وتكثيف الماء يبقى 10.0 cm³ من الغاز الجاف، ثم بعد التمرير في KOH المركز يبقى 4.0 cm³'}],
  kind='استنتاج', diff='متوسط'))

# ---- 221-B ----
L.append(XQ('221-B',
  ('حُلّل 20.0 cm³ من خليط CO وH₂ بالطريقة نفسها: أُضيف فائض من الأكسجين وأُشعل الخليط، فكان حجم الغاز الجاف 15.0 cm³، وصار 12.0 cm³ بعد التمرير في KOH المركز (الحجوم في الظروف الأصلية).',
   '20.0 cm³ of a CO–H₂ mixture was analysed the same way: excess oxygen was added and the mixture ignited; the dry gas was 15.0 cm³, and 12.0 cm³ after passing through concentrated KOH (volumes in the original state).'),
  ('ما تركيب الخليط الأصلي، وما حجم الأكسجين الفائض؟', 'What is the composition of the original mixture, and the volume of oxygen in excess?'),
  P('CO 15.0%', 'H₂ 85.0%', 'O₂ 12.0 cm³'),
  [(P('CO 60.0%', 'H₂ 40.0%', 'O₂ 3.0 cm³'), 'عُدّ الحجم المتبقي بعد KOH (12.0 cm³) حجم CO₂ بدل النقص.'),
   (P('CO 15.0%', 'H₂ 85.0%', 'O₂ 15.0 cm³'), 'عُدّ الغاز الجاف كله (15.0 cm³) أكسجينًا فائضًا.'),
   (P('CO 25.0%', 'H₂ 75.0%', 'O₂ 12.0 cm³'), 'حُسب CO من نقص الحجم بعد الاحتراق (20.0 − 15.0 = 5.0) بدل حجم CO₂.')],
  [KOH + ' فـ $V(\\text{CO}_2) = 15.0 - 12.0 = 3.0\\ \\text{cm}^3$.',
   '$V(\\text{CO}) = V(\\text{CO}_2) = 3.0\\ \\text{cm}^3$ أي $15.0\\%$، و$V(\\text{H}_2) = 17.0\\ \\text{cm}^3$ أي $85.0\\%$.',
   'الأكسجين الفائض هو المتبقي بعد KOH: $12.0\\ \\text{cm}^3$.'],
  diff='متوسط'))

# ---- 221-C ----
L.append(XQ('221-C',
  ('في مختبر لتحليل الغاز الحيوي خُلط 10.0 cm³ من خليط الميثان والهيدروجين مع فائض من الأكسجين وأُشعل، فكان الغاز الجاف 10.0 cm³، ونقص بمقدار 2.0 cm³ عند تمريره في KOH المركز (الحجوم في الظروف الأصلية).',
   'In a biogas analysis laboratory 10.0 cm³ of a methane–hydrogen mixture was mixed with excess oxygen and ignited; the dry gas was 10.0 cm³ and decreased by 2.0 cm³ when passed through concentrated KOH (volumes in the original state).'),
  ('ما نسبة الميثان في الخليط، وما حجم الأكسجين الفائض؟', 'What is the percentage of methane in the mixture, and the volume of oxygen in excess?'),
  P('CH₄ 20.0%', 'O₂ 8.0 cm³'),
  [(P('CH₄ 80.0%', 'O₂ 2.0 cm³'), 'بُدّل الحجمان: عُدّ المتبقي بعد KOH (8.0) حجم CO₂.'),
   (P('CH₄ 20.0%', 'O₂ 10.0 cm³'), 'عُدّ الغاز الجاف كله أكسجينًا فائضًا.'),
   (P('CH₄ 10.0%', 'O₂ 8.0 cm³'), 'افتُرض أن جزيء الميثان يعطي جزيئين من CO₂.')],
  [KOH + ' فـ $V(\\text{CO}_2) = 2.0\\ \\text{cm}^3$.',
   'CH₄ + 2 O₂ → CO₂ + 2 H₂O: $V(\\text{CH}_4) = V(\\text{CO}_2) = 2.0\\ \\text{cm}^3$ أي $20.0\\%$، والباقي H₂ $8.0\\ \\text{cm}^3$.',
   'المتبقي بعد KOH $10.0 - 2.0 = 8.0\\ \\text{cm}^3$ هو الأكسجين الفائض.'],
  diff='متوسط'))

# ---- 222-A: 20.0 cm³ (CH₄ + CO) + 30 cm³ O₂ → 28.0 cm³ ----
a = (22 - 10)/1.5; b = 20 - a; ex = 30 - 2*a - 0.5*b
L.append(XQ('222-A',
  ('في تجربة لتحليل غاز الفحم خُلط 20.0 cm³ من خليط الميثان وأول أكسيد الكربون مع 30 cm³ من الأكسجين وأُشعل، ثم كُثّف الماء فبقي 28.0 cm³ من الغاز (الحجوم في الظروف الأصلية).',
   'In a coal-gas analysis 20.0 cm³ of a methane–carbon monoxide mixture was mixed with 30 cm³ oxygen and ignited; after condensing the water 28.0 cm³ of gas remained (volumes in the original state).'),
  ('ما تركيب الخليط الأصلي، وما حجم الأكسجين الفائض؟', 'What is the composition of the original mixture, and the volume of oxygen in excess?'),
  P(f'CH₄ {g(a/20*100)}%', f'CO {g(b/20*100)}%', f'O₂ {g(ex, 2)} cm³'),
  [(P(f'CH₄ {g(b/20*100)}%', f'CO {g(a/20*100)}%', f'O₂ {g(30 - 2*b - 0.5*a, 2)} cm³'), 'بُدّل الغازان في الحل.'),
   (P('CH₄ 50.0%', 'CO 50.0%', 'O₂ 8.0 cm³'), 'افتُرض أن الخليط متساوي الحجمين دون حل المعادلتين.'),
   (P(f'CH₄ {g(a/20*100)}%', f'CO {g(b/20*100)}%', 'O₂ 28.0 cm³'), 'عُدّ الغاز الجاف كله أكسجينًا فائضًا، وفيه 20.0 cm³ من CO₂.')],
  ['نفرض $a$ CH₄ و$b$ CO: $a + b = 20.0$، وكلاهما يعطي CO₂ بحجمه، فـ $V(\\text{CO}_2) = 20.0\\ \\text{cm}^3$.',
   'الغاز الجاف = CO₂ + O₂ المتبقي: $20.0 + (30 - 2a - 0.5b) = 28.0$ ⇒ $2a + 0.5b = 22.0$.',
   f'بالتعويض $b = 20.0 - a$: $1.5a = 12.0$ ⇒ $a = {g(a, 2)}$ و$b = {g(b, 2)}\\ \\text{{cm}}^3$، أي CH₄ ${g(a/20*100)}\\%$ وCO ${g(b/20*100)}\\%$.',
   f'الأكسجين الفائض $= 28.0 - 20.0 = {g(ex, 2)}\\ \\text{{cm}}^3$.'],
  order='asc'))

# ---- 223-A: CH₄ + CO + H₂ ----
co2v = 15.5 - 8.0; h2 = 10 - co2v; used = 20 - 8; a = (used - 0.5*h2 - 0.5*co2v)/1.5; b = co2v - a
L.append(XQ('223-A',
  ('يحلّل مختبر غاز المدن (CH₄ وCO وH₂): خُلط 10.0 cm³ منه مع 20.00 cm³ من الأكسجين وأُشعل، فكان الغاز الجاف 15.5 cm³، ثم صار 8.0 cm³ بعد التمرير في KOH المركز (الحجوم في الظروف الأصلية). يلخّص الجدول القياسات.',
   'A laboratory analyses town gas (CH₄, CO and H₂): 10.0 cm³ of it was mixed with 20.00 cm³ oxygen and ignited; the dry gas was 15.5 cm³, and 8.0 cm³ after passing through concentrated KOH (volumes in the original state). The table summarises the measurements.'),
  ('ما التركيب الحجمي للخليط، وما النسبة المئوية لفائض الأكسجين؟', 'What is the percentage by volume composition of the mixture, and the percentage of oxygen excess?'),
  P(f'CH₄ {g(a*10)}%', f'CO {g(b*10)}%', f'H₂ {g(h2*10)}%', f'{g(8/used*100)}%'),
  [(P(f'CH₄ {g(a*10)}%', f'CO {g(b*10)}%', f'H₂ {g(h2*10)}%', f'{g(8/20*100)}%'), 'نُسب الأكسجين الفائض إلى الأكسجين المُدخل (20.00) بدل المستهلك (12.0).'),
   (P(f'CH₄ {g(b*10)}%', f'CO {g(a*10)}%', f'H₂ {g(h2*10)}%', f'{g(8/used*100)}%'), 'بُدّل CH₄ وCO عند حل المعادلتين.'),
   (P(f'CH₄ {g((used - 0.5*8 - 0.5*2)/1.5*10)}%', f'CO {g((8 - (used - 0.5*8 - 0.5*2)/1.5)*10)}%', 'H₂ 20.0%', f'{g(7.5/12.5*100)}%'), 'عُدّ المتبقي بعد KOH (8.0) حجم CO₂ والنقص (7.5) أكسجينًا فائضًا.')],
  [KOH + ' $V(\\text{CO}_2) = 15.5 - 8.0 = 7.5\\ \\text{cm}^3$، والمتبقي 8.0 cm³ أكسجين فائض.',
   f'CH₄ وCO يعطيان CO₂ بحجمهما: $a + b = 7.5$، فـ $V(\\text{{H}}_2) = 10.0 - 7.5 = {g(h2, 2)}\\ \\text{{cm}}^3$.',
   f'O₂ المستهلك $= 20.00 - 8.0 = 12.0 = 2a + 0.5b + 0.5\\times{g(h2, 2)}$ ⇒ $1.5a = {g(1.5*a, 3)}$ ⇒ $a = {g(a)}$ و$b = {g(b)}\\ \\text{{cm}}^3$.',
   f'فائض الأكسجين $= 8.0/12.0 = {g(8/used*100)}\\%$.'],
  stimulus={'headers': ['المرحلة · Stage', 'الحجم · Volume (cm³)'],
            'rows': [['الخليط · mixture', '10.0'], ['الأكسجين المضاف · O₂ added', '20.00'], ['بعد الإشعال وتكثيف الماء · after ignition, dry', '15.5'], ['بعد KOH · after KOH', '8.0']]}))

# ---- 223-B: CO + CH₄ + H₂ مع ضعف حجمه O₂ ----
dry = 0.55*3; c = round(0.182*dry, 2); left = dry - c; usedO = 2 - left; h2 = 1 - c; a = (usedO - 0.5*h2 - 0.5*c)/1.5; b = c - a
L.append(XQ('223-B',
  ('خُلط غاز يحتوي CO والميثان والهيدروجين مع ضعف حجمه من الأكسجين وأُشعل. بعد تكثيف الماء والعودة إلى الظروف الأصلية كان حجم الغاز 55.0% من حجم الخليط الأصلي (الغاز + الأكسجين)، ثم نقص هذا الحجم بنسبة 18.2% عند تمريره في KOH المركز.',
   'A gas containing CO, methane and hydrogen was mixed with twice its volume of oxygen and ignited. After condensing the water and returning to the original state the gas volume was 55.0% of the original mixture (gas + oxygen), and this volume decreased by 18.2% when passed through concentrated KOH.'),
  ('ما التركيب الحجمي للغاز، وما النسبة المئوية لفائض الأكسجين؟', 'What is the percentage by volume composition of the gas, and the percentage of oxygen excess?'),
  P(f'CO {g(b*100)}%', f'CH₄ {g(a*100)}%', f'H₂ {g(h2*100)}%', f'{g(left/usedO*100)}%'),
  [(P(f'CO {g(b*100)}%', f'CH₄ {g(a*100)}%', f'H₂ {g(h2*100)}%', f'{g(left/2*100)}%'), 'نُسب الأكسجين الفائض إلى الأكسجين المُدخل بدل المستهلك.'),
   (P(f'CO {g(a*100)}%', f'CH₄ {g(b*100)}%', f'H₂ {g(h2*100)}%', f'{g(left/usedO*100)}%'), 'بُدّل CO وCH₄ عند حل المعادلتين.'),
   ((lambda c2: (lambda h, u: (lambda a2: P(f'CO {g((c2 - a2)*100)}%', f'CH₄ {g(a2*100)}%', f'H₂ {g(h*100)}%', f'{g((dry - c2)/u*100)}%'))((u - 0.5*h - 0.5*c2)/1.5))(1 - c2, 2 - (dry - c2)))(0.182*3),
    'حُسب نقص 18.2% من حجم الخليط الأصلي (3.00) بدل الغاز الجاف (1.65).')],
  ['نأخذ 1.00 حجم من الغاز و2.00 من O₂ (المجموع 3.00): الغاز الجاف $0.550\\times3.00 = 1.65$.',
   f'{KOH} $V(\\text{{CO}}_2) = 0.182\\times1.65 = {g(c, 2)}$، والمتبقي ${g(left, 3)}$ أكسجين فائض.',
   f'CO وCH₄ يعطيان CO₂ بحجمهما: $a + b = {g(c, 2)}$، فـ H₂ $= {g(h2, 2)}$؛ O₂ المستهلك $= 2.00 - {g(left, 3)} = {g(usedO, 2)} = 2a + 0.5b + 0.5\\times{g(h2, 2)}$ ⇒ $a(\\text{{CH}}_4) = {g(a, 2)}$ و$b(\\text{{CO}}) = {g(b, 2)}$.',
   f'فائض الأكسجين $= {g(left, 3)}/{g(usedO, 2)} = {g(left/usedO*100)}\\%$.'],
  order='shuffle'))

write('../questions/2-4.json', 'مسائل مخاليط الغازات 3', L)
