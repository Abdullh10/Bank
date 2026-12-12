# الجزء 2، الدرس 9: اتزان الغازات (250–257) بأسلوب السؤال المطوَّر
# تصحيح: معادلة 250-C في المرجع «3 HI» خطأ مطبعي، والموزونة 2 HI ⇌ H₂ + I₂.
from qlib import *
from figlib import curve_png
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'
MASS = 'الكتلة محفوظة، فـ $\\bar{M}_0 n_0 = \\bar{M} n$ أي $n/n_0 = M_0/\\bar{M}$.'

# ---- 250 (A، B، C) ----
r1 = 0.9 + 0.025 + 0.15; r2 = 0.8 + 0.2 + 0.8
L.append(XQ('250',
  ('يدرس فريق بحثي ثلاثة تفاعلات تفكك غازية عند درجة حرارة وضغط ثابتين: (1) 4 PH₃ ⇌ P₄ + 6 H₂ ويتفكك 10% من PH₃، (2) C₆H₁₄ ⇌ C₆H₆ + 4 H₂ ويتفكك 20% من الهكسان، (3) 2 HI ⇌ H₂ + I₂ ويتفكك 20% من HI.',
   'A research team studies three gas-phase dissociations at constant temperature and pressure: (1) 4 PH₃ ⇌ P₄ + 6 H₂ with 10% of PH₃ dissociated; (2) C₆H₁₄ ⇌ C₆H₆ + 4 H₂ with 20% of hexane dissociated; (3) 2 HI ⇌ H₂ + I₂ with 20% of HI dissociated.'),
  ('بأي نسبة يتغير عدد الجزيئات (وبالتالي الحجم) في كل حالة؟', 'By what factor does the number of molecules (and hence the volume) change in each case?'),
  P(f'(1) ×{g(r1, 4)}', f'(2) ×{g(r2)}', '(3) ×1.00'),
  [(P('(1) ×1.25', '(2) ×2.00', '(3) ×1.00'), 'عُدّ كل جزيء متفكك يعطي نواتج المعادلة كلها (7 أو 5 جزيئات) دون قسمة على معامل المتفاعل.'),
   (P(f'(1) ×{g(r1, 4)}', f'(2) ×{g(r2)}', '(3) ×1.20'), 'في (3) أُضيف الناتجان دون ملاحظة أن جزيئين من HI يعطيان جزيئين.'),
   (P(f'(1) ×{g(1 + 0.1*6/4, 4)}', f'(2) ×{g(1 + 0.2*4)}', '(3) ×1.00'), 'عُدّ الهيدروجين فقط وأُهمل نقص المتفاعل وتكوّن P₄ أو C₆H₆.')],
  ['نأخذ 1 mol من المتفاعل، والنسبة = (المتبقي + النواتج)/1.',
   f'(1) يتفكك 0.10: يبقى 0.90، وينتج P₄ $0.10/4 = 0.025$ وH₂ $0.10\\times6/4 = 0.15$ ⇒ ${g(r1, 4)}$.',
   f'(2) يتفكك 0.20: يبقى 0.80، وينتج C₆H₆ 0.20 وH₂ 0.80 ⇒ ${g(r2)}$.',
   '(3) 2 HI ⇌ H₂ + I₂: جزيئان يعطيان جزيئين، فلا يتغير العدد (×1.00).'],
  level='تطبيق', diff='متوسط'))

# ---- 251 (A، B، C) ----
L.append(XQ('251',
  ('في وحدات تجريبية لتخليق الأمونيا وHI: (1) N₂ وH₂ بنسبة 1 : 1 ويتحول 20% من N₂ إلى أمونيا، (2) N₂ وH₂ بنسبة 1 : 3 ويتحول 60% من N₂، (3) H₂ وI₂ بنسبة 1 : 3 ويتحول 80% من H₂ إلى HI.',
   'In pilot units for ammonia and HI synthesis: (1) N₂ and H₂ in the ratio 1 : 1 with 20% of N₂ converted to ammonia; (2) N₂ and H₂ 1 : 3 with 60% of N₂ converted; (3) H₂ and I₂ 1 : 3 with 80% of H₂ converted to HI.'),
  ('بأي نسبة يتغير عدد الجزيئات في كل حالة؟', 'By what factor does the number of molecules change in each case?'),
  P('(1) ×0.800', '(2) ×0.700', '(3) ×1.00'),
  [(P('(1) ×0.600', '(2) ×0.400', '(3) ×1.00'), 'قُسم النقص على كمية N₂ وحدها بدل الخليط كله.'),
   (P('(1) ×0.900', '(2) ×0.850', '(3) ×1.00'), 'عُدّ النقص جزيئًا واحدًا لكل N₂ متفاعل (والصحيح 4 → 2 أي نقص 2).'),
   (P('(1) ×0.800', '(2) ×0.700', '(3) ×0.800'), 'في (3) عومل H₂ + I₂ → 2 HI كأنه ينقص عدد الجزيئات.')],
  ['N₂ + 3 H₂ → 2 NH₃: كل mol N₂ متفاعل ينقص العدد بمقدار 2 mol.',
   '(1) الكلي 2 mol، يتفاعل 0.20 من N₂ ⇒ نقص 0.40 ⇒ $1.60/2 = 0.800$.',
   '(2) الكلي 4 mol، يتفاعل 0.60 من N₂ ⇒ نقص 1.20 ⇒ $2.80/4 = 0.700$.',
   '(3) H₂ + I₂ → 2 HI: جزيئان يعطيان جزيئين ⇒ ×1.00.'],
  level='تطبيق', diff='متوسط'))

# ---- 252-A ----
def nobr(c0, a):
    n, no, br = c0*(1 - a), c0*a, c0*a/2
    return n, no, br, no**2*br/n**2, 110/(1 + a/2)
A1, A2 = nobr(2.88, 0.5), nobr(0.2133, 0.75)
L.append(XQ('252-A',
  ('يتفكك بروميد النيتروزيل عند 240 °C: 2 NOBr(g) ⇌ 2 NO(g) + Br₂(g). في تجربة تركيزها الابتدائي 2.88 mol/dm³ يتفكك 50% منه، وفي تجربة أخرى تركيزها 213.3 mmol/dm³ يتفكك 75%.',
   'Nitrosyl bromide dissociates at 240 °C: 2 NOBr(g) ⇌ 2 NO(g) + Br₂(g). In one run with initial concentration 2.88 mol/dm³ 50% dissociates; in another with 213.3 mmol/dm³ 75% dissociates.'),
  ('ما ثابت الاتزان في كل تجربة، وما الكتلة المولية المتوسطة لمزيج الاتزان؟', 'What is the equilibrium constant in each run, and the average molar mass of the equilibrium mixture?'),
  P(f'K = {g(A1[3])} mol/dm³ (الحالتان · both)', f'{g(A1[4])} · {g(A2[4])} g/mol'),
  [(P(f'K = {g(A1[3])} mol/dm³ (الحالتان · both)', f'{g(110/1.5)} · {g(110/1.75)} g/mol'), 'استُعمل $n/n_0 = 1 + \\alpha$ بدل $1 + \\alpha/2$ (جزيئان من NOBr يعطيان ثلاثة).'),
   (P(f'K = {g(A1[3])} mol/dm³ (الحالتان · both)', '110 · 110 g/mol'), 'افتُرض أن الكتلة المولية المتوسطة لا تتغير بالتفكك.'),
   (P(f'K = {g(1.44)} mol/dm³', f'{g(A1[4])} · {g(A2[4])} g/mol'), 'استُعمل [Br₂] = $c_0\\alpha$ بدل $c_0\\alpha/2$.')],
  ['$K = \\dfrac{[\\text{NO}]^2[\\text{Br}_2]}{[\\text{NOBr}]^2}$؛ عند التفكك بنسبة $\\alpha$: [NOBr] = $c_0(1 - \\alpha)$، [NO] = $c_0\\alpha$، [Br₂] = $c_0\\alpha/2$.',
   f'التجربة 1: 1.44، 1.44، 0.720 ⇒ $K = 1.44^2\\times0.720/1.44^2 = {g(A1[3])}\\ \\text{{mol/dm}}^3$.',
   f'التجربة 2: {g(A2[0])}، {g(A2[1])}، {g(A2[2])} ⇒ $K = {g(A2[3])}$ (القيمة نفسها لأن درجة الحرارة واحدة).',
   f'$M(\\text{{NOBr}}) = 110$، و$n/n_0 = 1 + \\alpha/2$ ⇒ $\\bar{{M}} = 110/1.25 = {g(A1[4])}$ و$110/1.375 = {g(A2[4])}\\ \\text{{g/mol}}$.'],
  kind='حساب'))

# ---- 252-B ----
a = 0.1071; K = (a/2)**2/(1 - a)**2
L.append(XQ('252-B',
  ('يتفكك يوديد الهيدروجين عند 327 °C: 2 HI(g) ⇌ H₂(g) + I₂(g). وُجد أن 10.71% منه يتفكك سواء كان تركيزه الابتدائي 1.0 mol/dm³ أو 0.5 mol/dm³.',
   'Hydrogen iodide dissociates at 327 °C: 2 HI(g) ⇌ H₂(g) + I₂(g). 10.71% of it dissociates whether its initial concentration is 1.0 mol/dm³ or 0.5 mol/dm³.'),
  ('كيف يمكن ذلك، وما قيمة ثابت الاتزان؟', 'How is this possible, and what is the equilibrium constant?'),
  P('عدد المولات لا يتغير فـ K لا يعتمد على الحجم · Δn = 0', f'K = {sci(K)}'),
  [(P('عدد المولات لا يتغير فـ K لا يعتمد على الحجم · Δn = 0', f'K = {sci((a/2)/(1 - a))}'), 'كُتب K دون الأسس: $[\\text{H}_2]/[\\text{HI}]$ بدل $[\\text{H}_2][\\text{I}_2]/[\\text{HI}]^2$.'),
   (P('لأن الضغط ثابت · constant pressure', f'K = {sci(K)}'), 'ثبات الضغط لا يفسر ذلك؛ السبب أن مجموع الأسس في البسط يساوي المقام (Δn = 0) فتُختصر الحجوم.'),
   (P('عدد المولات لا يتغير فـ K لا يعتمد على الحجم · Δn = 0', f'K = {sci(a**2/(1 - a)**2)}'), 'استُعمل [H₂] = $c_0\\alpha$ بدل $c_0\\alpha/2$.')],
  ['[HI] = $c_0(1 - \\alpha)$، [H₂] = [I₂] = $c_0\\alpha/2$ ⇒ $K = \\dfrac{(c_0\\alpha/2)^2}{c_0^2(1 - \\alpha)^2} = \\dfrac{(\\alpha/2)^2}{(1 - \\alpha)^2}$: $c_0$ يُختصر.',
   f'$K = (0.05355)^2/(0.8929)^2 = {latex(K)}$ (بلا وحدة)، فدرجة التفكك لا تعتمد على التركيز.',
   'الكتلة المولية المتوسطة تبقى 128 g/mol في الحالتين لأن عدد المولات لا يتغير.'],
  kind='استنتاج'))

# ---- 253-A ----
a = 44/34.3 - 1
L.append(XQ('253-A',
  ('في مصنع بروبين يتفكك البروبان حراريًا: C₃H₈(g) ⇌ C₃H₆(g) + H₂(g). الكتلة المولية المتوسطة لمزيج الاتزان عند 800 K تساوي 34.3 g/mol. لا يُعرف حجم الخزان ولا الكمية الابتدائية.',
   'In a propene plant propane is cracked thermally: C₃H₈(g) ⇌ C₃H₆(g) + H₂(g). The average molar mass of the equilibrium mixture at 800 K is 34.3 g/mol. Neither the tank volume nor the initial amount is known.'),
  ('ما درجة تفكك البروبان، وما الذي لا يمكن حسابه من هذه المعطيات؟', 'What is the degree of dissociation of propane, and what cannot be calculated from these data?'),
  P(f'α = {pc(a)}', 'لا يمكن حساب K ولا الكمية الابتدائية · K and n₀ cannot be found'),
  [(P(f'α = {pc(a)}', f'K = {g(a**2/(1 - a))} mol/dm³'), 'حُسب K بافتراض تركيز ابتدائي 1 mol/dm³، وهو غير معطى؛ K يحتاج تركيزًا.'),
   (P(f'α = {pc(1 - 34.3/44)}', 'لا يمكن حساب K ولا الكمية الابتدائية · K and n₀ cannot be found'), 'حُسب $\\alpha = 1 - \\bar{M}/M_0$ بدل $M_0/\\bar{M} - 1$.'),
   (P(f'α = {pc(a)}', 'هذه الدرجة الوحيدة الممكنة عند 800 K · the only possible α at 800 K'), 'درجة التفكك تتغير بتغير التركيز عند درجة الحرارة نفسها (Δn ≠ 0).')],
  [MASS + f' $1 + \\alpha = 44/34.3 = {g(1 + a, 4)}$ ⇒ $\\alpha = {pc(a)}$.',
   f'تركيب الاتزان: C₃H₈ $= (1 - \\alpha)/(1 + \\alpha) = {pc((1 - a)/(1 + a))}$، وC₃H₆ = H₂ $= {pc(a/(1 + a))}$.',
   'K يحتاج تراكيز (mol/dm³)، ولا يُعرف الحجم ولا الكمية، فلا يُحسب K ولا $n_0$؛ وتغيّر التركيز يغيّر $\\alpha$ عند 800 K نفسها.'],
  kind='استنتاج'))

# ---- 253-B ----
L.append(XQ('253-B',
  ('في وحدة إنتاج حمض الكبريتيك يتفكك ثالث أكسيد الكبريت عند 1170 K: 2 SO₃(g) ⇌ 2 SO₂(g) + O₂(g). الكتلة المولية المتوسطة لمزيج الاتزان 64 g/mol.',
   'In a sulfuric acid unit sulfur trioxide dissociates at 1170 K: 2 SO₃(g) ⇌ 2 SO₂(g) + O₂(g). The average molar mass of the equilibrium mixture is 64 g/mol.'),
  ('ما التركيب بالنسبة المئوية لكمية المادة في مزيج الاتزان، وما درجة التفكك؟', 'What is the percentage by amount of substance composition of the equilibrium mixture, and the degree of dissociation?'),
  P('SO₃ 40%', 'SO₂ 40%', 'O₂ 20%', 'α = 50%'),
  [(P('SO₃ 50%', 'SO₂ 50%', 'O₂ 0%', 'α = 50%'), 'أُهمل O₂ الناتج وعُدّت النسبة على أساس كمية SO₃ الابتدائية.'),
   (P('SO₃ 60%', 'SO₂ 27%', 'O₂ 13%', 'α = 25%'), 'استُعمل $n/n_0 = 1 + \\alpha$ بدل $1 + \\alpha/2$.'),
   (P('SO₃ 20%', 'SO₂ 40%', 'O₂ 40%', 'α = 50%'), 'بُدّلت نسبتا SO₃ وO₂.')],
  [MASS + ' $n/n_0 = 80/64 = 1.25 = 1 + \\alpha/2$ ⇒ $\\alpha = 0.50$.',
   'لكل 1 mol SO₃: يبقى 0.50، وينتج SO₂ 0.50 وO₂ 0.25، والمجموع 1.25.',
   'SO₃ $0.50/1.25 = 40\\%$، SO₂ 40%، O₂ 20%. (لا يمكن حساب K لأن التركيز غير معروف.)'],
  order='shuffle'))

# ---- 254-A ----
c0 = 0.50; a = (78/75.21 - 1)/2; K = (3*c0*a)**3/(c0*(1 - a))
L.append(XQ('254-A',
  ('في تجربة عند درجة حرارة عالية يتفكك البنزين: C₆H₆(g) ⇌ 3 C₂H₂(g). التركيز الابتدائي للبنزين 0.50 mol/dm³، والكتلة المولية المتوسطة لمزيج الاتزان 75.21 g/mol.',
   'In a high-temperature experiment benzene dissociates: C₆H₆(g) ⇌ 3 C₂H₂(g). The initial benzene concentration is 0.50 mol/dm³ and the average molar mass of the equilibrium mixture is 75.21 g/mol.'),
  ('ما نسبة الأسيتيلين في مزيج الاتزان، وما ثابت الاتزان، وماذا يحدث لـ $\\bar{M}$ إذا زاد التركيز الابتدائي؟', 'What is the percentage of acetylene in the equilibrium mixture, the equilibrium constant, and what happens to $\\bar{M}$ if the initial concentration increases?'),
  P(f'C₂H₂ {pc(3*a/(1 + 2*a))}', f'K = {sci(K)} mol²/dm⁶', '$\\bar{M}$ يزداد · increases'),
  [(P(f'C₂H₂ {pc(3*a/(1 + 2*a))}', f'K = {sci(K)} mol²/dm⁶', '$\\bar{M}$ يقل · decreases'), 'زيادة التركيز تزيح الاتزان نحو عدد مولات أقل (البنزين)، فيقل التفكك ويزداد $\\bar{M}$.'),
   (P(f'C₂H₂ {pc(3*a/(1 + 2*a))}', f'K = {sci(3*c0*a/(c0*(1 - a)))}', '$\\bar{M}$ يزداد · increases'), 'كُتب K دون الأس 3 لتركيز الأسيتيلين.'),
   (P(f'C₂H₂ {pc(3*(78/75.21 - 1)/(1 + 2*(78/75.21 - 1)))}', f'K = {sci((3*c0*(78/75.21 - 1))**3/(c0*(2 - 78/75.21)))} mol²/dm⁶', '$\\bar{M}$ يزداد · increases'), 'استُعمل $n/n_0 = 1 + \\alpha$ بدل $1 + 2\\alpha$.')],
  [MASS + f' $1 + 2\\alpha = 78/75.21 = {g(78/75.21, 5)}$ ⇒ $\\alpha = {g(a)}$.',
   f'C₂H₂: $3\\alpha/(1 + 2\\alpha) = {pc(3*a/(1 + 2*a))}$، والبنزين ${pc((1 - a)/(1 + 2*a))}$.',
   f'$[\\text{{C}}_2\\text{{H}}_2] = 3\\times0.50\\times{g(a)} = {g(3*c0*a)}$، و$[\\text{{C}}_6\\text{{H}}_6] = {g(c0*(1 - a))}$ ⇒ $K = {g(3*c0*a)}^3/{g(c0*(1 - a))} = {latex(K)}\\ \\text{{mol}}^2/\\text{{dm}}^6$.',
   'زيادة التركيز تزيح الاتزان نحو الجهة الأقل مولات (البنزين)، فيقل $\\alpha$ ويزداد $\\bar{M}$.'],
  kind='تحليل'))

# ---- 254-B (شكل) ----
FIG = '2-09-n2o4-molar-mass.png'
curve_png(IMGDIR + FIG, [('', [(x/10, 92/(1 + x/10)) for x in range(0, 11)], '#1f6fb2')], (0, 1), (40, 95), 0.1, 5,
          'Degree of dissociation of N₂O₄, α', 'Average molar mass (g/mol)')
c0 = 0.40; a = 92/50 - 1; K = (2*c0*a)**2/(c0*(1 - a))
L.append(XQ('254-B',
  ('يتفكك رباعي أكسيد ثنائي النيتروجين: N₂O₄(g) ⇌ 2 NO₂(g). يبيّن الشكل الكتلة المولية المتوسطة للمزيج بدلالة درجة التفكك. في تجربة كان التركيز الابتدائي 0.40 mol/dm³ والكتلة المولية المتوسطة عند الاتزان 50.0 g/mol.',
   'Dinitrogen tetroxide dissociates: N₂O₄(g) ⇌ 2 NO₂(g). The figure shows the average molar mass of the mixture versus the degree of dissociation. In one run the initial concentration was 0.40 mol/dm³ and the equilibrium average molar mass was 50.0 g/mol.'),
  ('ما نسبة NO₂ في مزيج الاتزان، وما ثابت الاتزان؟', 'What is the percentage of NO₂ in the equilibrium mixture, and the equilibrium constant?'),
  P(f'NO₂ {pc(2*a/(1 + a))}', f'K = {g(K)} mol/dm³'),
  [(P(f'NO₂ {pc(a)}', f'K = {g(K)} mol/dm³'), 'عُدّت درجة التفكك نفسها نسبة NO₂ في المزيج.'),
   (P(f'NO₂ {pc(2*a/(1 + a))}', f'K = {g(2*c0*a/(c0*(1 - a)))}'), 'كُتب K دون تربيع [NO₂].'),
   (P(f'NO₂ {pc(2*(1 - 50/92)/(2 - 50/92))}', f'K = {g((2*c0*(1 - 50/92))**2/(c0*50/92))} mol/dm³'), 'حُسب $\\alpha = 1 - \\bar{M}/M_0$ بدل $M_0/\\bar{M} - 1$.')],
  [MASS + f' $1 + \\alpha = 92/50.0 = 1.84$ ⇒ $\\alpha = {g(a)}$ (كما يُقرأ من الشكل).',
   f'NO₂: $2\\alpha/(1 + \\alpha) = {pc(2*a/(1 + a))}$، وN₂O₄ ${pc((1 - a)/(1 + a))}$.',
   f'$[\\text{{NO}}_2] = 2\\times0.40\\times{g(a)} = {g(2*c0*a)}$، $[\\text{{N}}_2\\text{{O}}_4] = {g(c0*(1 - a))}$ ⇒ $K = {g(2*c0*a)}^2/{g(c0*(1 - a))} = {g(K)}\\ \\text{{mol/dm}}^3$.'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'منحنى متناقص للكتلة المولية المتوسطة لمزيج N₂O₄ وNO₂ من 92 g/mol عند درجة تفكك صفر إلى 46 g/mol عند درجة تفكك 1'}],
  order='asc'))

# ---- 255-A ----
x = (25.29 - 17*0.176 - 2*0.824)/26; h = 0.824 - x; N0 = x + 0.088; H0 = h + 0.264
L.append(XQ('255-A',
  ('في وحدة هابر تجريبية يحتوي مزيج الاتزان عند درجة حرارة $T$ على 17.6% أمونيا بالحجم، وكتلته المولية المتوسطة 25.29 g/mol (N₂ + 3 H₂ ⇌ 2 NH₃).',
   'In a pilot Haber unit the equilibrium mixture at temperature $T$ contains 17.6% ammonia by volume and has an average molar mass of 25.29 g/mol (N₂ + 3 H₂ ⇌ 2 NH₃).'),
  ('بأي نسبة كمية مادة خُلط النيتروجين والهيدروجين، وما نسبة تحوّل كل منهما؟', 'In what amount ratio were nitrogen and hydrogen mixed, and what fraction of each was converted?'),
  P(f'N₂ : H₂ = {g(N0/H0, 2)} : 1', f'N₂ {pc(0.088/N0)}', f'H₂ {pc(0.264/H0)}'),
  [(P('N₂ : H₂ = 1 : 3', f'N₂ {pc(0.088/N0)}', f'H₂ {pc(0.264/H0)}'), 'افتُرضت النسبة الحسابية 1 : 3 دون حسابها من الكتلة المولية.'),
   (P(f'N₂ : H₂ = {g(N0/H0, 2)} : 1', f'N₂ {pc(0.088/N0)}', f'H₂ {pc(0.088/N0)}'), 'افتُرض أن نسبة التحوّل واحدة للمتفاعلين، وهذا يصح فقط عند الخلط بالنسبة الحسابية 1 : 3.'),
   (P(f'N₂ : H₂ = {g(N0/H0, 2)} : 1', f'N₂ {pc(0.176/N0)}', f'H₂ {pc(0.264/H0)}'), 'عُدّ كل جزيء NH₃ يستهلك جزيء N₂ كاملًا (بدل نصف جزيء).')],
  ['لكل 1 mol من مزيج الاتزان: NH₃ 0.176، وN₂ $x$، وH₂ $0.824 - x$.',
   f'$17\\times0.176 + 28x + 2(0.824 - x) = 25.29$ ⇒ $x = {g(x)}$ وH₂ $= {g(h)}$.',
   f'تكوّن 0.176 NH₃ من 0.088 N₂ و0.264 H₂ ⇒ الابتدائي: N₂ ${g(N0)}$ وH₂ ${g(H0)}$ ⇒ النسبة ${g(N0/H0, 2)} : 1$.',
   f'التحوّل: N₂ $0.088/{g(N0)} = {pc(0.088/N0)}$، وH₂ $0.264/{g(H0)} = {pc(0.264/H0)}$. (K لا يُحسب دون تركيز.)'],
  kind='تحليل'))

# ---- 255-B ----
L.append(XQ('255-B',
  ('في محوّل حفّاز لمصنع حمض الكبريتيك يحتوي مزيج الاتزان (2 SO₂ + O₂ ⇌ 2 SO₃) عند درجة حرارة $T$ على 40.0% SO₃ بالحجم، وكتلته المولية المتوسطة 60.80 g/mol.',
   'In the catalytic converter of a sulfuric acid plant the equilibrium mixture (2 SO₂ + O₂ ⇌ 2 SO₃) at temperature $T$ contains 40.0% SO₃ by volume and has an average molar mass of 60.80 g/mol.'),
  ('بأي نسبة خُلط SO₂ وO₂، وما نسبة تحوّل كل منهما؟', 'In what ratio were SO₂ and O₂ mixed, and what fraction of each was converted?'),
  P('SO₂ : O₂ = 7 : 5', 'SO₂ 57.1%', 'O₂ 40.0%'),
  [(P('SO₂ : O₂ = 1 : 1', 'SO₂ 57.1%', 'O₂ 40.0%'), 'عُدّت كميات SO₂ وO₂ في مزيج الاتزان (0.30 و0.30) كمياتٍ ابتدائية.'),
   (P('SO₂ : O₂ = 7 : 5', 'SO₂ 40.0%', 'O₂ 57.1%'), 'بُدّلت نسبتا التحوّل.'),
   (P('SO₂ : O₂ = 7 : 4', 'SO₂ 57.1%', 'O₂ 50.0%'), 'عُدّ O₂ المتفاعل مساويًا لـ SO₃ المتكوّن (0.40) بدل نصفه.')],
  ['لكل 1 mol من مزيج الاتزان: SO₃ 0.40، وSO₂ $s$، وO₂ $0.60 - s$: $80\\times0.40 + 64s + 32(0.60 - s) = 60.80$ ⇒ $s = 0.30$.',
   'تكوّن 0.40 SO₃ من 0.40 SO₂ و0.20 O₂ ⇒ الابتدائي: SO₂ 0.70 وO₂ 0.50، أي 7 : 5.',
   'التحوّل: SO₂ $0.40/0.70 = 57.1\\%$، وO₂ $0.20/0.50 = 40.0\\%$.'],
  kind='تحليل'))

# ---- 256-A ----
r = 86/20.48; a = (r - 1)/4; c0 = 0.1895/r; hx, bz, h2 = c0*(1 - a), c0*a, 4*c0*a; K = bz*h2**4/hx
L.append(XQ('256-A',
  ('في وحدة إصلاح حفّازي يتحول الهكسان إلى بنزين: C₆H₁₄(g) ⇌ C₆H₆(g) + 4 H₂(g). في مزيج الاتزان التركيز الكلي للجزيئات 0.1895 mol/dm³ والكتلة المولية المتوسطة 20.48 g/mol (كان في الوعاء هكسان فقط في البداية).',
   'In a catalytic reforming unit hexane is converted to benzene: C₆H₁₄(g) ⇌ C₆H₆(g) + 4 H₂(g). In the equilibrium mixture the total concentration of molecules is 0.1895 mol/dm³ and the average molar mass is 20.48 g/mol (initially only hexane was present).'),
  ('ما نسبة تفكك الهكسان، وما ثابت الاتزان؟', 'What percentage of hexane dissociates, and what is the equilibrium constant?'),
  P(f'α = {pc(a)}', f'K = {sci(K)} mol⁴/dm¹²'),
  [(P(f'α = {pc((r - 1)/5)}', f'K = {sci((c0*(r - 1)/5*1)*(4*c0*(r - 1)/5)**4/(c0*(1 - (r - 1)/5)))} mol⁴/dm¹²'), 'استُعمل $n/n_0 = 1 + 5\\alpha$ (عُدّت النواتج الخمسة زيادةً كلها دون طرح جزيء الهكسان).'),
   (P(f'α = {pc(a)}', f'K = {sci(bz*h2/hx)}'), 'كُتب K دون الأس 4 لتركيز H₂.'),
   (P(f'α = {pc(a)}', f'K = {sci((0.1895*a)*(4*0.1895*a)**4/(0.1895*(1 - a)))} mol⁴/dm¹²'), 'عُدّ التركيز الكلي (0.1895) تركيزًا ابتدائيًا للهكسان.')],
  [MASS + f' $n/n_0 = 86/20.48 = {g(r, 4)} = 1 + 4\\alpha$ ⇒ $\\alpha = {g(a, 3)}$ أي ${pc(a)}$.',
   f'$c_0 = 0.1895/{g(r, 4)} = {g(c0, 4)}\\ \\text{{mol/dm}}^3$ ⇒ [C₆H₁₄] = {g(hx)}، [C₆H₆] = {g(bz)}، [H₂] = {g(h2)}.',
   f'$K = \\dfrac{{[\\text{{C}}_6\\text{{H}}_6][\\text{{H}}_2]^4}}{{[\\text{{C}}_6\\text{{H}}_{{14}}]}} = {latex(K)}\\ \\text{{mol}}^4/\\text{{dm}}^{{12}}$.'],
  order='asc'))

# ---- 256-B ----
a = 17/12.92 - 1; c0 = 2.13/(1 + a); nh3, n2, h2 = c0*(1 - a), c0*a/2, 1.5*c0*a; K = n2*h2**3/nh3**2
L.append(XQ('256-B',
  ('تتفكك الأمونيا عند 300 °C: 2 NH₃(g) ⇌ N₂(g) + 3 H₂(g). في مزيج الاتزان الكتلة المولية المتوسطة 12.92 g/mol، والتركيز الكلي للجزيئات 2.13 mol/dm³.',
   'Ammonia dissociates at 300 °C: 2 NH₃(g) ⇌ N₂(g) + 3 H₂(g). In the equilibrium mixture the average molar mass is 12.92 g/mol and the total concentration of molecules is 2.13 mol/dm³.'),
  ('ما نسبة تفكك الأمونيا، وما ثابت الاتزان؟', 'What percentage of ammonia dissociates, and what is the equilibrium constant?'),
  P(f'α = {pc(a)}', f'K = {g(K)} mol²/dm⁶'),
  [(P(f'α = {pc(a/2)}', f'K = {g((c0*a/4)*(0.75*c0*a)**3/(c0*(1 - a/2))**2)} mol²/dm⁶'), 'استُعمل $n/n_0 = 1 + 2\\alpha$ (عُدّت النواتج الأربعة زيادةً لكل جزيء NH₃).'),
   (P(f'α = {pc(a)}', f'K = {g(n2*h2/nh3)}'), 'كُتب K دون الأسس.'),
   (P(f'α = {pc(1 - 12.92/17)}', f'K = {g((2.13/(2 - 12.92/17)*(1 - 12.92/17)/2)*(1.5*2.13/(2 - 12.92/17)*(1 - 12.92/17))**3/(2.13/(2 - 12.92/17)*12.92/17)**2)} mol²/dm⁶'), 'حُسب $\\alpha = 1 - \\bar{M}/M_0$ بدل $M_0/\\bar{M} - 1$.')],
  [MASS + f' $n/n_0 = 17/12.92 = {g(1 + a, 4)} = 1 + \\alpha$ ⇒ $\\alpha = {pc(a)}$ (لكل 2 NH₃ ← 4 جزيئات: زيادة جزيء لكل NH₃).',
   f'$c_0 = 2.13/{g(1 + a, 4)} = {g(c0, 4)}$ ⇒ [NH₃] = {g(nh3)}، [N₂] = {g(n2)}، [H₂] = {g(h2)}.',
   f'$K = [\\text{{N}}_2][\\text{{H}}_2]^3/[\\text{{NH}}_3]^2 = {g(K)}\\ \\text{{mol}}^2/\\text{{dm}}^6$.'],
  order='asc'))

# ---- 257 (A+B) ----
xA = 1/3; dA = 1 - (32/3)/16; ksi = dA/2          # 10.67 = 32/3
xB = 1/3; dB = 1/12                               # 42.67 = 128/3 و46.55 ≈ 128/3 × 12/11
L.append(XQ('257',
  ('يسخّن مختبر خليطين حتى الاتزان، ويقيس الكتلة المولية المتوسطة قبل التسخين وبعده (الجدول): (1) نيتروجين وهيدروجين يتكون منهما NH₃، (2) ثاني أكسيد الكبريت وأكسجين يتكون منهما SO₃.',
   'A laboratory heats two mixtures to equilibrium and measures the average molar mass before and after (table): (1) nitrogen and hydrogen forming NH₃; (2) sulfur dioxide and oxygen forming SO₃.'),
  ('ما نسبة تحوّل الهيدروجين في (1)، ونسبة تحوّل SO₂ في (2)؟', 'What fraction of hydrogen is converted in (1), and of SO₂ in (2)?'),
  P(f'(1) H₂ {pc(3*ksi/(1 - xA))}', f'(2) SO₂ {pc(2*dB/xB)}'),
  [(P(f'(1) H₂ {pc(ksi/xA)}', f'(2) SO₂ {pc(dB/(1 - xB))}'), 'هذه نسبة تحوّل N₂ في (1) وO₂ في (2).'),
   (P(f'(1) H₂ {pc(dA/(1 - xA))}', f'(2) SO₂ {pc(dB/xB)}'), 'عُدّ النقص في عدد المولات مساويًا لكمية H₂ (أو SO₂) المتفاعلة مباشرة.'),
   (P(f'(1) H₂ {pc(dA)}', f'(2) SO₂ {pc(dB)}'), 'عُدّت نسبة النقص في عدد المولات نسبةَ التحوّل.')],
  [MASS + ' فـ $n_2/n_1 = \\bar{M}_1/\\bar{M}_2$.',
   f'(1) $28x + 2(1 - x) = 10.67$ ⇒ N₂ $= 1/3$ وH₂ $= 2/3$؛ $n_2/n_1 = 10.67/16.00 = {g(1 - dA, 4)}$ ⇒ النقص ${g(dA, 3)} = 2\\xi$ ⇒ N₂ المتفاعل ${g(ksi, 3)}$ وH₂ ${g(3*ksi, 3)}$ ⇒ H₂ ${pc(3*ksi/(1 - xA))}$ (وN₂ ${pc(ksi/xA)}$).',
   f'(2) $64x + 32(1 - x) = 42.67$ ⇒ SO₂ $= 1/3$ وO₂ $= 2/3$؛ $n_2/n_1 = 42.67/46.55 = {g(1 - dB, 4)}$ ⇒ النقص ${g(dB, 3)}$ = O₂ المتفاعل ⇒ SO₂ المتفاعل ${g(2*dB, 3)}$ ⇒ ${pc(2*dB/xB)}$ (وO₂ ${pc(dB/(1 - xB))}$).'],
  stimulus={'headers': ['الخليط · Mixture', '$\\bar{M}$ قبل · before (g/mol)', '$\\bar{M}$ بعد · after (g/mol)'],
            'rows': [['1: N₂ + H₂', '10.67', '16.00'], ['2: SO₂ + O₂', '42.67', '46.55']]}))

write('../questions/2-9.json', 'اتزان الغازات', L)
