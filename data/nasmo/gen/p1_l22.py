# الجزء 1، الدرس 22: المعادلات الكيميائية الحرارية — حرارة التفاعل (158–166)
from qlib import *
VS = 24.5
L = []
g = sig
two = lambda a, la, b, lb: f'{la}: {a} · {lb}: {b}'
def nq(ref, ar, en, ans, unit, w, expl, **k):
    L.append(NQ(ref, ar, en, ans, unit, w, expl, **k))
def cq(ref, ar, en, c, w, expl, **k):
    L.append(choice(ref, ar, en, c, w, expl, **{'level': 'تطبيق', 'kind': 'حساب', **k}))
H = ' (2 H₂(g) + O₂(g) → 2 H₂O(g) ، Q = −484 kJ/mol)'
HE = ' (2 H₂(g) + O₂(g) → 2 H₂O(g), Q = −484 kJ/mol)'
QN = 'حرارة التفاعل تخص الكميات المكتوبة في المعادلة: '
nq('22.158-A', 'ما كمية الهيدروجين التي يُطلق احتراقها 484 kJ من الطاقة؟' + H, 'Determine the amount of substance of hydrogen whose combustion liberates 484 kJ energy.' + HE, 2.0, 'mol',
  [(1.0, 'عُدّت حرارة التفاعل لمول واحد من H₂.'), (0.5, 'قُسم على 2 بدل الضرب.'), (4.0, 'ضُرب في 2 مرتين.')], QN + '484 kJ تنطلق عند تفاعل $2\\ \\text{mol}$ H₂.', diff='سهل')
nq('22.158-B', 'ما كمية الأكسجين التي يُطلق تفاعلها مع الهيدروجين 484 kJ من الطاقة؟' + H, 'Determine the amount of substance of oxygen whose reaction with hydrogen liberates 484 kJ energy.' + HE, 1.0, 'mol',
  [(2.0, 'استُعمل معامل الهيدروجين.'), (0.5, 'قُسم على 2 بلا مبرر.'), (3.0, 'جُمعت معاملات المتفاعلات.')], QN + '484 kJ تقابل $1\\ \\text{mol}$ O₂.', diff='سهل')
cq('22.159-A', 'يُطلق تفاعل 1.00 mol من الهيدروجين مع النيتروجين 30.76 kJ من الطاقة. ما المعادلة الكيميائية الحرارية لتكوين الأمونيا من عناصرها؟', 'Write down the thermochemical equation of ammonia formation from its elements if the reaction of 1.00 mol hydrogen with nitrogen liberates 30.76 kJ energy.',
  'N₂(g) + 3 H₂(g) → 2 NH₃(g) ، Q = −92.3 kJ/mol', [('N₂(g) + 3 H₂(g) → 2 NH₃(g) ، Q = −30.8 kJ/mol', 'هذه الحرارة لمول H₂ واحد، والمعادلة فيها 3 mol.'), ('N₂(g) + 3 H₂(g) → 2 NH₃(g) ، Q = +92.3 kJ/mol', 'التفاعل طارد للطاقة فإشارة Q سالبة.'), ('N₂(g) + 3 H₂(g) → 2 NH₃(g) ، Q = −61.5 kJ/mol', 'ضُرب في 2 (عدد مولات NH₃) بدل 3 (مولات H₂).')],
  '3 mol H₂ في المعادلة: $Q = -3\\times30.76 = -92.3\\ \\text{kJ/mol}$ (سالبة لأن الطاقة تنطلق).')
cq('22.159-B', 'يُطلق تفاعل 1.00 mol من المغنيسيوم مع ثاني أكسيد الكربون 405 kJ. ما المعادلة الكيميائية الحرارية الموزونة؟ (Mg(s) + CO₂(g) → MgO(s) + C(s))', 'Write down the balanced thermochemical equation between magnesium and carbon dioxide if the reaction of 1.00 mol magnesium liberates 405 kJ energy. (Mg(s) + CO₂(g) → MgO(s) + C(s))',
  '2 Mg(s) + CO₂(g) → 2 MgO(s) + C(s) ، Q = −810 kJ/mol', [('2 Mg(s) + CO₂(g) → 2 MgO(s) + C(s) ، Q = −405 kJ/mol', 'المعادلة فيها 2 mol Mg فتتضاعف الحرارة.'), ('Mg(s) + CO₂(g) → MgO(s) + C(s) ، Q = −405 kJ/mol', 'المعادلة غير موزونة (الأكسجين 2 مقابل 1).'), ('2 Mg(s) + CO₂(g) → 2 MgO(s) + C(s) ، Q = +810 kJ/mol', 'التفاعل طارد فإشارة Q سالبة.')],
  'الموازنة: $2\\,\\text{Mg} + \\text{CO}_2 \\to 2\\,\\text{MgO} + \\text{C}$، وفيها 2 mol Mg: $Q = -2\\times405 = -810\\ \\text{kJ/mol}$.')
cq('22.159-C', 'يُطلق اختزال 1.00 mol من أكسيد الحديد(III) بالألومنيوم 848 kJ. ما المعادلة الكيميائية الحرارية للثرميت؟', 'Write down the thermochemical equation of aluminothermics if the reduction of 1.00 mol iron(III) oxide liberates 848 kJ energy.',
  'Fe₂O₃(s) + 2 Al(s) → 2 Fe(s) + Al₂O₃(s) ، Q = −848 kJ/mol', [('Fe₂O₃(s) + 2 Al(s) → 2 Fe(s) + Al₂O₃(s) ، Q = −1696 kJ/mol', 'المعادلة فيها 1 mol Fe₂O₃ فقط.'), ('Fe₂O₃(s) + Al(s) → Fe(s) + Al₂O₃(s) ، Q = −848 kJ/mol', 'المعادلة غير موزونة.'), ('Fe₂O₃(s) + 2 Al(s) → 2 Fe(s) + Al₂O₃(s) ، Q = −424 kJ/mol', 'قُسمت الحرارة على 2 بلا مبرر.')],
  'المعادلة الموزونة فيها $1\\ \\text{mol}$ Fe₂O₃، فـ $Q = -848\\ \\text{kJ/mol}$.')
C = ' (2 CO(g) + O₂(g) → 2 CO₂(g) ، Q = −566 kJ/mol)'
CE = ' (2 CO(g) + O₂(g) → 2 CO₂(g), Q = −566 kJ/mol)'
nq('22.160-A', 'ما الطاقة المنطلقة عند احتراق 1.00 dm³ من أول أكسيد الكربون في الظروف القياسية؟' + C, 'Determine the energy liberated at the combustion of 1.00 dm³ carbon monoxide in standard state.' + CE, 1/VS*283, 'kJ',
  [(1/VS*566, 'عُدّت الحرارة لمول CO واحد.'), (1/22.41*283, 'استُعمل الحجم المولاري للظروف العادية.'), (283.0, 'لم يُحوّل الحجم إلى كمية مادة.')], QN + '566 kJ لكل 2 mol CO أي 283 kJ/mol؛ $n = 1.00/24.5 = 0.0408\\ \\text{mol}$، فالطاقة $= 0.0408\\times283 = 11.6\\ \\text{kJ}$.')
nq('22.160-B', 'ما الطاقة المنطلقة عندما يؤكسد 1.00 dm³ من الأكسجين في الظروف القياسية أول أكسيد الكربون؟' + C, 'Determine the energy liberated when 1.00 dm³ standard-state oxygen oxidizes the carbon monoxide.' + CE, 1/VS*566, 'kJ',
  [(1/VS*283, 'عوملت الحرارة كأنها لكل mol CO.'), (1/22.41*566, 'استُعمل الحجم المولاري للظروف العادية.'), (566.0, 'لم يُحوّل الحجم إلى كمية مادة.')], QN + '566 kJ لكل mol O₂؛ $0.0408\\times566 = 23.1\\ \\text{kJ}$.')
nq('22.161-A', 'ما الطاقة المنطلقة عند احتراق 1 kg من أول أكسيد الكربون؟' + C, 'Determine the energy liberated at the combustion of 1 kg carbon monoxide.' + CE, 1000/28*283, 'kJ',
  [(1000/28*566, 'عُدّت الحرارة لمول CO واحد.'), (1000/44*283, 'استُعملت الكتلة المولية لـ CO₂.'), (1000/28*566/4, 'قُسم على 4 بلا مبرر.')], f'$n(\\text{{CO}}) = 1000/28 = 35.7\\ \\text{{mol}}$، والطاقة $= 35.7\\times283 = {g(1000/28*283)}\\ \\text{{kJ}}$.')
nq('22.161-B', 'ما الطاقة المنطلقة عند احتراق أول أكسيد الكربون إذا تكوّن 1.00 kg من ثاني أكسيد الكربون؟' + C, 'Determine the energy liberated at the combustion of carbon monoxide if 1.00 kg carbon dioxide is formed.' + CE, 1000/44*283, 'kJ',
  [(1000/28*283, 'استُعملت الكتلة المولية لـ CO.'), (1000/44*566, 'عُدّت الحرارة لمول CO₂ واحد.'), (1000/44*283/2, 'قُسم على 2 مرتين.')], f'$n(\\text{{CO}}_2) = 1000/44 = 22.7\\ \\text{{mol}}$، والطاقة $= 22.7\\times283 = {g(1000/44*283)}\\ \\text{{kJ}}$.')
nq('22.162-A', 'ما حجم أول أكسيد الكربون في الظروف القياسية الذي يُطلق احتراقه 100 kJ؟' + C, 'Determine the volume of standard-state carbon monoxide whose combustion leads to the liberation of 100 kJ.' + CE, 100/283*VS, 'dm³',
  [(100/566*VS, 'عُدّت الحرارة لمول CO واحد.'), (100/283*22.41, 'استُعمل الحجم المولاري للظروف العادية.'), (283/100*VS, 'عُكست النسبة.')], '$n(\\text{CO}) = 100/283 = 0.353\\ \\text{mol}$، وحجمه $= 0.353\\times24.5 = 8.66\\ \\text{dm}^3$.')
nq('22.162-B', 'ما حجم الأكسجين في الظروف القياسية اللازم لأكسدة أول أكسيد الكربون بحيث ينطلق 250 kJ؟' + C, 'Determine the volume of standard-state oxygen required for the oxidation of carbon monoxide that leads to the liberation of 250 kJ.' + CE, 250/566*VS, 'dm³',
  [(250/283*VS, 'استُعملت حرارة مول CO بدل مول O₂.'), (250/566*22.41, 'استُعمل الحجم المولاري للظروف العادية.'), (566/250*VS, 'عُكست النسبة.')], '$n(\\text{O}_2) = 250/566 = 0.442\\ \\text{mol}$، وحجمه $= 0.442\\times24.5 = 10.8\\ \\text{dm}^3$.')
nq('22.163-A', 'ما الطاقة المنطلقة عند احتراق 1.000 m³ من أول أكسيد الكربون في الظروف القياسية يحتوي 10% بالحجم من شائبة ثاني أكسيد الكربون؟' + C, 'Determine the energy liberated at the combustion of 1.000 m³ standard-state carbon monoxide containing 10 V/V% carbon dioxide contamination.' + CE, 900/VS*283, 'kJ',
  [(1000/VS*283, 'أُهملت الشائبة.'), (100/VS*283, 'استُعملت نسبة الشائبة.'), (900/VS*566, 'عُدّت الحرارة لمول CO واحد.')], f'CO الفعلي $900\\ \\text{{dm}}^3 = {g(900/VS)}\\ \\text{{mol}}$، والطاقة $= {g(900/VS)}\\times283 = {g(900/VS*283)}\\ \\text{{kJ}}$ (CO₂ لا يحترق).')
nq('22.164-A', 'ما حجم أول أكسيد الكربون في الظروف القياسية المحتوي 10% بالحجم من ثاني أكسيد الكربون، الذي يُطلق احتراقه 800 kJ؟' + C, 'Determine the volume of standard-state carbon monoxide containing 10 V/V% carbon dioxide contamination whose combustion leads to the liberation of 800 kJ.' + CE, 800/283*VS/0.9, 'dm³',
  [(800/283*VS, 'هذا حجم CO النقي؛ لم يُقسم على 0.90.'), (800/283*VS*0.9, 'ضُرب في 0.90 بدل القسمة.'), (800/566*VS/0.9, 'عُدّت الحرارة لمول CO واحد.')], f'CO النقي: $800/283 = {g(800/283)}\\ \\text{{mol}} = {g(800/283*VS)}\\ \\text{{dm}}^3$، والغاز الملوث $= {g(800/283*VS)}/0.90 = {g(800/283*VS/0.9)}\\ \\text{{dm}}^3$.', diff='صعب')
q = 15/249.5*300
nq('22.165-A', 'ما كتلة الكربون الذي يُطلق احتراقه الكامل الطاقة اللازمة لنزع ماء التبلور من 15.0 g من CuSO₄·5H₂O؟ (CuSO₄·5H₂O(s) → CuSO₄(s) + 5 H₂O ، Q₁ = +300 kJ/mol ؛ C(s) + O₂(g) → CO₂(g) ، Q₂ = −394 kJ/mol، بافتراض انتقال الطاقة كلها)', 'Determine the mass of carbon whose complete combustion liberates the energy necessary for the dehydration of 15.0 g CuSO₄·5H₂O. (Q₁ = +300 kJ/mol; C(s) + O₂(g) → CO₂(g), Q₂ = −394 kJ/mol; assume all energy is used.)', q/394*12, 'g',
  [(15/159.5*300/394*12, 'استُعملت الكتلة المولية للملح اللامائي (159.5).'), (q/394*44, 'استُعملت الكتلة المولية لـ CO₂.'), (15/249.5*300*5/394*12, 'ضُربت الحرارة في 5 (جزيئات الماء).')],
  f'$M(\\text{{CuSO}}_4\\cdot5\\text{{H}}_2\\text{{O}}) = 249.5$، و$n = 15.0/249.5 = 0.0601\\ \\text{{mol}}$ يحتاج $0.0601\\times300 = {g(q)}\\ \\text{{kJ}}$؛ والكربون: ${g(q)}/394 = {g(q/394)}\\ \\text{{mol}}$ أي ${g(q/394*12)}\\ \\text{{g}}$.', diff='صعب')
q = 1000/18*6.03
nq('22.165-B', 'ما حجم الميثان في الظروف القياسية الذي يُطلق احتراقه الطاقة اللازمة لصهر 1.00 kg من الجليد؟ (H₂O(s) → H₂O(l) ، Q₁ = +6.03 kJ/mol ؛ CH₄(g) + 2 O₂(g) → CO₂(g) + 2 H₂O(l) ، Q₂ = −891 kJ/mol)', 'Determine the volume of standard-state methane whose combustion liberates the energy necessary for the melting of 1.00 kg ice. (Q₁ = +6.03 kJ/mol; CH₄ combustion Q₂ = −891 kJ/mol)', q/891*VS, 'dm³',
  [(6.03/891*VS, 'حُسبت الطاقة لمول جليد واحد لا لـ 1.00 kg.'), (q/891*22.41, 'استُعمل الحجم المولاري للظروف العادية.'), (1000*6.03/891*VS, 'ضُربت الحرارة في كتلة الجليد بالجرام بدل كمية المادة.')],
  f'$n(\\text{{H}}_2\\text{{O}}) = 1000/18 = 55.6\\ \\text{{mol}}$ يحتاج $55.6\\times6.03 = {g(q)}\\ \\text{{kJ}}$؛ الميثان: ${g(q)}/891 = {g(q/891)}\\ \\text{{mol}}$ أي ${g(q/891*VS)}\\ \\text{{dm}}^3$.', diff='صعب')
nCO = 1000/VS; nr = nCO/2; E = nr*172/0.4; nb = E/394
cq('22.166-A', 'يُنتج 1.000 m³ من أول أكسيد الكربون (في الظروف القياسية) بالتفاعلين: C(s) + O₂(g) → CO₂(g) ، Q₁ = −394 kJ/mol ؛ C(s) + CO₂(g) → 2 CO(g) ، Q₂ = +172 kJ/mol. إذا استُعمل 40% فقط من طاقة التفاعل الأول لاختزال CO₂، فما كتلة الكربون المستعملة وحجم CO₂ الناتج كمنتج ثانوي؟', '1.000 m³ standard-state carbon monoxide is produced by: C(s) + O₂(g) → CO₂(g), Q₁ = −394 kJ/mol; C(s) + CO₂(g) → 2 CO(g), Q₂ = +172 kJ/mol. If only 40% of the energy of the first process is directed to the reduction of CO₂, determine the mass of carbon used and the volume of CO₂ formed as a by-product.',
  two(f'{g((nb + nr)*12)} g', 'C', f'{g((nb - nr)*VS)} dm³', 'CO₂'), [(two(f'{g(nb*12)} g', 'C', f'{g((nb - nr)*VS)} dm³', 'CO₂'), 'أُهمل الكربون المستهلك في التفاعل الثاني.'), (two(f'{g((nr*172/394 + nr)*12)} g', 'C', f'{g(abs(nr*172/394 - nr)*VS)} dm³', 'CO₂'), 'أُهملت نسبة 40% (افتُرض انتقال الطاقة كلها).'), (two(f'{g((nCO*172/0.4/394 + nCO)*12)} g', 'C', f'{g((nCO*172/0.4/394 - nCO)*VS)} dm³', 'CO₂'), 'عُدّت الحرارة 172 kJ لكل mol CO بدل كل 2 mol.')],
  f'$n(\\text{{CO}}) = 1000/24.5 = {g(nCO)}\\ \\text{{mol}}$، فالتفاعل الثاني ${g(nr)}\\ \\text{{mol}}$ ويحتاج ${g(nr*172)}\\ \\text{{kJ}}$، أي 40% من ${g(E)}\\ \\text{{kJ}}$ تُطلقها ${g(nb)}\\ \\text{{mol}}$ C في التفاعل الأول. الكربون الكلي ${g(nb + nr)}\\ \\text{{mol}}$ أي ${g((nb + nr)*12)}\\ \\text{{g}}$، وCO₂ الزائد ${g(nb - nr)}\\ \\text{{mol}}$ أي ${g((nb - nr)*VS)}\\ \\text{{dm}}^3$.', level='تحليل', diff='صعب')
write('../questions/1-22.json', 'المعادلات الكيميائية الحرارية: حرارة التفاعل', L)
