# الجزء 1، الدرس 20: الحسابات بالمعادلات III — تفاعلات الغازات (146–151)
from qlib import *
VS = 24.5
L = []
two = lambda a, la, b, lb: f'{la}: {a} · {lb}: {b}'
g = sig
EQ = ' (2 H₂S + 3 O₂ → 2 SO₂ + 2 H₂O(l))'
AV = 'حسب قانون أفوجادرو، نسبة حجوم الغازات في الظروف نفسها تساوي نسبة معاملاتها: '
def q(ref, ar, en, ans, unit, w, expl, eq=EQ, **k):
    L.append(NQ(ref, ar + eq, en + eq, ans, unit, w, expl, **k))
q('20.146-A', 'كم مولًا من كبريتيد الهيدروجين يمكن أكسدتها كليًا بـ 1.0 mol من الأكسجين؟', 'How many mol dihydrogen sulfide can be completely oxidized with 1.0 mol oxygen?', 2/3, 'mol',
  [(1.5, 'عُكست النسبة.'), (1.0, 'عُدّت النسبة 1 : 1.'), (2.0, 'أُخذ معامل H₂S وحده.')], 'من المعادلة: $n(\\text{H}_2\\text{S}) = 1.0\\times\\dfrac{2}{3} = 0.67\\ \\text{mol}$.', diff='سهل')
q('20.146-B', 'كم مولًا من الأكسجين يلزم لأكسدة 5.0 mol من كبريتيد الهيدروجين أكسدة كاملة؟', 'How many mol oxygen is needed for the complete oxidation of 5.0 mol dihydrogen sulfide?', 7.5, 'mol',
  [(5.0, 'عُدّت النسبة 1 : 1.'), (5*2/3, 'عُكست النسبة.'), (15.0, 'ضُرب في 3 دون القسمة على 2.')], 'من المعادلة: $n(\\text{O}_2) = 5.0\\times\\dfrac{3}{2} = 7.5\\ \\text{mol}$.', diff='سهل')
q('20.147-A', 'كم dm³ من كبريتيد الهيدروجين يمكن أكسدتها كليًا بـ 5.00 dm³ من الأكسجين في الظروف نفسها؟', 'How many dm³ dihydrogen sulfide can be completely oxidized with 5.00 dm³ oxygen gas in the same state?', 10/3, 'dm³',
  [(7.5, 'عُكست النسبة.'), (5/VS, 'حُسبت كمية المادة (mol) لا الحجم.'), (5.0, 'عُدّت النسبة 1 : 1.')], AV + '$V(\\text{H}_2\\text{S}) = 5.00\\times\\dfrac{2}{3} = 3.33\\ \\text{dm}^3$، دون الحاجة إلى الحجم المولاري.')
L.append(choice('20.147-B', 'كم dm³ من الأكسجين يلزم لأكسدة 3.0 dm³ من كبريتيد الهيدروجين أكسدة كاملة في الظروف القياسية؟ وما حجم ثاني أكسيد الكبريت وكتلة الماء المتكونين؟' + EQ, 'How many dm³ standard-state oxygen is needed for the complete oxidation of 3.0 dm³ dihydrogen sulfide in the same state? What is the volume of sulfur dioxide and the mass of water formed?' + EQ,
  'O₂: 4.5 dm³ · SO₂: 3.0 dm³ · H₂O: 2.2 g', [('O₂: 4.5 dm³ · SO₂: 3.0 dm³ · H₂O: 3.0 dm³', 'الماء سائل (l)، فلا يُعطى حجمه بالحجم المولاري للغازات.'), ('O₂: 2.0 dm³ · SO₂: 3.0 dm³ · H₂O: 2.2 g', 'عُكست نسبة الأكسجين.'), ('O₂: 4.5 dm³ · SO₂: 4.5 dm³ · H₂O: 2.2 g', 'عُدّت نسبة SO₂ إلى O₂ 1 : 1.')],
  AV + '$V(\\text{O}_2) = 4.5\\ \\text{dm}^3$ و$V(\\text{SO}_2) = 3.0\\ \\text{dm}^3$. أما الماء فسائل: $n = 3.0/24.5 = 0.122\\ \\text{mol}$ أي $2.2\\ \\text{g}$.', level='تحليل', kind='حساب'))
EQ2 = ' (CH₄ + 2 O₂ → CO₂ + 2 H₂O(l))'
L.append(choice('20.148', 'كم dm³ من الأكسجين في الظروف القياسية يلزم لأكسدة 1.0 m³ من الميثان أكسدة كاملة؟ وما حجم ثاني أكسيد الكربون وكتلة الماء المتكونين؟' + EQ2, 'How many dm³ standard-state oxygen is needed for the complete oxidation of 1.0 m³ methane in the same state? What is the volume of CO₂ and the mass of water formed?' + EQ2,
  'O₂: 2.0×10³ dm³ · CO₂: 1.0×10³ dm³ · H₂O: 1.5 kg', [('O₂: 2.0×10³ dm³ · CO₂: 1.0×10³ dm³ · H₂O: 0.73 kg', 'لم يُضرب عدد مولات الماء في 2.'), ('O₂: 2.0 dm³ · CO₂: 1.0 dm³ · H₂O: 1.5 g', 'لم يُحوّل m³ إلى dm³ (1 m³ = 1000 dm³).'), ('O₂: 1.0×10³ dm³ · CO₂: 1.0×10³ dm³ · H₂O: 1.5 kg', 'عُدّت نسبة O₂ إلى CH₄ 1 : 1.')],
  AV + '$V(\\text{O}_2) = 2\\times1000 = 2000\\ \\text{dm}^3$ و$V(\\text{CO}_2) = 1000\\ \\text{dm}^3$. والماء: $n(\\text{CH}_4) = 1000/24.5 = 40.8\\ \\text{mol}$ فـ $n(\\text{H}_2\\text{O}) = 81.6\\ \\text{mol}$ أي $1.47\\ \\text{kg}$.', level='تحليل', kind='حساب'))
n = 5000/96
L.append(choice('20.149', 'ما حجم الأمونيا وثاني أكسيد الكربون المتكونين في الظروف القياسية عند تسخين 5.00 kg من كربونات الأمونيوم؟ ((NH₄)₂CO₃ → 2 NH₃ + CO₂ + H₂O)', 'What volume of ammonia and carbon dioxide gas is formed in standard state when 5.00 kg ammonium carbonate is heated? ((NH₄)₂CO₃ → 2 NH₃ + CO₂ + H₂O)',
  two(f'{g(2*n*VS/1000)} m³', 'NH₃', f'{g(n*VS/1000)} m³', 'CO₂'), [(two(f'{g(n*VS/1000)} m³', 'NH₃', f'{g(n*VS/1000)} m³', 'CO₂'), 'أُهمل المعامل 2 للأمونيا.'), (two(f'{g(2*n*22.41/1000)} m³', 'NH₃', f'{g(n*22.41/1000)} m³', 'CO₂'), 'استُعمل الحجم المولاري للظروف العادية.'), (two(f'{g(2*5000/78*VS/1000)} m³', 'NH₃', f'{g(5000/78*VS/1000)} m³', 'CO₂'), 'حُسبت الكتلة المولية للملح 78 g/mol (NH₃ بدل NH₄).')],
  f'$M = 96\\ \\text{{g/mol}}$، و$n = 5000/96 = {g(n)}\\ \\text{{mol}}$؛ $V(\\text{{NH}}_3) = 2\\times{g(n)}\\times24.5 = {g(2*n*VS)}\\ \\text{{dm}}^3$، و$V(\\text{{CO}}_2) = {g(n*VS)}\\ \\text{{dm}}^3$.', level='تطبيق', kind='حساب'))
n = 15/53.5
q('20.150', 'ما حجم كل من الأمونيا وكلوريد الهيدروجين في الظروف العادية (0 °C) الذي يجب خلطه لتكوين 15.00 g من كلوريد الأمونيوم؟', 'What volume of ammonia and hydrogen chloride gas in normal state should be mixed to form 15.00 g ammonium chloride?', n*22.41, 'dm³',
  [(n*VS, 'استُعمل الحجم المولاري للظروف القياسية (24.5) بدل العادية (22.41).'), (n*22.41/2, 'قُسم على 2 بلا مبرر.'), (15/17*22.41, 'استُعملت الكتلة المولية للأمونيا بدل الملح.')],
  f'$n(\\text{{NH}}_4\\text{{Cl}}) = 15.00/53.5 = {g(n)}\\ \\text{{mol}}$، ويلزم المقدار نفسه من كل غاز: ${g(n)}\\times22.41 = {g(n*22.41)}\\ \\text{{dm}}^3$ لكل منهما.', eq=' (NH₃ + HCl → NH₄Cl)')
n = 1000/VS
L.append(choice('20.151', 'انطلاقًا من 1.000 m³ من الميثان في الظروف القياسية، وعبر الأسيتيلين، ما كتلة الإيثانول الممكن إنتاجها؟ وإذا اختُزل الأسيتالدهيد الوسيط بجزء من الهيدروجين الناتج من التحلل الحراري للميثان، فكم يتبقى من الهيدروجين لاستعمالات أخرى؟ (2 CH₄ → C₂H₂ + 3 H₂ ؛ C₂H₂ + H₂O → CH₃CHO ؛ CH₃CHO + H₂ → C₂H₅OH، والتحول 100%)', 'Starting from 1.000 m³ standard-state methane, via acetylene, what mass of ethanol can be produced? If the intermediate acetaldehyde is reduced by part of the hydrogen formed in the pyrolysis of methane, what amount of hydrogen remains for other use? (2 CH₄ → C₂H₂ + 3 H₂; C₂H₂ + H₂O → CH₃CHO; CH₃CHO + H₂ → C₂H₅OH; 100% conversion)',
  two(f'{g(n/2*46)} g', 'C₂H₅OH', f'{g(n)} mol H₂', 'المتبقي'), [(two(f'{g(n*46)} g', 'C₂H₅OH', f'{g(n)} mol H₂', 'المتبقي'), 'أُهمل أن كل 2 mol ميثان تعطي 1 mol أسيتيلين.'), (two(f'{g(n/2*46)} g', 'C₂H₅OH', f'{g(1.5*n)} mol H₂', 'المتبقي'), 'لم يُطرح الهيدروجين المستهلك في الاختزال.'), (two(f'{g(n/2*44)} g', 'C₂H₅OH', f'{g(n)} mol H₂', 'المتبقي'), 'استُعملت الكتلة المولية للأسيتالدهيد (44).')],
  f'$n(\\text{{CH}}_4) = 1000/24.5 = {g(n)}\\ \\text{{mol}}$ → C₂H₂: ${g(n/2)}\\ \\text{{mol}}$ وH₂: ${g(1.5*n)}\\ \\text{{mol}}$؛ الإيثانول ${g(n/2)}\\ \\text{{mol}}$ أي ${g(n/2*46)}\\ \\text{{g}}$، ويُستهلك ${g(n/2)}\\ \\text{{mol}}$ H₂ فيبقى ${g(n)}\\ \\text{{mol}}$ (أي 1.000 m³).', level='تحليل', diff='صعب', kind='حساب'))
write('../questions/1-20.json', 'الحسابات الكيميائية بالمعادلات III (تفاعلات الغازات)', L)
