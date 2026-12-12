# الجزء 2، الدرس 7: مخاليط الغازات العضوية 2 — الهدرجة والإضافة (236–244) بأسلوب السؤال المطوَّر
# تُركت 242-B (خليط بروبان–بيوتان–هيدروجين لا مكوّن غير مشبع فيه) و243-A (معطيات الكثافة لا حل لها).
from qlib import *
from figlib import flow_png
VS, VN = 24.5, 22.41
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'
PT = 'في الهدرجة بالبلاتين يقل حجم الغاز بمقدار حجم H₂ المستهلك (C₂H₄ + H₂ → C₂H₆: حجمان ← حجم)، والكتلة محفوظة فـ $\\bar{M}_1 V_1 = \\bar{M}_2 V_2$.'
TWO = 'للمسألة حلّان: الفائض قد يكون الهيدروجين أو المركّب غير المشبع.'

# ---- 236 (A، B، C) ----
L.append(XQ('236',
  ('في مختبر لمراقبة جودة الغازات الصناعية تُعيَّن نسبة المركّبات غير المشبعة بحجم الهيدروجين اللازم لإشباعها (الحجوم في الظروف نفسها): (1) 10.0 cm³ من خليط الإيثان والإيثين تحتاج 3.0 cm³ من H₂، (2) 10.0 cm³ من خليط البروبان والبروبين تضيف 4.0 cm³ من H₂، (3) خليط الإيثان والإيثاين يحتاج حجمًا من H₂ يساوي حجمه.',
   'In an industrial-gas quality laboratory the unsaturated content is found from the hydrogen needed for saturation (volumes in the same state): (1) 10.0 cm³ of ethane–ethene needs 3.0 cm³ H₂; (2) 10.0 cm³ of propane–propene adds 4.0 cm³ H₂; (3) an ethane–ethyne mixture needs a volume of H₂ equal to its own.'),
  ('ما نسبة المركّب غير المشبع في كل خليط؟', 'What is the percentage of the unsaturated compound in each mixture?'),
  P('(1) C₂H₄ 30.0%', '(2) C₃H₆ 40.0%', '(3) C₂H₂ 50.0%'),
  [(P('(1) C₂H₄ 30.0%', '(2) C₃H₆ 40.0%', '(3) C₂H₂ 100%'), 'أُخذ الإيثاين يضيف جزيء H₂ واحدًا (والصحيح اثنان: C₂H₂ + 2 H₂ → C₂H₆).'),
   (P('(1) C₂H₄ 70.0%', '(2) C₃H₆ 60.0%', '(3) C₂H₂ 50.0%'), 'حُسبت نسبة المركّب المشبع بدل غير المشبع.'),
   (P('(1) C₂H₄ 15.0%', '(2) C₃H₆ 20.0%', '(3) C₂H₂ 25.0%'), 'افتُرض أن كل جزيء غير مشبع يضيف جزيئين من H₂ في الحالات كلها.')],
  ['الألكان لا يتفاعل مع H₂؛ الألكين يضيف H₂ واحدًا، والألكاين اثنين.',
   '(1) $V(\\text{C}_2\\text{H}_4) = 3.0$ ⇒ 30.0%؛ (2) $V(\\text{C}_3\\text{H}_6) = 4.0$ ⇒ 40.0%.',
   '(3) $2y = 1$ لكل حجم من الخليط ⇒ $y(\\text{C}_2\\text{H}_2) = 0.50$.'],
  diff='متوسط', level='تطبيق'))

# ---- 237 (A+B): ديينات ----
L.append(XQ('237',
  ('في مصنع للمطاط الصناعي يُحلَّل غازان: (1) 10.0 cm³ من خليط الإيثين والبيوتاديين (C₄H₆) تحتاج 12.0 cm³ من H₂ للإشباع، (2) 15.0 cm³ من خليط البيوتين والبيوتاديين تضيف 16.0 cm³ من الكلور (الحجوم في الظروف نفسها).',
   'In a synthetic-rubber plant two gases are analysed: (1) 10.0 cm³ of an ethene–butadiene (C₄H₆) mixture needs 12.0 cm³ H₂ for saturation; (2) 15.0 cm³ of a butene–butadiene mixture adds 16.0 cm³ chlorine (volumes in the same state).'),
  ('ما نسبة البيوتاديين في كل خليط؟', 'What is the percentage of butadiene in each mixture?'),
  P('(1) 20.0%', f'(2) {g(100/15)}%'),
  [(P('(1) 80.0%', f'(2) {g(1400/15)}%'), 'حُسبت نسبة المكوّن الآخر (الإيثين أو البيوتين).'),
   (P('(1) 100%', '(2) 100%'), 'أُخذ البيوتاديين يضيف جزيئًا واحدًا (وفيه رابطتان ثنائيتان).'),
   (P('(1) 60.0%', f'(2) {g(800/15)}%'), 'قُسم حجم H₂ (أو Cl₂) على 2 دون طرح نصيب المكوّن الآخر.')],
  ['الإيثين والبيوتين فيهما رابطة ثنائية واحدة؛ البيوتاديين CH₂=CH–CH=CH₂ فيه رابطتان فيضيف جزيئين.',
   '(1) $e + b = 10.0$ و$e + 2b = 12.0$ ⇒ $b = 2.0$ أي 20.0%.',
   f'(2) $x + y = 15.0$ و$x + 2y = 16.0$ ⇒ $y = 1.0$ أي ${g(100/15)}\\%$.'],
  diff='متوسط', order='asc'))

# ---- 238 (A+B) ----
L.append(XQ('238',
  ('أُضيف محفّز بلاتين إلى خليطين: (1) خليط إيثين وهيدروجين فنقص حجمه إلى النصف (التفاعل تام)، (2) 20.0 cm³ من خليط البروبين والهيدروجين فصار حجمه 12.0 cm³ (الحجوم في الظروف نفسها).',
   'Platinum catalyst was added to two mixtures: (1) an ethene–hydrogen mixture, whose volume fell to half (complete reaction); (2) 20.0 cm³ of a propene–hydrogen mixture, whose volume became 12.0 cm³ (volumes in the same state).'),
  ('ما نسبة الألكين في كل خليط؟', 'What is the percentage of the alkene in each mixture?'),
  P('(1) 50.0%', '(2) 40.0% أو · or 60.0%'),
  [(P('(1) 50.0%', '(2) 40.0%'), 'أُهمل الحل الذي يكون فيه البروبين فائضًا.'),
   (P('(1) 33.3%', '(2) 26.7% أو · or 73.3%'), 'عومل التفاعل كأن الحجم ينقص بمقدار حجمي المتفاعلين معًا.'),
   (P('(1) 50.0%', '(2) 60.0%'), 'أُهمل الحل الذي يكون فيه الهيدروجين فائضًا.')],
  [PT,
   '(1) النقص 0.50 = الإيثين المتفاعل = H₂ المتفاعل، ولا يبقى منهما شيء ⇒ 50.0% لكل منهما.',
   '(2) النقص $20.0 - 12.0 = 8.0$ ⇒ تفاعل 8.0 من البروبين و8.0 من H₂، والباقي 4.0 فائض من أحدهما ⇒ البروبين 8.0 (40.0%) أو 12.0 (60.0%).', TWO],
  kind='استنتاج'))

# ---- 239-A (شكل) ----
FIG = '2-07-hydrogenation-pt.png'
flow_png(IMGDIR + FIG, [['Start', 'C₂H₆ + C₂H₄ + H₂', 'V = 100%'], ['Pt catalyst', 'complete reaction'], ['After', 'V = 80.0%', 'd(O₂) = 0.7188']], ['', ''], H=440)
E = 16.8/28; h = 0.8 - E
L.append(XQ('239-A',
  ('في مصفاة يُنقّى تيار من الإيثان والإيثين والهيدروجين بمروره على محفّز بلاتين. يبيّن الشكل نتيجة القياس (الحجوم في الظروف نفسها).',
   'In a refinery a stream of ethane, ethene and hydrogen is purified by passing over a platinum catalyst. The figure shows the measured result (volumes in the same state).'),
  ('ما التركيب الحجمي للتيار الأصلي؟', 'What is the percentage by volume composition of the original stream?'),
  P(f'C₂H₆ {pc(E - 0.2)}', 'C₂H₄ 20.0%', f'H₂ {pc(h + 0.2)}'),
  [(P(f'C₂H₆ {pc(E)}', 'C₂H₄ 20.0%', f'H₂ {pc(h)}'), 'هذا تركيب الغاز بعد التفاعل (نُسي أن 0.20 من الإيثان تكوّن من الإيثين).'),
   (P(f'C₂H₆ {pc((0.7188*32 - 2)/28 - 0.2)}', 'C₂H₄ 20.0%', f'H₂ {pc(1 - (0.7188*32 - 2)/28)}'), 'افتُرض أن الكتلة المولية لا تتغير بالتفاعل، فطُبّقت 23.0 g/mol على الخليط الأصلي.'),
   (P(f'C₂H₆ {pc(E - 0.2)}', f'C₂H₄ {pc(h + 0.2)}', 'H₂ 20.0%'), 'بُدّل الإيثين والهيدروجين.')],
  [PT,
   'النقص 0.20 ⇒ تفاعل 0.20 من C₂H₄ و0.20 من H₂ وتكوّن 0.20 من C₂H₆.',
   f'الغاز الباقي 0.80 و$\\bar{{M}}_2 = 0.7188\\times32 = 23.0$: لو بقي C₂H₄ لزاد $\\bar{{M}}$ على 28، فالباقي C₂H₆ وH₂: $30E + 2(0.80 - E) = 0.80\\times23.0$ ⇒ $E = {g(E)}$.',
   f'الأصلي: C₂H₆ $= {g(E)} - 0.20 = {g(E - 0.2)}$، C₂H₄ $= 0.20$، H₂ $= {g(h)} + 0.20 = {g(h + 0.2)}$.'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'مخطط: خليط من C₂H₆ وC₂H₄ وH₂ حجمه 100% يمر على محفّز بلاتين فيتفاعل تفاعلًا تامًا، وبعده يصبح الحجم 80.0% والكثافة النسبية للغاز إلى الأكسجين 0.7188'}],
  order='asc'))

# ---- 239-B ----
L.append(XQ('239-B',
  ('مُرّر خليط آخر من الإيثان والإيثين والهيدروجين على محفّز بلاتين، فصار حجمه 90% من الأصلي (في الظروف نفسها)، والكثافة النسبية للغاز الناتج إلى الأكسجين 0.9375.',
   'Another ethane–ethene–hydrogen mixture was passed over platinum catalyst; its volume became 90% of the original (same state), and the relative density of the gas formed referred to oxygen is 0.9375.'),
  ('ما التركيب الحجمي للخليط الأصلي، وماذا يدل عليه الغاز الناتج؟', 'What is the percentage by volume composition of the original mixture, and what does the product gas indicate?'),
  P('C₂H₆ 80.0%', 'C₂H₄ 10.0%', 'H₂ 10.0%', 'الناتج إيثان نقي · pure ethane'),
  [(P('C₂H₆ 90.0%', 'C₂H₄ 10.0%', 'H₂ 0%', 'الناتج إيثان نقي · pure ethane'), 'هذا الغاز بعد التفاعل لا الخليط الأصلي، وفيه طُرح الهيدروجين المتفاعل من الإيثان.'),
   (P('C₂H₆ 80.0%', 'C₂H₄ 10.0%', 'H₂ 10.0%', 'فيه H₂ فائض · contains excess H₂'), 'الكتلة المولية 30.0 g/mol تساوي كتلة الإيثان تمامًا، فلا فائض.'),
   (P('C₂H₆ 70.0%', 'C₂H₄ 10.0%', 'H₂ 20.0%', 'الناتج إيثان نقي · pure ethane'), 'افتُرض أن النقص 10% هو مجموع الإيثين والهيدروجين المتفاعلين.')],
  [PT,
   '$\\bar{M}_2 = 0.9375\\times32 = 30.0\\ \\text{g/mol}$ = كتلة C₂H₆، فالغاز الناتج إيثان نقي (التفاعل حسابي تمامًا).',
   'النقص 0.10 ⇒ C₂H₄ $= 0.10$ وH₂ $= 0.10$، والإيثان الأصلي $0.90 - 0.10 = 0.80$.'],
  kind='استنتاج'))

# ---- 240-A ----
M1 = 11.6*2; M2 = M1/0.8; E = (M2*0.8 - 26*0.8)/4; y = 0.8 - E
L.append(XQ('240-A',
  ('خليط من الإيثان والإيثاين والهيدروجين كثافته النسبية إلى الهيدروجين 11.6، مُرّر على محفّز بلاتين فصار حجمه 80% من الأصلي (في الظروف نفسها)، ولم يبقَ فيه هيدروجين.',
   'A mixture of ethane, ethyne and hydrogen with a relative density referred to hydrogen of 11.6 was passed over platinum catalyst; its volume became 80% of the original (same state) and no hydrogen remained.'),
  ('ما تركيب الخليط الأصلي، وما الكتلة المولية المتوسطة للخليط الناتج؟', 'What is the composition of the original mixture, and the average molar mass of the mixture formed?'),
  P(f'C₂H₆ {pc(E - 0.1)}', f'C₂H₂ {pc(y + 0.1)}', 'H₂ 20.0%', f'{g(M2)} g/mol'),
  [(P(f'C₂H₆ {pc(E - 0.1)}', f'C₂H₂ {pc(y + 0.1)}', 'H₂ 20.0%', f'{g(M1)} g/mol'), 'افتُرض أن الكتلة المولية المتوسطة لا تتغير، مع أن عدد المولات نقص والكتلة محفوظة.'),
   (P('C₂H₆ 40.0%', 'C₂H₂ 40.0%', 'H₂ 20.0%', f'{g(M2)} g/mol'), 'أُخذ الإيثاين يضيف جزيء H₂ واحدًا، فعُدّ الإيثاين المتفاعل 0.20 بدل 0.10.'),
   (P(f'C₂H₆ {pc(E)}', f'C₂H₂ {pc(y)}', 'H₂ 0%', f'{g(M2)} g/mol'), 'هذا تركيب الغاز الناتج لا الأصلي.')],
  [PT + ' والإيثاين يضيف 2 H₂ (C₂H₂ + 2 H₂ → C₂H₆).',
   f'$\\bar{{M}}_1 = 11.6\\times2 = {g(M1)}$، و$\\bar{{M}}_2 = {g(M1)}/0.80 = {g(M2)}\\ \\text{{g/mol}}$.',
   'النقص 0.20 = H₂ المستهلك (لم يبقَ H₂) ⇒ H₂ $= 0.20$ والإيثاين المتفاعل $0.10$.',
   f'الناتج 0.80 من C₂H₆ وC₂H₂ الفائض: $30E + 26(0.80 - E) = 0.80\\times{g(M2)}$ ⇒ $E = {g(E)}$؛ الأصلي: C₂H₆ $= {g(E - 0.1)}$، C₂H₂ $= {g(y + 0.1)}$.'],
  order='asc'))

# ---- 240-B ----
M1 = 32.00/2.5; M2 = M1/0.8; E = (M2*0.8 - 2*0.8)/28; h = 0.8 - E
L.append(XQ('240-B',
  ('كتلة 61.25 dm³ من خليط الإيثان والإيثاين والهيدروجين 32.00 g في الظروف القياسية. أُضيف محفّز بلاتين فصار الحجم 80% من الأصلي (في الظروف نفسها).',
   '61.25 dm³ of an ethane–ethyne–hydrogen mixture has a mass of 32.00 g in standard state. Platinum catalyst was added and the volume became 80% of the original (same state).'),
  ('ما تركيب الخليط الأصلي، وما الكتلة المولية المتوسطة للخليط الناتج؟', 'What is the composition of the original mixture, and the average molar mass of the mixture formed?'),
  P(f'C₂H₆ {pc(E - 0.1)}', 'C₂H₂ 10.0%', f'H₂ {pc(h + 0.2)}', f'{g(M2)} g/mol'),
  [(P(f'C₂H₆ {pc(E/0.8)}', 'C₂H₂ 0%', f'H₂ {pc(h/0.8)}', f'{g(M2)} g/mol'), 'هذا تركيب الغاز الناتج لا الأصلي.'),
   (P(f'C₂H₆ {pc((M2*0.8 - 2*0.8)/28 - 0.2)}', 'C₂H₂ 20.0%', f'H₂ {pc(1 - ((M2*0.8 - 2*0.8)/28 - 0.2) - 0.2)}', f'{g(M2)} g/mol'), 'أُخذ الإيثاين يضيف جزيء H₂ واحدًا.'),
   (P(f'C₂H₆ {pc((32/(61.25/VN) - 1.6)/28 - 0.1)}', 'C₂H₂ 10.0%', f'H₂ {pc(1 - ((32/(61.25/VN) - 1.6)/28 - 0.1) - 0.1)}', f'{g(32/(61.25/VN)/0.8)} g/mol'), 'حُسبت كمية المادة بالحجم المولاري العادي 22.41 dm³/mol.')],
  [f'$n = 61.25/24.5 = 2.500\\ \\text{{mol}}$، فـ $\\bar{{M}}_1 = 32.00/2.500 = {g(M1)}$، و$\\bar{{M}}_2 = {g(M1)}/0.80 = {g(M2)}\\ \\text{{g/mol}}$.',
   'النقص 0.20 = H₂ المستهلك ⇒ C₂H₂ المتفاعل 0.10. لو بقي C₂H₂ لكان $\\bar{M}_2 > 26$، فالفائض H₂ والإيثاين تفاعل كله.',
   f'الناتج: $30E + 2(0.80 - E) = 0.80\\times{g(M2)}$ ⇒ $E = {g(E)}$ وH₂ $= {g(h)}$؛ الأصلي: C₂H₆ ${g(E - 0.1)}$، C₂H₂ 0.10، H₂ ${g(h + 0.2)}$.'],
  order='asc'))

# ---- 241-A ----
e = 8.4/28; hA = 0.6 - e; M1 = 0.8*23
L.append(XQ('241-A',
  ('مُرّر خليط من الإيثان والبروبين والهيدروجين على محفّز بلاتين، فصار حجمه 80% من الأصلي (في الظروف نفسها)، والكثافة النسبية للغاز الناتج إلى الهيدروجين 11.5.',
   'A mixture of ethane, propene and hydrogen was passed over platinum catalyst; its volume became 80% of the original (same state), and the relative density of the gas formed referred to hydrogen is 11.5.'),
  ('ما تركيب الخليط الأصلي، وما كتلته المولية المتوسطة؟', 'What is the composition of the original mixture and its average molar mass?'),
  P(f'C₂H₆ {pc(e)}', 'C₃H₆ 20.0%', f'H₂ {pc(hA + 0.2)}', f'{g(M1)} g/mol'),
  [(P(f'C₂H₆ {pc(e)}', 'C₃H₆ 20.0%', f'H₂ {pc(hA + 0.2)}', '23.0 g/mol'), 'افتُرض أن الكتلة المولية لا تتغير بالتفاعل.'),
   (P(f'C₂H₆ {pc(e)}', 'C₃H₆ 20.0%', f'H₂ {pc(hA)}', f'{g(M1)} g/mol'), 'نُسي أن 0.20 من H₂ تفاعل (هذا H₂ الباقي فقط) فلا يكتمل المجموع 100%.'),
   (P(f'C₂H₆ {pc(hA + 0.2)}', 'C₃H₆ 20.0%', f'H₂ {pc(e)}', f'{g(M1)} g/mol'), 'بُدّل الإيثان والهيدروجين.')],
  [PT,
   'النقص 0.20 ⇒ تفاعل 0.20 من C₃H₆ و0.20 من H₂ وتكوّن 0.20 من C₃H₈. (افتراض بقاء C₃H₆ يعطي إيثانًا سالبًا، فالفائض H₂.)',
   f'$\\bar{{M}}_2 = 23.0$: $30e + 44\\times0.20 + 2h = 0.80\\times23.0 = {g(M1)}$ مع $e + h = 0.60$ ⇒ $e = {g(e)}$ و$h = {g(hA)}$.',
   f'الأصلي: C₂H₆ ${pc(e)}$، C₃H₆ 20.0%، H₂ ${pc(hA + 0.2)}$؛ و$\\bar{{M}}_1 = 0.80\\times23.0 = {g(M1)}\\ \\text{{g/mol}}$.'],
  order='shuffle'))

# ---- 241-B ----
M2 = 1.51*VS; M1 = M2*15/25; e = (15*M2 - 440 - 2*5)/28; hB = 5 - e
L.append(XQ('241-B',
  ('أُضيف محفّز بلاتين إلى 25.0 cm³ من خليط الإيثان والبروبين والهيدروجين، فصار الحجم بعد التفاعل 15 cm³ (في الظروف الأصلية)، وكثافة الغاز الناتج 1.51 g/dm³ في الظروف القياسية.',
   'Platinum catalyst was added to 25.0 cm³ of an ethane–propene–hydrogen mixture; after reaction the volume was 15 cm³ (original state), and the density of the gas formed was 1.51 g/dm³ in standard state.'),
  ('ما تركيب الخليط الأصلي، وما كتلته المولية المتوسطة؟', 'What is the composition of the original mixture and its average molar mass?'),
  P(f'C₂H₆ {pc(e/25)}', 'C₃H₆ 40.0%', f'H₂ {pc((hB + 10)/25)}', f'{g(M1)} g/mol'),
  [(P(f'C₂H₆ {pc(e/25)}', 'C₃H₆ 40.0%', f'H₂ {pc((hB + 10)/25)}', f'{g(M2)} g/mol'), 'هذه الكتلة المولية للغاز الناتج لا الأصلي.'),
   (P(f'C₂H₆ {pc((15*1.51*VN - 450)/28/25)}', 'C₃H₆ 40.0%', f'H₂ {pc((15 - (15*1.51*VN - 450)/28)/25)}', f'{g(1.51*VN*0.6)} g/mol'), 'حُسبت الكتلة المولية بالحجم المولاري العادي 22.41 dm³/mol.'),
   (P(f'C₂H₆ {pc(e/15)}', f'C₃H₈ {pc(10/15)}', f'H₂ {pc(hB/15)}', f'{g(M2)} g/mol'), 'هذا تركيب الغاز الناتج.')],
  [PT,
   f'النقص $25.0 - 15 = 10$ ⇒ تفاعل 10 من C₃H₆ و10 من H₂ وتكوّن 10 من C₃H₈؛ و$\\bar{{M}}_2 = 1.51\\times24.5 = {g(M2)}\\ \\text{{g/mol}}$.',
   f'الناتج: $30e + 44\\times10 + 2h = 15\\times{g(M2)}$ مع $e + h = 5$ ⇒ $e = {g(e)}$ و$h = {g(hB)}\\ \\text{{cm}}^3$.',
   f'الأصلي: C₂H₆ ${g(e)}$ (${pc(e/25)}$)، C₃H₆ 10 (40.0%)، H₂ ${g(hB + 10)}$ (${pc((hB + 10)/25)}$)، و$\\bar{{M}}_1 = {g(M2)}\\times15/25 = {g(M1)}$.'],
  order='shuffle'))

# ---- 241-C: حلّان ----
M2 = 1.292*29; M1 = 0.75*M2; mrest = M1 - 30*0.25
b1 = (mrest - 2*0.5)/56; h1 = 0.5 - b1          # H₂ فائض
b2 = (mrest - 28*0.5)/30; e2 = 0.5 - b2          # C₂H₄ فائض
L.append(XQ('241-C',
  ('مُرّر خليط من الإيثين والبيوتان والهيدروجين على محفّز بلاتين، فصار حجمه ثلاثة أرباع الأصلي (في الظروف نفسها)، والكثافة النسبية للغاز الناتج إلى الهواء ($M_\\text{air} = 29$ g/mol) 1.292.',
   'An ethene–butane–hydrogen mixture was passed over platinum catalyst; its volume became three-quarters of the original (same state), and the relative density of the gas formed referred to air ($M_\\text{air} = 29$ g/mol) is 1.292.'),
  ('ما التركيب الممكن للخليط الأصلي؟', 'What are the possible compositions of the original mixture?'),
  P(f'C₂H₄ 25.0% · C₄H₁₀ {pc(b1)} · H₂ {pc(h1 + 0.25)}', 'أو · or', f'C₂H₄ {pc(e2 + 0.25)} · C₄H₁₀ {pc(b2)} · H₂ 25.0%'),
  [(P(f'C₂H₄ 25.0% · C₄H₁₀ {pc(b1)} · H₂ {pc(h1 + 0.25)}', 'فقط · only'), 'أُهمل الحل الذي يكون فيه الإيثين فائضًا.'),
   (P(f'C₂H₄ {pc(e2 + 0.25)} · C₄H₁₀ {pc(b2)} · H₂ 25.0%', 'فقط · only'), 'أُهمل الحل الذي يكون فيه الهيدروجين فائضًا.'),
   (P(f'C₂H₄ 25.0% · C₄H₁₀ {pc((M2 - 7.5 - 1)/56)} · H₂ {pc(1 - 0.25 - (M2 - 7.5 - 1)/56)}', 'أو · or', f'C₂H₄ {pc(1 - 0.25 - (M2 - 7.5 - 14)/30)} · C₄H₁₀ {pc((M2 - 7.5 - 14)/30)} · H₂ 25.0%'), 'افتُرض أن الكتلة المولية لا تتغير بالتفاعل (طُبّقت 37.5 g/mol على الخليط الأصلي).')],
  [PT,
   f'$\\bar{{M}}_2 = 1.292\\times29 = {g(M2, 4)}$، و$\\bar{{M}}_1 = 0.75\\times{g(M2, 4)} = {g(M1, 4)}$؛ النقص 0.25 ⇒ تكوّن 0.25 من C₂H₆.',
   f'H₂ فائض: $58b + 2h = {g(M1, 4)} - 7.5$ و$b + h = 0.50$ ⇒ $b = {g(b1)}$ ⇒ C₂H₄ 25.0%، C₄H₁₀ ${pc(b1)}$، H₂ ${pc(h1 + 0.25)}$.',
   f'C₂H₄ فائض: $58b + 28e = {g(mrest, 4)}$ و$b + e = 0.50$ ⇒ $b = {g(b2)}$ ⇒ C₂H₄ ${pc(e2 + 0.25)}$، C₄H₁₀ ${pc(b2)}$، H₂ 25.0%.', TWO],
  kind='استنتاج'))

# ---- 242-A: حلّان ----
M1 = 69.00/2.5; M2 = M1/0.8; rest = M1 - 30*0.2
p1 = (rest - 2*0.6)/42; h1 = 0.6 - p1     # H₂ فائض
p2 = (rest - 28*0.6)/16; e2 = 0.6 - p2    # C₂H₄ فائض
L.append(XQ('242-A',
  ('كتلة 61.25 dm³ من خليط البروبان والإيثين والهيدروجين 69.00 g في الظروف القياسية. أُضيف محفّز بلاتين إلى 150 cm³ من هذا الخليط فصار حجمه 120 cm³ (في الظروف الأصلية).',
   '61.25 dm³ of a propane–ethene–hydrogen mixture has a mass of 69.00 g in standard state. Platinum catalyst was added to 150 cm³ of this mixture and its volume became 120 cm³ (original state).'),
  ('ما التركيب الممكن للخليط الأصلي، وما الكتلة المولية المتوسطة للخليط الناتج؟', 'What are the possible compositions of the original mixture, and the average molar mass of the mixture formed?'),
  P(f'C₃H₈ {pc(p2)} · C₂H₄ {pc(e2 + 0.2)} · H₂ 20.0%', 'أو · or', f'C₃H₈ {pc(p1)} · C₂H₄ 20.0% · H₂ {pc(h1 + 0.2)}', f'{g(M2)} g/mol'),
  [(P(f'C₃H₈ {pc(p2)} · C₂H₄ {pc(e2 + 0.2)} · H₂ 20.0%', 'فقط · only', f'{g(M2)} g/mol'), 'أُهمل الحل الذي يكون فيه الهيدروجين فائضًا.'),
   (P(f'C₃H₈ {pc(p2)} · C₂H₄ {pc(e2 + 0.2)} · H₂ 20.0%', 'أو · or', f'C₃H₈ {pc(p1)} · C₂H₄ 20.0% · H₂ {pc(h1 + 0.2)}', f'{g(M1)} g/mol'), 'هذه الكتلة المولية للخليط الأصلي لا الناتج.'),
   (P(f'C₃H₈ {pc(p2)} · C₂H₄ {pc(e2)} · H₂ 0%', 'أو · or', f'C₃H₈ {pc(p1)} · C₂H₄ 0% · H₂ {pc(h1)}', f'{g(M2)} g/mol'), 'هذا تركيب الغاز الناتج دون الإيثان المتكوّن، لا الخليط الأصلي.')],
  [f'$n = 61.25/24.5 = 2.500$ ⇒ $\\bar{{M}}_1 = 69.00/2.500 = {g(M1)}$؛ النقص $30/150 = 0.20$ ⇒ $\\bar{{M}}_2 = {g(M1)}/0.80 = {g(M2)}\\ \\text{{g/mol}}$.',
   f'تفاعل 0.20 من C₂H₄ و0.20 من H₂ وتكوّن 0.20 من C₂H₆؛ الباقي $44p + M_xy = {g(M1)} - 6.0 = {g(rest)}$ مع $p + y = 0.60$.',
   f'C₂H₄ فائض ($M = 28$): $p = {g(p2)}$ ⇒ C₃H₈ ${pc(p2)}$، C₂H₄ ${pc(e2 + 0.2)}$، H₂ 20.0%.',
   f'H₂ فائض ($M = 2$): $p = {g(p1)}$ ⇒ C₃H₈ ${pc(p1)}$، C₂H₄ 20.0%، H₂ ${pc(h1 + 0.2)}$.', TWO],
  kind='استنتاج'))

# ---- 243-B (جدول) ----
M1 = 54.9/(140/VS); y = 1175/56; p = 56 - 2*y; h = 140 - y - p
L.append(XQ('243-B',
  ('حُلّلت عينة من غاز يحتوي الإيثاين والبروبين والهيدروجين. يبيّن الجدول القياسات (الحجوم في الظروف نفسها، والكتلة في الظروف القياسية). التفاعل على البلاتين تام.',
   'A gas sample containing ethyne, propene and hydrogen was analysed. The table gives the measurements (volumes in the same state, mass in standard state). The reaction on platinum is complete.'),
  ('ما التركيب الحجمي للخليط الأصلي؟', 'What is the percentage by volume composition of the original mixture?'),
  P(f'C₂H₂ {pc(y/140)}', f'C₃H₆ {pc(p/140)}', f'H₂ {pc(h/140)}'),
  [(P(f'C₂H₂ {pc(y/84)}', f'C₃H₆ {pc(p/84)}', f'H₂ {pc((84 - y - p)/84)}'), 'قُسمت الحجوم على حجم الغاز الناتج (84) بدل الأصلي (140).'),
   (P(f'C₂H₂ {pc(p/140)}', f'C₃H₆ {pc(y/140)}', f'H₂ {pc(h/140)}'), 'بُدّل الإيثاين والبروبين.'),
   (P('C₂H₂ 0%', 'C₃H₆ 40.0%', 'H₂ 60.0%'), 'أُخذ النقص (56) كأن كل جزيء غير مشبع يضيف H₂ واحدًا، وأُهملت معادلة الكتلة.')],
  [f'$n = 0.140/24.5 = {g(0.14/VS)}\\ \\text{{mol}}$ ⇒ $\\bar{{M}}_1 = 0.0549/{g(0.14/VS)} = {g(M1, 4)}\\ \\text{{g/mol}}$، وكتلة الخليط لكل 140 حجمًا $= 140\\times{g(M1, 4)} = {g(140*M1, 4)}$.',
   'النقص $140 - 84 = 56$ = H₂ المستهلك. لو نفد H₂ (56) لزادت كتلة الألكينات على الممكن، فالفائض H₂: $2y + p = 56$.',
   f'الكتلة: $26y + 42p + 2(140 - y - p) = {g(140*M1, 4)}$ ⇒ $24y + 40p = {g(140*M1 - 280, 4)}$؛ مع $p = 56 - 2y$: $y = {g(y)}$ و$p = {g(p)}$ وH₂ $= {g(h)}$.',
   f'النسب: C₂H₂ ${pc(y/140)}$، C₃H₆ ${pc(p/140)}$، H₂ ${pc(h/140)}$؛ والناتج: C₂H₆ {g(y)}، C₃H₈ {g(p)}، H₂ {g(h - 56)} cm³.'],
  stimulus={'headers': ['القياس · Measurement', 'القيمة · Value'],
            'rows': [['حجم الخليط · mixture volume', '140 cm³'], ['كتلته (قياسية) · its mass (standard)', '54.9 mg'], ['الحجم بعد Pt · volume after Pt', '84 cm³']]}))

# ---- 244 (A+B) ----
L.append(XQ('244',
  ('في وحدة هدرجة تجريبية يُمرَّر خليطان على محفّز بلاتين، ويقيس جهاز الكتلة المولية المتوسطة قبل التفاعل وبعده (الجدول). التفاعل تام.',
   'In a pilot hydrogenation unit two mixtures are passed over platinum catalyst, and an instrument measures the average molar mass before and after reaction (table). The reaction is complete.'),
  ('بأي نسبة نقص الحجم في كل حالة، وما نسبة الهيدروجين في كل خليط أصلي؟', 'By what percentage did the volume decrease in each case, and what is the percentage of hydrogen in each original mixture?'),
  P('(1) −30.0% · H₂ 70.0%', '(2) −40.0% · H₂ 60.0%'),
  [(P('(1) −30.0% · H₂ 30.0%', '(2) −40.0% · H₂ 40.0%'), 'عُدّ الهيدروجين كله متفاعلًا، مع أن النقص يساوي H₂ المتفاعل فقط والباقي فائض.'),
   (P('(1) −42.9% · H₂ 70.0%', '(2) −66.7% · H₂ 60.0%'), 'حُسب النقص نسبةً إلى الحجم بعد التفاعل ($\\bar{M}_2/\\bar{M}_1 - 1$).'),
   (P('(1) −30.0% · H₂ 70.0%', '(2) −40.0% · H₂ 20.0%'), 'في الخليط الثاني حُسبت نسبة البروبين أو الإيثين بدل الهيدروجين.')],
  [PT + ' فـ $V_2/V_1 = \\bar{M}_1/\\bar{M}_2$.',
   '(1) $15.4/22.0 = 0.700$ ⇒ نقص 30.0%؛ الألكينات المتفاعلة 0.30 (H₂ فائض لأن $\\bar{M}$ صغير)، فـ H₂ $= 0.70$. ومن $42p + 56b + 2\\times0.70 = 15.4$: C₃H₆ 20.0% وC₄H₈ 10.0%.',
   '(2) $15.2/25.33 = 0.600$ ⇒ نقص 40.0%؛ الألكينات 0.40 وH₂ 0.60، ومن $42p + 28e + 1.2 = 15.2$: C₃H₆ 20.0% وC₂H₄ 20.0%.'],
  stimulus={'headers': ['الخليط · Mixture', '$\\bar{M}_1$ (g/mol)', '$\\bar{M}_2$ (g/mol)'],
            'rows': [['1: C₃H₆ + C₄H₈ + H₂', '15.4', '22.0'], ['2: C₃H₆ + C₂H₄ + H₂', '15.2', '25.33']]}))

write('../questions/2-7.json', 'مخاليط الغازات العضوية 2', L)
