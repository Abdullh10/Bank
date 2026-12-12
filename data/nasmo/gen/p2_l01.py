# الجزء 2، الدرس 1: تركيب مخاليط الغازات (185–194) — بأسلوب السؤال المطوَّر
from qlib import *
from figlib import curve_png
VS, VN = 24.5, 22.41
L = []
g = sig
P = lambda *xs: ' · '.join(xs)            # بديل مركّب
MB = 'الكتلة المولية المتوسطة $\\bar{M} = \\sum x_i M_i$ (و$x_i$ هي النسبة بالحجم = النسبة بكمية المادة للغازات)'

# ---- 185: N₂ + O₂ ----
nN, nO = 5/VS, 7/VS; mN, mO = nN*28, nO*32; wO = mO/(mN + mO)*100; Mb = (mN + mO)/(nN + nO)
L.append(XQ('185',
  ('يجهّز فني في مركز للغوص خليطًا تجريبيًا بخلط 5.0 dm³ من النيتروجين مع 7.0 dm³ من الأكسجين، وكلاهما في الظروف القياسية (25 °C، 24.5 dm³/mol).',
   'A technician in a diving centre prepares a test mixture by mixing 5.0 dm³ nitrogen with 7.0 dm³ oxygen, both in standard state (25 °C, 24.5 dm³/mol).'),
  ('ما النسبة المئوية بالكتلة للأكسجين في الخليط، وما كتلته المولية المتوسطة؟', 'What is the percentage by mass of oxygen in the mixture and its average molar mass?'),
  P(f'{g(wO)}%', f'{g(Mb)} g/mol'),
  [(P(f'{g(7/12*100)}%', f'{g(Mb)} g/mol'), 'عوملت النسبة بالحجم (58.3%) كأنها النسبة بالكتلة.'),
   (P(f'{g(wO)}%', '30.0 g/mol'), 'أُخذ المتوسط البسيط (28 + 32)/2 دون مراعاة نسب الغازين.'),
   (P(f'{g(100 - wO)}%', f'{g(Mb)} g/mol'), 'هذه النسبة بالكتلة للنيتروجين لا الأكسجين.')],
  [f'الحجم الكلي $12.0\\ \\text{{dm}}^3$، والنسبة بالحجم: N₂ $41.7\\%$ وO₂ $58.3\\%$ (وهي نفسها النسبة بكمية المادة).',
   f'$n(\\text{{N}}_2) = 5.0/24.5 = {g(nN)}\\ \\text{{mol}}$ ($m = {g(mN)}\\ \\text{{g}}$)، و$n(\\text{{O}}_2) = {g(nO)}\\ \\text{{mol}}$ ($m = {g(mO)}\\ \\text{{g}}$).',
   f'$w(\\text{{O}}_2) = {g(mO)}/{g(mN + mO)}\\times100 = {g(wO)}\\%$.',
   f'$\\bar{{M}} = 0.417\\times28 + 0.583\\times32 = {g(Mb)}\\ \\text{{g/mol}}$.'], order='asc'))

# ---- 186A: Haber feed ----
L.append(XQ('186-A',
  ('في وحدة لتخليق الأمونيا يُغذّى المفاعل بخليط من النيتروجين والهيدروجين بنسبة حجمية 1 : 3 (في الظروف نفسها)، وهي النسبة الحسابية للتفاعل N₂ + 3 H₂ → 2 NH₃.',
   'In an ammonia synthesis unit the reactor is fed with a nitrogen–hydrogen mixture in the volume ratio 1 : 3 (same state), the stoichiometric ratio of N₂ + 3 H₂ → 2 NH₃.'),
  ('ما النسبة المئوية بالكتلة للهيدروجين في غاز التغذية، وما كتلته المولية المتوسطة؟', 'What is the percentage by mass of hydrogen in the feed gas and its average molar mass?'),
  P('17.6%', '8.50 g/mol'),
  [(P('75.0%', '8.50 g/mol'), 'عوملت النسبة بالحجم كأنها بالكتلة.'), (P('17.6%', '15.0 g/mol'), 'أُخذ المتوسط البسيط (28 + 2)/2.'), (P('6.67%', '8.50 g/mol'), 'حُسبت كتلة الهيدروجين بـ 1 g/mol (ذرة H لا جزيء H₂).')],
  ['في 4 mol من الخليط: 1 mol N₂ ($28\\ \\text{g}$) و3 mol H₂ ($6\\ \\text{g}$).', '$w(\\text{H}_2) = 6/34\\times100 = 17.6\\%$.', MB + ': $0.25\\times28 + 0.75\\times2 = 8.50\\ \\text{g/mol}$.'], order='asc'))

# ---- 187A: equal masses O₂/Cl₂ ----
xO = (1/32)/(1/32 + 1/71); Mb = 2/(1/32 + 1/71)
L.append(XQ('187-A',
  ('في مختبر لمعالجة المياه حُضّر خليط من الأكسجين والكلور يحتوي كتلتين متساويتين من الغازين.',
   'In a water-treatment laboratory a gas mixture is prepared containing equal masses of oxygen and chlorine.'),
  ('ما النسبة المئوية بالحجم للكلور في الخليط، وما كتلته المولية المتوسطة؟', 'What is the percentage by volume of chlorine in the mixture and its average molar mass?'),
  P(f'{g(100 - xO*100)}%', f'{g(Mb)} g/mol'),
  [(P('50.0%', '51.5 g/mol'), 'تساوي الكتلتين لا يعني تساوي الحجمين.'), (P(f'{g(100 - xO*100)}%', '51.5 g/mol'), 'أُخذ المتوسط البسيط للكتلتين الموليتين.'), (P(f'{g(xO*100)}%', f'{g(Mb)} g/mol'), 'هذه نسبة الأكسجين بالحجم.')],
  ['نأخذ $m = 1\\ \\text{g}$ من كل غاز: $n(\\text{O}_2) = 1/32 = 0.03125$ و$n(\\text{Cl}_2) = 1/71 = 0.01408\\ \\text{mol}$.',
   f'$x(\\text{{Cl}}_2) = 0.01408/0.04533 = {g(1 - xO)}$ أي ${g(100 - xO*100)}\\%$ بالحجم.',
   f'$\\bar{{M}} = m_\\text{{كلية}}/n_\\text{{كلية}} = 2/0.04533 = {g(Mb)}\\ \\text{{g/mol}}$.'], order='asc'))

# ---- 187B: N₂/NH₃ mass 2:3 ----
a, b = 2/28, 3/17; xA = b/(a + b); Mb = 5/(a + b)
L.append(XQ('187-B',
  ('عينة غاز أُخذت من مخرج مفاعل تحتوي النيتروجين والأمونيا فقط بنسبة كتلية 2 : 3.',
   'A gas sample taken from a reactor outlet contains only nitrogen and ammonia in the mass ratio 2 : 3.'),
  ('ما النسبة المئوية بالحجم للأمونيا، وما الكتلة المولية المتوسطة للعينة؟', 'What is the percentage by volume of ammonia and the average molar mass of the sample?'),
  P(f'{g(xA*100)}%', f'{g(Mb)} g/mol'),
  [(P('60.0%', f'{g(Mb)} g/mol'), 'عوملت النسبة الكتلية كأنها حجمية.'), (P(f'{g(100 - xA*100)}%', f'{g(Mb)} g/mol'), 'هذه نسبة النيتروجين.'), (P(f'{g(xA*100)}%', '22.5 g/mol'), 'أُخذ المتوسط البسيط للكتلتين الموليتين.')],
  [f'في 5 g: $n(\\text{{N}}_2) = 2/28 = {g(a)}$ و$n(\\text{{NH}}_3) = 3/17 = {g(b)}\\ \\text{{mol}}$.', f'$x(\\text{{NH}}_3) = {g(b)}/{g(a + b)} = {g(xA*100)}\\%$.', f'$\\bar{{M}} = 5/{g(a + b)} = {g(Mb)}\\ \\text{{g/mol}}$.'], order='asc'))

# ---- 188A: different conditions ----
nN, nH = 5/VS, 5/VN; mN, mH = nN*28, nH*2
L.append(XQ('188-A',
  ('سُحب غازان من أسطوانتين في مختبر وخُلطا، ثم تُرك الخليط حتى صارت درجة حرارته واحدة. يبيّن الجدول بيانات القياس.',
   'Two gases were drawn from two cylinders in a laboratory and mixed, then left until a common temperature set in. The table shows the measured data.'),
  ('ما النسبة المئوية بالحجم وبالكتلة للنيتروجين في الخليط؟', 'What is the percentage by volume and by mass of nitrogen in the mixture?'),
  P(f'{g(nN/(nN + nH)*100)}% V/V', f'{g(mN/(mN + mH)*100)}% w/w'),
  [(P('50.0% V/V', '93.3% w/w'), 'افتُرض أن الحجمين المتساويين فيهما كميتا مادة متساويتان مع اختلاف الظروف.'),
   (P(f'{g(nH/(nN + nH)*100)}% V/V', f'{g((5/VN*28)/(5/VN*28 + 5/VS*2)*100)}% w/w'), 'بُدّل الحجمان المولاريان (22.41 للقياسية و24.5 للعادية).'),
   (P(f'{g(nN/(nN + nH)*100)}% V/V', f'{g(mH/(mN + mH)*100)}% w/w'), 'هذه النسبة بالكتلة للهيدروجين.')],
  [f'الظروف مختلفة، فنحسب كمية المادة: $n(\\text{{N}}_2) = 5.0/24.5 = {g(nN)}$، و$n(\\text{{H}}_2) = 5.0/22.41 = {g(nH)}\\ \\text{{mol}}$.',
   f'$x(\\text{{N}}_2) = {g(nN)}/{g(nN + nH)} = {g(nN/(nN + nH)*100)}\\%$ (وهي النسبة بالحجم في الخليط).',
   f'الكتلتان ${g(mN)}\\ \\text{{g}}$ و${g(mH)}\\ \\text{{g}}$، فـ $w(\\text{{N}}_2) = {g(mN/(mN + mH)*100)}\\%$.'],
  stimulus={'headers': ['الغاز · Gas', 'الحجم · Volume', 'الظروف · State'], 'rows': [['N₂', '5.0 dm³', 'قياسية 25 °C (24.5 dm³/mol) · standard'], ['H₂', '5.0 dm³', 'عادية 0 °C (22.41 dm³/mol) · normal']]}, order='asc'))

# ---- 189A: M̄ = 10, with figure ----
xN = 8/26; wN = xN*28/10*100
curve_png('../../../public/qimg/nasmo/2-01-avg-molar-mass-n2-h2.png', [('', [(0, 2), (25, 8.5), (50, 15), (75, 21.5), (100, 28)], '#1f6fb2')], (0, 100), (0, 30), 10, 2, 'N₂ in mixture (% V/V)', 'Average molar mass (g/mol)')
L.append(XQ('189-A',
  ('في تجربة لقياس الكتلة المولية لخليط من النيتروجين والهيدروجين وُجد أن كتلته المولية المتوسطة 10.0 g/mol. يبيّن الشكل العلاقة بين نسبة النيتروجين بالحجم والكتلة المولية المتوسطة لهذا الخليط.',
   'In an experiment the average molar mass of a nitrogen–hydrogen mixture was found to be 10.0 g/mol. The figure shows how the average molar mass of this mixture depends on the volume percentage of nitrogen.'),
  ('ما النسبة المئوية بالحجم وبالكتلة للنيتروجين في الخليط؟', 'What is the percentage by volume and by mass of nitrogen in the mixture?'),
  P(f'{g(xN*100)}% V/V', f'{g(wN)}% w/w'),
  [(P(f'{g(xN*100)}% V/V', '93.3% w/w'), 'حُسبت النسبة بالكتلة من الكتلتين الموليتين وحدهما (28/30) دون نسب الغازين.'),
   (P(f'{g(100 - xN*100)}% V/V', f'{g((1 - xN)*2/10*100)}% w/w'), 'هذه نسبتا الهيدروجين.'),
   (P(f'{g(xN*100)}% V/V', f'{g(xN*100)}% w/w'), 'عوملت النسبة بالحجم كأنها بالكتلة.')],
  ['المنحنى خط مستقيم من 2 (هيدروجين نقي) إلى 28 (نيتروجين نقي): $\\bar{M} = 28x + 2(1 - x)$.',
   f'$28x + 2(1 - x) = 10.0$ فـ $26x = 8.0$ و$x = {g(xN)}$ أي ${g(xN*100)}\\%$ بالحجم (يطابق قراءة الشكل عند 10).',
   f'في 1 mol: النيتروجين ${g(xN*28)}\\ \\text{{g}}$ من $10.0\\ \\text{{g}}$، فـ $w = {g(wN)}\\%$.'],
  images=[{'src': 'qimg/nasmo/2-01-avg-molar-mass-n2-h2.png', 'alt': 'خط مستقيم يبيّن الكتلة المولية المتوسطة لخليط N₂ وH₂ (من 2 g/mol عند 0% نيتروجين إلى 28 g/mol عند 100%) مقابل نسبة النيتروجين بالحجم'}], order='asc'))

# ---- 189B + 191B: CO/CO₂ ----
L.append(XQ('189-B',
  ('حلّل مهندس بيئي غاز العادم الخارج من فرن صناعي بعد إزالة بخار الماء والنيتروجين منه، فوجد أنه خليط من أول أكسيد الكربون وثاني أكسيد الكربون كتلته المولية المتوسطة 40.0 g/mol.',
   'An environmental engineer analysed the flue gas of an industrial furnace after removing water vapour and nitrogen and found a CO–CO₂ mixture with an average molar mass of 40.0 g/mol.'),
  ('ما النسبة المئوية بالحجم وبالكتلة لأول أكسيد الكربون؟', 'What is the percentage by volume and by mass of carbon monoxide?'),
  P('25.0% V/V', '17.5% w/w'),
  [(P('75.0% V/V', '82.5% w/w'), 'هاتان نسبتا CO₂.'), (P('25.0% V/V', '25.0% w/w'), 'عوملت النسبة بالحجم كأنها بالكتلة.'), (P('50.0% V/V', '38.9% w/w'), 'افتُرض تساوي الغازين لأن 40 قريبة من المتوسط.')],
  ['$28x + 44(1 - x) = 40.0$ فـ $16x = 4.0$ و$x(\\text{CO}) = 0.250$ أي $25.0\\%$ بالحجم.', 'في 1 mol: CO $0.25\\times28 = 7.0\\ \\text{g}$ من $40.0\\ \\text{g}$، فـ $w = 17.5\\%$.'], order='asc'))
L.append(XQ('191-B',
  ('في محطة لإنتاج الغاز المصنّع قيست الكثافة النسبية لخليط من أول أكسيد الكربون وثاني أكسيد الكربون بالنسبة إلى الهواء (كتلته المولية المتوسطة 29 g/mol) فكانت 1.1034.',
   'In a producer-gas plant the relative density of a CO–CO₂ mixture referred to air (average molar mass 29 g/mol) was measured as 1.1034.'),
  ('ما النسبة المئوية بالكتلة لأول أكسيد الكربون في الخليط؟', 'What is the percentage by mass of carbon monoxide in the mixture?'),
  '65.6%', [('75.0%', 'هذه النسبة بالحجم لا بالكتلة.'), ('34.4%', 'هذه النسبة بالكتلة لـ CO₂.'), ('46.7%', 'استُعملت الكتلة المولية للهواء 32 بدل 29 ($\\bar{M} = 35.3$).')],
  ['$\\bar{M} = 1.1034\\times29 = 32.0\\ \\text{g/mol}$.', '$28x + 44(1 - x) = 32.0$ فـ $x(\\text{CO}) = 0.750$.', 'في 1 mol: $0.75\\times28 = 21.0\\ \\text{g}$ من $32.0\\ \\text{g}$، فـ $w(\\text{CO}) = 65.6\\%$.'], order='asc'))

# ---- 190A: hythane ----
n = 76.56/VS; a = (15 - 2*n)/14
L.append(XQ('190-A',
  ('يُدرس خلط الهيدروجين بالغاز الطبيعي (الميثان) لخفض انبعاثات الكربون. عينة من هذا الخليط كتلتها 15.0 g وحجمها 76.56 dm³ في الظروف القياسية.',
   'Blending hydrogen into natural gas (methane) is studied to reduce carbon emissions. A sample of such a methane–hydrogen mixture has a mass of 15.0 g and a volume of 76.56 dm³ in standard state.'),
  ('ما النسبة المئوية بالحجم وبالكتلة للميثان في العينة؟', 'What is the percentage by volume and by mass of methane in the sample?'),
  P(f'{g(a/n*100)}% V/V', f'{g(a*16/15*100)}% w/w'),
  [(P(f'{g(100 - a/n*100)}% V/V', f'{g(100 - a*16/15*100)}% w/w'), 'هاتان نسبتا الهيدروجين.'), (P(f'{g(a/n*100)}% V/V', f'{g(a/n*100)}% w/w'), 'عوملت النسبة بالحجم كأنها بالكتلة.'),
   (P(f'{g((15 - 2*76.56/VN)/14/(76.56/VN)*100)}% V/V', f'{g((15 - 2*76.56/VN)/14*16/15*100)}% w/w'), 'استُعمل الحجم المولاري للظروف العادية (22.41).')],
  [f'$n_\\text{{كلية}} = 76.56/24.5 = {g(n, 4)}\\ \\text{{mol}}$.', f'إذا كان الميثان $a$ mol: $16a + 2({g(n, 4)} - a) = 15.0$ فـ $14a = {g(15 - 2*n, 3)}$ و$a = {g(a)}\\ \\text{{mol}}$.',
   f'$x(\\text{{CH}}_4) = {g(a)}/{g(n, 4)} = {g(a/n*100)}\\%$، وكتلته ${g(a*16)}\\ \\text{{g}}$ أي ${g(a*16/15*100)}\\%$ من الكتلة.'], order='asc'))

# ---- 191A: LPG ----
L.append(XQ('191-A',
  ('أسطوانة غاز طبخ منزلي (غاز البترول المسال) تحتوي خليطًا من البروبان C₃H₈ والبيوتان C₄H₁₀. قاس طالب في مختبر المدرسة الكثافة النسبية لبخار الخليط بالنسبة إلى الهيدروجين فكانت 23.75، كما سجّل ضغط الأسطوانة 7.5 bar ودرجة حرارة المختبر 25 °C.',
   'A household cooking-gas cylinder (LPG) contains a propane (C₃H₈)–butane (C₄H₁₀) mixture. A student measured the relative density of its vapour referred to hydrogen as 23.75, and also recorded the cylinder pressure (7.5 bar) and the lab temperature (25 °C).'),
  ('ما النسبة المئوية بالحجم وبالكتلة للبروبان في البخار؟', 'What is the percentage by volume and by mass of propane in the vapour?'),
  P('75.0% V/V', '69.5% w/w'),
  [(P('25.0% V/V', '30.5% w/w'), 'هاتان نسبتا البيوتان.'), (P('75.0% V/V', '75.0% w/w'), 'عوملت النسبة بالحجم كأنها بالكتلة.'), (P('49.6% V/V', '42.8% w/w'), 'ضُربت الكثافة النسبية في 1 (كتلة ذرة H) بدل 2 ($\\bar{M} = 23.75$).')],
  ['$\\bar{M} = 23.75\\times2 = 47.5\\ \\text{g/mol}$ (الضغط ودرجة الحرارة معطيات زائدة).', '$44x + 58(1 - x) = 47.5$ فـ $14x = 10.5$ و$x(\\text{C}_3\\text{H}_8) = 0.750$.', 'في 1 mol: البروبان $33.0\\ \\text{g}$ من $47.5\\ \\text{g}$، فـ $w = 69.5\\%$.'], order='asc'))

# ---- 192A: ammonia reactor outlet ----
a = (17 - 0.540*VS)/34; Mb = 0.540*VS
L.append(XQ('192-A',
  ('خليط الغازات الخارج من مفاعل الأمونيا يحتوي النيتروجين والهيدروجين والأمونيا، وكثافته في الظروف القياسية (25 °C، 24.5 dm³/mol) 0.540 g/dm³، وفيه من الهيدروجين ثلاثة أضعاف ما فيه من النيتروجين (بكمية المادة).',
   'The gas leaving an ammonia reactor contains nitrogen, hydrogen and ammonia; its density in standard state (25 °C, 24.5 dm³/mol) is 0.540 g/dm³, and it contains three times as much hydrogen as nitrogen (by amount).'),
  ('ما النسبة المئوية بالحجم لكل من N₂ وH₂ وNH₃؟', 'What is the V/V% of N₂, H₂ and NH₃?'),
  f'N₂ {g(a*100)}% · H₂ {g(3*a*100)}% · NH₃ {g((1 - 4*a)*100)}%',
  [(f'N₂ {g((17 - 0.540*VN)/34*100)}% · H₂ {g(3*(17 - 0.540*VN)/34*100)}% · NH₃ {g((1 - 4*(17 - 0.540*VN)/34)*100)}%', 'استُعمل الحجم المولاري للظروف العادية (22.41).'),
   (f'N₂ {g(3*a*100)}% · H₂ {g(a*100)}% · NH₃ {g((1 - 4*a)*100)}%', 'بُدّلت نسبتا النيتروجين والهيدروجين.'),
   ('N₂ 25.0% · H₂ 75.0% · NH₃ 0%', 'أُهملت الأمونيا وطُبّقت النسبة 1 : 3 وحدها.')],
  [f'$\\bar{{M}} = \\rho V_m = 0.540\\times24.5 = {g(Mb)}\\ \\text{{g/mol}}$.', 'نفرض $x(\\text{N}_2) = a$، $x(\\text{H}_2) = 3a$، $x(\\text{NH}_3) = 1 - 4a$.',
   f'$28a + 2(3a) + 17(1 - 4a) = {g(Mb)}$ فـ $34a = {g(17 - Mb)}$ و$a = {g(a)}$: N₂ ${g(a*100)}\\%$، H₂ ${g(3*a*100)}\\%$، NH₃ ${g((1 - 4*a)*100)}\\%$.']))

# ---- 192B: town gas ----
Mb = 0.4039*29; a = (28 - Mb)/38
L.append(XQ('192-B',
  ('غاز وقود صناعي يتكون من الميثان والهيدروجين وأول أكسيد الكربون، وكثافته النسبية بالنسبة إلى الهواء (29 g/mol) هي 0.4039، وكمية الميثان فيه تساوي كمية الهيدروجين.',
   'An industrial fuel gas consists of methane, hydrogen and carbon monoxide; its relative density referred to air (29 g/mol) is 0.4039, and it contains equal amounts of methane and hydrogen.'),
  ('ما النسبة المئوية بالحجم وبالكتلة لأول أكسيد الكربون؟', 'What is the V/V% and w/w% of carbon monoxide?'),
  P(f'{g((1 - 2*a)*100)}% V/V', f'{g((1 - 2*a)*28/Mb*100)}% w/w'),
  [(P(f'{g(a*100)}% V/V', f'{g(a*16/Mb*100)}% w/w'), 'هاتان نسبتا الميثان.'), (P(f'{g((1 - 2*a)*100)}% V/V', f'{g((1 - 2*a)*100)}% w/w'), 'عوملت النسبة بالحجم كأنها بالكتلة.'), (P('33.3% V/V', '79.7% w/w'), 'افتُرض أن الغازات الثلاثة متساوية.')],
  [f'$\\bar{{M}} = 0.4039\\times29 = {g(Mb)}\\ \\text{{g/mol}}$.', f'$16a + 2a + 28(1 - 2a) = {g(Mb)}$ فـ $38a = {g(28 - Mb)}$ و$a = {g(a)}$.', f'$x(\\text{{CO}}) = 1 - 2a = {g(1 - 2*a)}$، وكتلته في 1 mol ${g((1 - 2*a)*28)}\\ \\text{{g}}$ من ${g(Mb)}$: $w = {g((1 - 2*a)*28/Mb*100)}\\%$.'], order='asc'))

# ---- 193A: noble gases ----
L.append(XQ('193-A',
  ('مصباح إضاءة خاص يُملأ بخليط من غازين نبيلين يقع أحدهما تحت الآخر مباشرة في الجدول الدوري، والكثافة النسبية للخليط بالنسبة إلى الهواء (29 g/mol) هي 1.103. يبيّن الجدول الكتل المولية للغازات النبيلة.',
   'A special lamp is filled with a mixture of two noble gases situated directly below one another in the periodic table; the relative density of the mixture referred to air (29 g/mol) is 1.103. The table gives the molar masses of the noble gases.'),
  ('ما الغازان، وما النسبة المئوية بالكتلة للأثقل منهما؟', 'Which two gases are they, and what is the w/w% of the heavier one?'),
  'Ne و Ar · Ar 75.0% w/w',
  [('Ne و Ar · Ar 60.0% w/w', '60% هي النسبة بالحجم لا بالكتلة.'), ('Ar و Kr · Kr 75.0% w/w', 'متوسط Ar وKr لا يقل عن 40، والمطلوب 32.'), ('He و Ne · Ne 75.0% w/w', 'متوسط He وNe لا يزيد على 20.')],
  ['$\\bar{M} = 1.103\\times29 = 32.0\\ \\text{g/mol}$، وهي بين Ne (20) وAr (40) المتتاليين في المجموعة.', '$20(1 - x) + 40x = 32.0$ فـ $x(\\text{Ar}) = 0.600$.', 'في 1 mol: الأرغون $24.0\\ \\text{g}$ من $32.0\\ \\text{g}$، فـ $w = 75.0\\%$.'],
  stimulus={'headers': ['He', 'Ne', 'Ar', 'Kr', 'Xe'], 'rows': [['4', '20', '40', '84', '131']]}, kind='استنتاج'))

# ---- 193C: H₂S + noble gas ----
Mb = 0.245*VS; x = (Mb - 4)/30
L.append(XQ('193-C',
  ('في مختبر لتحليل غازات الآبار، كتلة 1.000 dm³ من خليط كبريتيد الهيدروجين وغاز نبيل في الظروف القياسية 0.2450 g.',
   'In a well-gas analysis laboratory, 1.000 dm³ of a mixture of dihydrogen sulfide and a noble gas in standard state has a mass of 0.2450 g.'),
  ('ما الغاز النبيل، وما النسبة المئوية بالحجم لكبريتيد الهيدروجين؟', 'Which noble gas is it, and what is the V/V% of dihydrogen sulfide?'),
  f'He · H₂S {g(x*100)}%',
  [('He · H₂S 93.3%', 'هذه نسبة الهيليوم.'), ('Ne · H₂S 6.67%', 'Ne (20) أثقل من المتوسط 6.00، فلا يمكن أن يكون الخليط.'), (f'He · H₂S {g((0.245*VN - 4)/30*100)}%', 'استُعمل الحجم المولاري للظروف العادية.')],
  [f'$\\bar{{M}} = 0.2450\\times24.5 = {g(Mb)}\\ \\text{{g/mol}}$؛ وH₂S كتلته 34، فالغاز الآخر أخف من 6.00: الهيليوم (4).', f'$4(1 - x) + 34x = {g(Mb)}$ فـ $30x = 2.00$ و$x = {g(x)}$ أي ${g(x*100)}\\%$.'], kind='استنتاج'))

# ---- 194A: olefins ----
L.append(XQ('194-A',
  ('عينة من غاز ناتج عن تكسير نفطي تحتوي ألكينين متتاليين في السلسلة المتجانسة، حجمها 61.25 dm³ في الظروف القياسية وكتلتها 112.0 g.',
   'A sample of cracking gas contains two olefins following one another in the homologous series; its volume is 61.25 dm³ in standard state and its mass 112.0 g.'),
  ('ما الألكينان، وما النسبة المئوية بالحجم للأخف منهما؟', 'Which olefins are they, and what is the V/V% of the lighter one?'),
  'C₃H₆ و C₄H₈ · C₃H₆ 80.0%',
  [('C₃H₆ و C₄H₈ · C₃H₆ 20.0%', 'هذه نسبة البيوتين.'), ('C₂H₄ و C₃H₆ · C₂H₄ 20.0%', 'أكبر كتلة في هذا الزوج 42، والمتوسط 44.8.'), ('C₄H₈ و C₅H₁₀ · C₄H₈ 80.0%', 'أصغر كتلة في هذا الزوج 56، والمتوسط 44.8.')],
  ['$n = 61.25/24.5 = 2.50\\ \\text{mol}$، و$\\bar{M} = 112.0/2.50 = 44.8\\ \\text{g/mol}$.', 'الألكينات $\\text{C}_n\\text{H}_{2n}$ بكتل 28، 42، 56…، و44.8 بين 42 (C₃H₆) و56 (C₄H₈).', '$42(1 - x) + 56x = 44.8$ فـ $x(\\text{C}_4\\text{H}_8) = 0.200$، فالبروبين $80.0\\%$.'], kind='استنتاج'))

# ---- 194B: alkanes n, n+2 ----
x7 = (87 - 72)/28
L.append(XQ('194-B',
  ('في مختبر لتحليل الوقود، الكثافة النسبية لبخار خليط من ألكانين مفتوحي السلسلة عدد ذرات الكربون فيهما n وn+2 بالنسبة إلى الهواء (29 g/mol) هي 3.000.',
   'In a fuel-analysis laboratory, the relative density referred to air (29 g/mol) of the vapour of a mixture of two saturated open-chain hydrocarbons with n and n+2 carbon atoms is 3.000.'),
  ('ما الألكانان، وما النسبة المئوية بالحجم للأثقل منهما؟', 'Which compounds are they, and what is the V/V% of the heavier one?'),
  f'C₅H₁₂ وC₇H₁₆ (C₇H₁₆ {g(x7*100)}%) أو C₆H₁₄ وC₈H₁₈ (C₈H₁₈ 3.57%)',
  [(f'C₅H₁₂ وC₇H₁₆ فقط (C₇H₁₆ {g(x7*100)}%)', 'الزوج C₆H₁₄/C₈H₁₈ (86 و114) يحيط بالمتوسط 87 أيضًا ويعطي 3.57%.'),
   ('C₆H₁₄ وC₈H₁₈ فقط (C₈H₁₈ 3.57%)', 'الزوج C₅H₁₂/C₇H₁₆ (72 و100) حل صحيح أيضًا.'),
   ('C₄H₁₀ وC₆H₁₄ (C₆H₁₄ 100%)', 'أكبر كتلة في هذا الزوج 86 أقل من 87، فلا يصح.')],
  ['$\\bar{M} = 3.000\\times29 = 87.0\\ \\text{g/mol}$؛ الألكانات $\\text{C}_n\\text{H}_{2n+2}$ كتلتها $14n + 2$.', 'يجب أن تقع 87 بين $14n + 2$ و$14n + 30$، فيصح $n = 5$ (72 و100) و$n = 6$ (86 و114).', f'$n = 5$: $72(1 - x) + 100x = 87$ فـ $x(\\text{{C}}_7\\text{{H}}_{{16}}) = {g(x7*100)}\\%$؛ $n = 6$: $86(1 - x) + 114x = 87$ فـ $x(\\text{{C}}_8\\text{{H}}_{{18}}) = 3.57\\%$. فالمسألة لها حلان.'], kind='استنتاج'))
write('../questions/2-1.json', 'تركيب مخاليط الغازات', L)
