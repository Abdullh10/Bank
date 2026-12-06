# الجزء 1، الدرس 23: الاتزان الكيميائي I (167–179)، والدرس 24: الاتزان الكيميائي II (180–184)
from qlib import *
L23, L24 = [], []
g = sig
two = lambda a, la, b, lb: f'{la}: {a} · {lb}: {b}'
KD = 'ثابت الاتزان $K = \\dfrac{[\\text{النواتج}]^{\\text{المعاملات}}}{[\\text{المتفاعلات}]^{\\text{المعاملات}}}$ بالتراكيز عند الاتزان. '
def kq(L, ref, ar, en, ans, w, expl, **k):
    L.append(NQ(ref, ar, en, ans, '', w, KD + expl, **k))
def cq(L, ref, ar, en, c, w, expl, **k):
    L.append(choice(ref, ar, en, c, w, expl, **{'level': 'تطبيق', 'kind': 'حساب', **k}))

kq(L23, '23.167-A', 'في الاتزان A + B ⇌ C كان التركيز الابتدائي لكل من A وB هو 3.0 mol/dm³، وتحوّل 10% من A. ما قيمة ثابت الاتزان؟', 'The initial concentration of both A and B is 3.0 mol/dm³ and 10% of A is transformed in the equilibrium A + B ⇌ C. What is the value of the equilibrium constant?', 0.3/2.7**2,
  [(0.3/9, 'استُعملت التراكيز الابتدائية بدل تراكيز الاتزان.'), (2.7**2/0.3, 'قُلب الكسر (المتفاعلات في البسط).'), (0.3/(2*2.7), 'جُمع تركيزا المتفاعلين بدل ضربهما.')],
  'يتحول $0.30\\ \\text{mol/dm}^3$: $[A] = [B] = 2.7$، $[C] = 0.30$؛ $K = \\dfrac{0.30}{2.7\\times2.7} = 0.041$.', diff='سهل')
kq(L23, '23.167-B', 'في الاتزان A + B ⇌ C كان التركيز الابتدائي لكل من A وB هو 2.0 mol/dm³، وتحوّل 20% من A. ما قيمة ثابت الاتزان؟', 'The initial concentration of both A and B is 2.0 mol/dm³ and 20% of A is transformed in A + B ⇌ C. What is the value of the equilibrium constant?', 0.4/1.6**2,
  [(0.4/4, 'استُعملت التراكيز الابتدائية.'), (1.6**2/0.4, 'قُلب الكسر.'), (0.2/0.8**2, 'استُعملت النسبة 20% كأنها تركيز.')],
  '$[A] = [B] = 1.6$، $[C] = 0.40$؛ $K = 0.40/1.6^2 = 0.16$.', diff='سهل')
kq(L23, '23.167-C', 'في الاتزان A ⇌ B + C كان التركيز الابتدائي لـ A هو 0.50 mol/dm³ وتفكك نصفه. ما قيمة ثابت الاتزان؟', 'The initial concentration of A is 0.5 mol/dm³ and half of A is transformed in A ⇌ B + C. What is the value of the equilibrium constant?', 0.25,
  [(4.0, 'قُلب الكسر.'), (1.0, 'افتُرض أن K = 1 لأن التحول 50%.'), (0.125, 'قُسم على التركيز الابتدائي 0.50.')],
  '$[A] = [B] = [C] = 0.25$؛ $K = \\dfrac{0.25\\times0.25}{0.25} = 0.25$.', diff='سهل')
kq(L23, '23.168-B', 'في الاتزان A + B ⇌ C كان التركيز الابتدائي لـ A هو 3.0 mol/dm³ ولـ B هو 2.0 mol/dm³، وتحوّل 20% من A. ما قيمة ثابت الاتزان؟', 'The initial concentration of A is 3.0 mol/dm³, that of B is 2.0 mol/dm³ and 20% of A is transformed in A + B ⇌ C. What is the value of the equilibrium constant?', 0.6/(2.4*1.4),
  [(0.4/(2.6*1.6), 'حُسب التحول من B بدل A.'), (0.6/6, 'استُعملت التراكيز الابتدائية.'), (0.6/(2.4*2.0), 'لم يُطرح المتحول من B.')],
  'يتحول $0.20\\times3.0 = 0.60$: $[A] = 2.4$، $[B] = 1.4$، $[C] = 0.60$؛ $K = 0.60/(2.4\\times1.4) = 0.18$.')
kq(L23, '23.169-A', 'في الاتزان A + 2 B ⇌ C كان التركيز الابتدائي لكل من A وB هو 3.0 mol/dm³، وتحوّل 10% من A. ما قيمة ثابت الاتزان؟', 'The initial concentration of both A and B is 3.0 mol/dm³ and 10% of A is transformed in A + 2 B ⇌ C. What is the value of the equilibrium constant?', 0.3/(2.7*2.4**2),
  [(0.3/(2.7*2.7**2), 'لم يُضرب التحول في 2 عند طرحه من B.'), (0.3/(2.7*2.4), 'لم يُرفع [B] إلى الأس 2.'), (0.3/(2.7*(2*2.4)), 'ضُرب [B] في 2 بدل تربيعه.')],
  'يتحول $0.30$ من A و$0.60$ من B: $[A] = 2.7$، $[B] = 2.4$، $[C] = 0.30$؛ $K = \\dfrac{0.30}{2.7\\times2.4^2} = 0.019$.')
kq(L23, '23.169-B', 'في الاتزان A + 3 B ⇌ C كان التركيز الابتدائي لكل من A وB هو 1.0 mol/dm³، وتحوّل 15% من A. ما قيمة ثابت الاتزان؟', 'The initial concentration of both A and B is 1.0 mol/dm³ and 15% of A is transformed in A + 3 B ⇌ C. What is the value of the equilibrium constant?', 0.15/(0.85*0.55**3),
  [(0.15/(0.85*0.85**3), 'لم يُضرب التحول في 3 عند طرحه من B.'), (0.15/(0.85*0.55), 'لم يُرفع [B] إلى الأس 3.'), (0.15/(0.85*3*0.55), 'ضُرب [B] في 3 بدل رفعه للأس.')],
  '$[A] = 0.85$، $[B] = 1.0 - 0.45 = 0.55$، $[C] = 0.15$؛ $K = \\dfrac{0.15}{0.85\\times0.55^3} = 1.06$.', diff='صعب')
kq(L23, '23.169-C', 'في الاتزان A ⇌ B + 4 C كان التركيز الابتدائي لـ A هو 2.0 mol/dm³ وتفكك نصفه. ما قيمة ثابت الاتزان؟', 'The initial concentration of A is 2.0 mol/dm³ and half of A is transformed in A ⇌ B + 4 C. What is the value of the equilibrium constant?', 256,
  [(4.0, 'لم يُرفع [C] إلى الأس 4.'), (1.0, 'افتُرض أن [C] = 1.0 (أُهمل المعامل 4).'), (16.0, 'رُفع [C] إلى الأس 2 بدل 4.')],
  '$[A] = 1.0$، $[B] = 1.0$، $[C] = 4\\times1.0 = 4.0$؛ $K = \\dfrac{1.0\\times4.0^4}{1.0} = 256$.')
cq(L23, '23.170-B', 'في الاتزان A + 3 B ⇌ 2 C كانت تراكيز الاتزان: [A] = 0.5، [B] = 1.5، [C] = 3.0 mol/dm³. ما قيمة K والتركيزان الابتدائيان لـ A وB؟', 'In A + 3 B ⇌ 2 C the equilibrium concentrations are [A] = 0.5, [B] = 1.5, [C] = 3.0 mol/dm³. What is K and the initial concentrations?',
  'K = 5.33 · [A]₀ = 2.0 · [B]₀ = 6.0 mol/dm³', [('K = 4.00 · [A]₀ = 2.0 · [B]₀ = 6.0 mol/dm³', 'لم تُرفع التراكيز إلى أسس المعاملات: $3.0/(0.5\\times1.5)$.'), ('K = 5.33 · [A]₀ = 3.5 · [B]₀ = 10.5 mol/dm³', 'أُضيف تركيز C كاملًا بدل نصفه إلى A.'), ('K = 0.188 · [A]₀ = 2.0 · [B]₀ = 6.0 mol/dm³', 'قُلب الكسر.')],
  KD + '$K = \\dfrac{3.0^2}{0.5\\times1.5^3} = 5.33$. تكوّن $3.0$ من C فاستُهلك $1.5$ من A و$4.5$ من B: $[A]_0 = 2.0$ و$[B]_0 = 6.0$.', level='تحليل', diff='صعب')
cq(L23, '23.170-C', 'في الاتزان A ⇌ B + 4 C كانت تراكيز الاتزان: [A] = 0.25، [B] = 0.75، [C] = 3.00 mol/dm³. ما قيمة K، وما النسبة المئوية لتفكك A؟', 'In A ⇌ B + 4 C the equilibrium concentrations are [A] = 0.25, [B] = 0.75, [C] = 3.00 mol/dm³. What is K and what percentage of A dissociated?',
  'K = 243 · 75%', [('K = 9.00 · 75%', 'لم يُرفع [C] إلى الأس 4.'), ('K = 243 · 25%', 'هذه نسبة A الباقية.'), ('K = 243 · 300%', 'قُسم [C] على [A] بدل استعمال [B].')],
  KD + '$K = \\dfrac{0.75\\times3.00^4}{0.25} = 243$. تفكك $0.75$ من A فكان $[A]_0 = 1.00$، والنسبة $75\\%$.', level='تحليل', diff='صعب')
cq(L23, '23.171-A', 'في الاتزان A + 2 B ⇌ C كانت تراكيز الاتزان كلها 0.5 mol/dm³ (ولم يكن C موجودًا في البداية). ما قيمة K، وأيهما تحوّله أكبر: A أم B؟', 'In the equilibrium A + 2 B ⇌ C all the equilibrium concentrations are 0.5 mol/dm³. What is K? Is the conversion of A or B greater?',
  'K = 4.0 · تحوّل B أكبر (66.7% مقابل 50%) · B', [('K = 4.0 · تحوّل A أكبر · A', 'A تحوّل 50% وB تحوّل 1.0 من 1.5 أي 66.7%.'), ('K = 2.0 · تحوّل B أكبر · B', 'لم يُرفع [B] إلى الأس 2.'), ('K = 4.0 · متساويان · Equal', 'B يُستهلك بضعف A لكن تركيزه الابتدائي ليس ضعف تركيز A.')],
  KD + '$K = \\dfrac{0.5}{0.5\\times0.5^2} = 4.0$. الابتدائي: $[A]_0 = 1.0$ (تحوّل 50%)، $[B]_0 = 0.5 + 1.0 = 1.5$ (تحوّل 66.7%).', level='تحليل', diff='صعب', kind='استنتاج')
K = 0.6**2/(2.7*8.1**3)
kq(L23, '23.172', 'يتحد النيتروجين والهيدروجين لتكوين الأمونيا في تفاعل متزن بإناء مغلق. بدأنا بتركيز 3.0 mol/dm³ نيتروجين و9.0 mol/dm³ هيدروجين، وكان التحول 10%. ما ثابت الاتزان؟ (N₂ + 3 H₂ ⇌ 2 NH₃)', 'Nitrogen and hydrogen combine to ammonia in an equilibrium reaction in a closed vessel. With 3.0 mol/dm³ initial nitrogen and 9.0 mol/dm³ initial hydrogen 10% conversion was measured. Calculate the equilibrium constant.', K,
  [(0.3**2/(2.7*8.1**3), 'عُدّ تركيز NH₃ مساويًا للمتحول من N₂ (0.30) لا ضعفه.'), (0.6/(2.7*8.1), 'لم تُرفع التراكيز إلى أسس المعاملات.'), (0.6**2/(2.7*8.1), 'لم يُرفع [H₂] إلى الأس 3.')],
  f'$[\\text{{N}}_2] = 2.7$، $[\\text{{H}}_2] = 8.1$، $[\\text{{NH}}_3] = 0.60$؛ $K = \\dfrac{{0.60^2}}{{2.7\\times8.1^3}} = {latex(K)}$.', diff='صعب')
kq(L23, '23.173', 'إناء مغلق فيه أول أكسيد الكربون وبخار الماء، تركيز كل منهما الابتدائي 5.0 mol/dm³. عند 830 °C يكون التحول 50% في التفاعل CO(g) + H₂O(g) ⇌ CO₂(g) + H₂(g). ما ثابت الاتزان؟', 'A closed tank contains carbon monoxide and water vapour, both in 5.0 mol/dm³ initial concentration. At 830 °C the conversion is 50% in CO(g) + H₂O(g) ⇌ CO₂(g) + H₂(g). What is K at 830 °C?', 1.0,
  [(0.5, 'عوملت نسبة التحول كأنها K.'), (2.5, 'كُتب تركيز واحد فقط في البسط.'), (0.25, 'استُعملت التراكيز الابتدائية في المقام.')],
  'كل التراكيز $2.5$: $K = \\dfrac{2.5\\times2.5}{2.5\\times2.5} = 1.0$.', diff='سهل')
K = 5.64**2/(0.12*5.28)
cq(L23, '23.174', 'إناء مغلق حجمه 1.00 dm³ فيه 2.94 mol من بخار اليود و8.1 mol من الهيدروجين. عند 445 °C يتكون 5.64 mol من يوديد الهيدروجين عند الاتزان. ما نسبة تحول اليود والهيدروجين، وما ثابت الاتزان؟ (H₂ + I₂ ⇌ 2 HI)', 'A closed tank of 1.00 dm³ contains 2.94 mol iodine vapour and 8.1 mol hydrogen gas. At 445 °C 5.64 mol hydrogen iodide is formed at equilibrium. What was the percentage conversion of iodine and hydrogen? Calculate K.',
  f'I₂: 95.9% · H₂: 34.8% · K = {g(K)}', [(f'I₂: 192% · H₂: 69.6% · K = {g(K)}', 'عُدّ المتحول مساويًا لـ HI المتكوّن (5.64) لا نصفه.'), (f'I₂: 95.9% · H₂: 34.8% · K = {g(5.64/(0.12*5.28))}', 'لم يُرفع [HI] إلى الأس 2.'), (f'I₂: 95.9% · H₂: 34.8% · K = {g(5.64**2/(2.94*8.1))}', 'استُعملت التراكيز الابتدائية في المقام.')],
  KD + f'تفاعل $2.82\\ \\text{{mol}}$ من كل منهما: I₂ $2.82/2.94 = 95.9\\%$ وH₂ $2.82/8.1 = 34.8\\%$. يبقى $0.12$ I₂ و$5.28$ H₂: $K = \\dfrac{{5.64^2}}{{0.12\\times5.28}} = {g(K)}$.', level='تحليل', diff='صعب')
K = 0.81/(0.01*0.05)
cq(L23, '23.175', 'في إنتاج ثالث أكسيد الكبريت قيست تراكيز الاتزان: [SO₂] = 0.10، [O₂] = 0.05، [SO₃] = 0.90 mol/dm³. ما نسبة التحول (لـ SO₂) وثابت الاتزان؟ (2 SO₂ + O₂ ⇌ 2 SO₃)', 'In producing sulfur trioxide the following equilibrium concentrations were measured: [SO₂] = 0.10, [O₂] = 0.05, [SO₃] = 0.90 mol/dm³. Calculate the percentage of conversion and K. (2 SO₂ + O₂ ⇌ 2 SO₃)',
  f'90% · K = 1.62×10³', [('90% · K = 180', 'لم تُرفع التراكيز إلى الأس 2.'), ('9.0% · K = 1.62×10³', 'قُسم الباقي على المتحول.'), ('90% · K = 6.17×10⁻⁴', 'قُلب الكسر.')],
  KD + '$[\\text{SO}_2]_0 = 0.10 + 0.90 = 1.00$ فالتحول $90\\%$؛ $K = \\dfrac{0.90^2}{0.10^2\\times0.05} = 1.62\\times10^3$.', level='تحليل')
Ka = 0.0042**2/0.0958
kq(L23, '23.176', 'في محلول حمض الميثانويك HCOOH تركيزه 0.10 mol/dm³ يتأين 4.2% من الجزيئات عند 25 °C. ما ثابت تأين الحمض؟ (HCOOH + H₂O ⇌ HCOO⁻ + H₃O⁺)', 'In 0.10 mol/dm³ formic acid (HCOOH) solution 4.2% of the molecules dissociate to ions at 25 °C. Calculate the dissociation constant of formic acid.', Ka,
  [(0.0042**2/0.1, 'أُهمل نقص تركيز الحمض (قيمة تقريبية لا الدقيقة).'), (0.0042/0.0958, 'لم يُضرب تركيزا الأيونين.'), (0.042**2/0.958, 'عوملت 4.2% كأنها 0.042 mol/dm³.')],
  f'$[\\text{{H}}_3\\text{{O}}^+] = [\\text{{HCOO}}^-] = 0.042\\times0.10 = 4.2\\times10^{{-3}}$، و$[\\text{{HCOOH}}] = 0.0958$؛ $K_a = \\dfrac{{(4.2\\times10^{{-3}})^2}}{{0.0958}} = {latex(Ka)}$.')
Ka = 1.24e-3**2/(0.01 - 1.24e-3)
kq(L23, '23.177', 'في محلول حمض الميثانويك تركيزه 0.010 mol/dm³ كان تركيز أيون الأكسونيوم 1.24×10⁻³ mol/dm³. ما ثابت تأين الحمض؟', 'In 0.010 mol/dm³ formic acid solution the oxonium ion concentration is 1.24×10⁻³ mol/dm³. Calculate the dissociation constant of formic acid.', Ka,
  [(1.24e-3**2/0.01, 'أُهمل نقص تركيز الحمض.'), (1.24e-3/(0.01 - 1.24e-3), 'لم يُضرب تركيزا الأيونين.'), ((0.01 - 1.24e-3)/1.24e-3**2, 'قُلب الكسر.')],
  f'$[\\text{{HCOO}}^-] = 1.24\\times10^{{-3}}$، و$[\\text{{HCOOH}}] = 0.010 - 0.00124 = 8.76\\times10^{{-3}}$؛ $K_a = {latex(Ka)}$.')
kq(L23, '23.178', 'إناء حجمه 13.0 dm³ فيه 16.9 mol من الهكسان الحلقي C₆H₁₂. عند 727 °C يحدث الاتزان C₆H₁₂ ⇌ 3 C₂H₄ ويتفكك 50% من الهكسان الحلقي. ما ثابت الاتزان؟', 'A vessel of 13.0 dm³ contains 16.9 mol cyclohexane (C₆H₁₂). At 727 °C the equilibrium C₆H₁₂ ⇌ 3 C₂H₄ takes place and 50% of cyclohexane dissociates. What is K at 727 °C?', 1.95**3/0.65,
  [(0.65**3/0.65, 'لم يُضرب المتفكك في 3 لحساب [C₂H₄].'), (1.95/0.65, 'لم يُرفع [C₂H₄] إلى الأس 3.'), (25.35**3/8.45, 'استُعملت كميات المادة (mol) بدل التراكيز.')],
  '$c_0 = 16.9/13.0 = 1.30$؛ $[\\text{C}_6\\text{H}_{12}] = 0.65$ و$[\\text{C}_2\\text{H}_4] = 1.95$؛ $K = 1.95^3/0.65 = 11.4$.', diff='صعب')
c = 128.3/208.5/5
kq(L23, '23.179', 'إناء حجمه 5.0 dm³ فيه 128.3 g من خماسي كلوريد الفوسفور، سُخّن إلى 250 °C فتفكك نصفه إلى ثلاثي كلوريد الفوسفور والكلور. ما ثابت الاتزان؟ (PCl₅ ⇌ PCl₃ + Cl₂)', 'A 5.0 dm³ vessel containing 128.3 g phosphorus pentachloride is heated to 250 °C during which half of it dissociates to phosphorus trichloride and chlorine. What is K at this temperature?', c/2,
  [(128.3/208.5/2, 'استُعملت كمية المادة (mol) بدل التركيز.'), (c, 'استُعمل التركيز الابتدائي.'), ((c/2)**2, 'لم يُقسم على [PCl₅].')],
  f'$c_0 = (128.3/208.5)/5.0 = {g(c)}$؛ عند الاتزان كل التراكيز ${g(c/2)}$، فـ $K = \\dfrac{{{g(c/2)}^2}}{{{g(c/2)}}} = {g(c/2)}$.', diff='صعب')
write('../questions/1-23.json', 'التفاعلات العكسية: الاتزان الكيميائي I', L23)

# ======================= الدرس 24 =======================
cq(L24, '24.180-A', 'تركيز A الابتدائي 4.0 mol/dm³، ويتفكك وفق A ⇌ B + C في إناء مغلق ثابت الحجم، فكانت تراكيز المكونات الثلاثة عند الاتزان متساوية. ما نسبة تفكك A وثابت الاتزان؟', 'The initial concentration of A is 4.0 mol/dm³; it dissociates as A ⇌ B + C in a closed vessel of constant volume, and the three equilibrium concentrations are equal. Determine the percentage of dissociation of A and K.',
  '50% · K = 2.0', [('33.3% · K = 1.33', 'قُسم التركيز على 3 مكوّنات (4.0/3).'), ('50% · K = 1.0', 'افتُرض أن K = 1 لتساوي التراكيز؛ لكن البسط حاصل ضرب.'), ('50% · K = 4.0', 'لم يُقسم على [A].')],
  KD + '$4.0 - x = x$ فـ $x = 2.0$ (50%)؛ $K = \\dfrac{2.0\\times2.0}{2.0} = 2.0$.', level='تحليل')
cq(L24, '24.180-B', 'تركيز A الابتدائي 1.0 mol/dm³، ويتفكك وفق A ⇌ B + 3 C، فكان تركيز A عند الاتزان ثلاثة أضعاف تركيز C. ما نسبة التفكك وثابت الاتزان؟', 'The initial concentration of A is 1.0 mol/dm³; it dissociates as A ⇌ B + 3 C, and at equilibrium [A] is three times [C]. Determine the dissociation percentage of A and K.',
  '10% · K = 3.0×10⁻³', [('25% · K = 0.0156', 'أُهمل المعامل 3 لـ C (عُدّ [C] = x).'), ('10% · K = 0.0333', 'لم يُرفع [C] إلى الأس 3.'), ('10% · K = 333', 'قُلب الكسر.')],
  KD + '$1.0 - x = 3(3x)$ فـ $x = 0.10$ (10%): $[A] = 0.90$، $[B] = 0.10$، $[C] = 0.30$؛ $K = \\dfrac{0.10\\times0.30^3}{0.90} = 3.0\\times10^{-3}$.', level='تحليل', diff='صعب')
cq(L24, '24.181-A', 'في الاتزان A + 2 B ⇌ C مجموع تراكيز الجزيئات 7.0 mol/dm³، وتركيز A ضعف تركيز C، وتركيز B ضعف تركيز A. ما تراكيز الاتزان وثابته، وأيهما تحوّله أكبر؟', 'In A + 2 B ⇌ C the total concentration of molecules is 7.0 mol/dm³; [A] is twice [C] and [B] is twice [A]. Determine the equilibrium concentrations, K, and whether the conversion of A or B is greater.',
  '[A] = 2, [B] = 4, [C] = 1 · K = 0.0313 · متساويان (33.3%)', [('[A] = 2, [B] = 4, [C] = 1 · K = 0.125 · متساويان (33.3%)', 'لم يُرفع [B] إلى الأس 2.'), ('[A] = 2, [B] = 4, [C] = 1 · K = 0.0313 · B أكبر', '$[A]_0 = 3$ تحوّل منه 1، و$[B]_0 = 6$ تحوّل منه 2: النسبتان متساويتان.'), ('[A] = 2.33, [B] = 4.67, [C] = 0 · K = 0', 'أُهمل وجود C في المجموع.')],
  KD + '$C + 2C + 4C = 7.0$ فـ $[C] = 1.0$، $[A] = 2.0$، $[B] = 4.0$؛ $K = \\dfrac{1.0}{2.0\\times4.0^2} = 0.0313$. الابتدائي $[A]_0 = 3$ و$[B]_0 = 6$ (بنسبة المعاملات) فالتحول متساوٍ.', level='تحليل', diff='صعب', kind='استنتاج')
K = 0.6**2/(0.6*1.8**3)
cq(L24, '24.181-B', 'في الاتزان A + 3 B ⇌ 2 C مجموع تراكيز الجزيئات 3.0 mol/dm³، وكان A وB في البداية بالنسب الحسابية، وتركيز A عند الاتزان يساوي تركيز C. ما ثابت الاتزان ونسبة التحول؟', 'In A + 3 B ⇌ 2 C the total concentration of molecules is 3.0 mol/dm³; A and B were initially in stoichiometric proportion and [A] equals [C] at equilibrium. Determine K and the percentage of conversion.',
  f'K = {g(K)} · 33.3%', [(f'K = {g(0.6/(0.6*1.8**3))} · 33.3%', 'لم يُرفع [C] إلى الأس 2.'), (f'K = {g(K)} · 50%', 'حُسب التحول من تساوي [A] و[C] مباشرة.'), (f'K = {g(0.6**2/(0.6*1.8))} · 33.3%', 'لم يُرفع [B] إلى الأس 3.')],
  KD + f'$[A]_0 = a$، $[B]_0 = 3a$؛ تحوّل $x$: $a - x = 2x$ فـ $a = 3x$، والمجموع $2x + 6x + 2x = 3.0$ فـ $x = 0.30$: $[A] = 0.60$، $[B] = 1.80$، $[C] = 0.60$؛ $K = {g(K)}$، والتحول $x/a = 33.3\\%$.', level='تحليل', diff='صعب')
kq(L24, '24.182', 'إناء مغلق حجمه 5.0 dm³ فيه 546.0 g من الهكسان الحلقي، سُخّن إلى 727 °C فحدث الاتزان C₆H₁₂ ⇌ 3 C₂H₄، وكان تركيز الإيثيلين ثلاثة أضعاف تركيز الهكسان الحلقي. ما ثابت الاتزان؟', 'A closed vessel of 5.0 dm³ contains 546.0 g cyclohexane, heated to 727 °C: C₆H₁₂ ⇌ 3 C₂H₄. At equilibrium [C₂H₄] is triple [C₆H₁₂]. What is the equilibrium constant?', 1.95**3/0.65,
  [(1.95/0.65, 'لم يُرفع [C₂H₄] إلى الأس 3.'), (9.75**3/3.25, 'استُعملت كميات المادة (mol) بدل التراكيز.'), (0.975**3/0.325, 'افتُرض أن x = c₀/4.')],
  '$c_0 = (546.0/84)/5.0 = 1.30$؛ $3x = 3(1.30 - x)$ فـ $x = 0.65$ (تفكك 50%)؛ $K = 1.95^3/0.65 = 11.4$.', diff='صعب')
x = 2.5*7/59; c0 = 31*x/7; K = 27*x**5/(c0 - x)
cq(L24, '24.183', 'يتفكك الدوديكان وفق C₁₂H₂₆ ⇌ C₄H₁₀ + C₈H₁₀ + 3 H₂. يحتوي خليط الاتزان 2.5 mol من المادة في كل dm³، وكمية الهيدروجين 7/8 من كمية الجزيئات غير المتفككة. ما نسبة تفكك الدوديكان؟', 'Under certain conditions the dissociation of dodecane leads to C₁₂H₂₆ ⇌ C₄H₁₀ + C₈H₁₀ + 3 H₂. The equilibrium mixture contains 2.5 mol substance per dm³ and the amount of hydrogen is 7/8 of the undissociated molecules. What is the dissociation percentage of dodecane and K?',
  f'22.6% · K = {g(K)}', [(f'70.0% · K = {g(K)}', 'عُدّ الهيدروجين مساويًا لـ x لا 3x.'), (f'22.6% · K = {g(x**3/(c0 - x))}', 'لم يُرفع [H₂] إلى الأس 3 مع المعامل.'), (f'29.2% · K = {g(K)}', 'قُسم المتفكك على الباقي بدل الابتدائي.')],
  KD + f'إذا تفكك $x$ من $c_0$: $3x = \\tfrac{{7}}{{8}}(c_0 - x)$ فـ $c_0 = 31x/7$، والمجموع $c_0 + 4x = 59x/7 = 2.5$ فـ $x = {g(x)}$ و$c_0 = {g(c0)}$؛ التفكك $7/31 = 22.6\\%$، و$K = \\dfrac{{x\\cdot x\\cdot(3x)^3}}{{c_0 - x}} = {g(K)}$.', level='تحليل', diff='صعب')
cq(L24, '24.184', 'يتفكك كلوريد السلفوريل وفق SO₂ + Cl₂ ⇌ SO₂Cl₂. في إناء حجمه 100.0 dm³ يحتوي خليط الاتزان 0.354 mol من الجزيئات وكل المكونات بتركيز واحد. ما نسبة تفكك SO₂Cl₂ وثابت الاتزان (للمعادلة كما كُتبت)؟', 'Sulfuryl chloride dissociates according to SO₂ + Cl₂ ⇌ SO₂Cl₂. In a 100.0 dm³ vessel the equilibrium mixture contains 0.354 mol molecules and all components have the same concentration. What is the dissociation percentage of SO₂Cl₂ and K?',
  '50% · K = 847', [('33.3% · K = 847', 'قُسم على عدد المكونات (1/3) بدل المقارنة بالابتدائي.'), ('50% · K = 1.18×10⁻³', 'قُلب الكسر (هذا ثابت التفكك).'), ('50% · K = 8.47', 'استُعملت كميات المادة بدل التراكيز.')],
  KD + 'كل مكون $0.118\\ \\text{mol}$ أي $1.18\\times10^{-3}\\ \\text{mol/dm}^3$. كان SO₂Cl₂ ابتداءً $0.236\\ \\text{mol}$ فتفكك نصفه (50%)؛ $K = \\dfrac{1.18\\times10^{-3}}{(1.18\\times10^{-3})^2} = 847$.', level='تحليل', diff='صعب')
write('../questions/1-24.json', 'الاتزان الكيميائي II', L24)
