# الجزء 2، الدرس 12: اختبر نفسك V بأسلوب السؤال المطوَّر
from qlib import *
VS, VN = 24.5, 22.41
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'

# ---- 1 ----
Mb = 0.758*VS; x = (Mb - 2)/69
L.append(XQ('CY V-1',
  ('في مختبر لصناعة حمض الهيدروكلوريك، كثافة خليط من الهيدروجين والكلور 0.758 g/dm³ في الظروف القياسية. فُجّر الخليط (H₂ + Cl₂ → 2 HCl) ثم أُعيد إلى الظروف نفسها.',
   'In a hydrochloric acid laboratory a hydrogen–chlorine mixture has a density of 0.758 g/dm³ in standard state. The mixture was exploded (H₂ + Cl₂ → 2 HCl) and returned to the same state.'),
  ('ما تركيب الخليط الناتج، وما كثافته؟', 'What is the composition of the mixture formed, and its density?'),
  P(f'HCl {pc(2*x)} · H₂ {pc(1 - 2*x)}', '0.758 g/dm³'),
  [(P(f'HCl {pc(2*x)} · H₂ {pc(1 - 2*x)}', f'{g(36.5/VS)} g/dm³'), 'عُدّ الناتج HCl نقيًا، وفيه هيدروجين فائض.'),
   (P(f'HCl {pc(x/(1 - x))} · H₂ {pc((1 - 2*x)/(1 - x))}', f'{g(0.758/(1 - x))} g/dm³'), 'افتُرض أن عدد المولات ينقص (كُتب H₂ + Cl₂ → HCl).'),
   (P(f'HCl {pc(x)} · H₂ {pc(1 - x)}', '0.758 g/dm³'), 'عُدّت نسبة الكلور الأصلية نسبةَ HCl الناتج، وكل Cl₂ يعطي جزيئين من HCl.')],
  [f'$\\bar{{M}} = 0.758\\times24.5 = {g(Mb, 4)}$ ⇒ $2(1 - x) + 71x = {g(Mb, 4)}$ ⇒ $x(\\text{{Cl}}_2) = {g(x)}$ (والهيدروجين فائض).',
   f'H₂ + Cl₂ → 2 HCl: لكل 1 mol: HCl $2x = {g(2*x)}$ وH₂ $1 - 2x = {g(1 - 2*x)}$، والمجموع 1 mol (لا يتغير العدد).',
   'الكتلة وعدد المولات لم يتغيرا، فالكثافة تبقى 0.758 g/dm³.'],
  kind='تحليل'))

# ---- 2 ----
L.append(XQ('CY V-2',
  ('في وحدة لإنتاج الهيدروجين بإصلاح الميثان بالبخار: CH₄(g) + H₂O(g) ⇌ CO(g) + 3 H₂(g). (أ) في تجربة كان عند الاتزان [CH₄] = [CO] و[H₂O] = [H₂]. (ب) في تجربة أخرى احتوى مزيج الاتزان على 30% H₂ بالحجم وكتلته المولية المتوسطة 13.20 g/mol.',
   'In a steam-methane reforming unit: CH₄(g) + H₂O(g) ⇌ CO(g) + 3 H₂(g). (a) In one run at equilibrium [CH₄] = [CO] and [H₂O] = [H₂]. (b) In another run the equilibrium mixture contained 30% H₂ by volume with an average molar mass of 13.20 g/mol.'),
  ('بأي نسبة (CH₄ : H₂O) خُلط الغازان في كل تجربة؟', 'In what ratio (CH₄ : H₂O) were the gases mixed in each run?'),
  P('(أ) 1 : 2', '(ب) 3 : 1'),
  [(P('(أ) 1 : 1', '(ب) 3 : 1'), 'في (أ) أُهمل أن تكوّن 3 H₂ يستهلك جزيء H₂O واحدًا فقط.'),
   (P('(أ) 1 : 2', '(ب) 5 : 1'), 'في (ب) استُعملت كميات الاتزان (CH₄ 0.50 وH₂O 0.10) كأنها الابتدائية.'),
   (P('(أ) 2 : 1', '(ب) 1 : 3'), 'قُلبت النسبتان (H₂O : CH₄).')],
  ['(أ) إذا تفاعل $\\xi$: $m - \\xi = \\xi$ ⇒ $m = 2\\xi$، و$w - \\xi = 3\\xi$ ⇒ $w = 4\\xi$ ⇒ CH₄ : H₂O = 1 : 2.',
   '(ب) لكل 1 mol: H₂ 0.30 ⇒ CO 0.10؛ CH₄ $c$ وH₂O $0.60 - c$: $16c + 18(0.60 - c) + 2.8 + 0.6 = 13.20$ ⇒ $c = 0.50$ وH₂O 0.10.',
   'الابتدائي: CH₄ $0.50 + 0.10 = 0.60$ وH₂O $0.10 + 0.10 = 0.20$ ⇒ 3 : 1.'],
  kind='تحليل'))

# ---- 3 ----
L.append(XQ('CY V-3',
  ('خُلط 20 cm³ من غاز يحتوي الميثان والفورمالدهيد (HCHO) والبروبان مع 80 cm³ من الأكسجين وأُشعل. بعد تكثيف الماء والعودة إلى الظروف الأصلية بقي 54 cm³، ونقص بمقدار 36 cm³ عند تمريره في KOH.',
   '20 cm³ of a gas containing methane, formaldehyde (HCHO) and propane was mixed with 80 cm³ oxygen and ignited. After condensing the water and returning to the original state 54 cm³ remained, decreasing by 36 cm³ when passed through KOH.'),
  ('ما التركيب الحجمي للغاز، وما فائض الأكسجين؟', 'What is the percentage by volume composition of the gas, and the oxygen excess?'),
  P('CH₄ 50% · HCHO 10% · C₃H₈ 40%', f'{g(18/62*100, 2)}%'),
  [(P('CH₄ 10% · HCHO 50% · C₃H₈ 40%', f'{g(18/62*100, 2)}%'), 'بُدّل الميثان والفورمالدهيد.'),
   (P('CH₄ 50% · HCHO 10% · C₃H₈ 40%', f'{g(18/80*100, 2)}%'), 'نُسب الفائض إلى الأكسجين المُدخل.'),
   (P('CH₄ 40% · HCHO 20% · C₃H₈ 40%', f'{g(18/62*100, 2)}%'), 'أُهمل أن جزيء الفورمالدهيد فيه أكسجين، فحُسب له 1.5 O₂ بدل 1.')],
  ['$V(\\text{CO}_2) = 36$، والأكسجين المتبقي $54 - 36 = 18$، فالمستهلك 62 cm³.',
   'الحجم: $m + f + p = 20$؛ الكربون: $m + f + 3p = 36$ ⇒ $p(\\text{C}_3\\text{H}_8) = 8$ و$m + f = 12$.',
   'O₂: CH₄ + 2 O₂، HCHO + O₂ → CO₂ + H₂O، C₃H₈ + 5 O₂: $2m + f + 40 = 62$ ⇒ $m = 10$ و$f = 2$.',
   f'الفائض $= 18/62 = {g(18/62*100, 2)}\\%$.'],
  order='shuffle'))

# ---- 4 ----
Mb = 0.2239*VS; Mr = 1/(3/5.5 - 0.5 - 1/32); inv = 3/Mb - 0.5 - 1/32; Mx = 1/inv; T = 0.5 + 1/32 + 1/Mx
L.append(XQ('CY V-4',
  ('خليط غازي يحتوي كتلًا متساوية من الهيدروجين والأكسجين ومركّب غازي مجهول. كثافة الخليط 0.2239 g/dm³ في الظروف القياسية.',
   'A gas mixture contains equal masses of hydrogen, oxygen and an unknown gaseous compound. The density of the mixture is 0.2239 g/dm³ in standard state.'),
  ('ما الكتلة المولية للمركّب المجهول، وما هو على الأرجح، وما نسبته الحجمية في الخليط؟', 'What is the molar mass of the unknown compound, what is it likely to be, and what is its percentage by volume in the mixture?'),
  P(f'{g(Mx, 2)} g/mol', 'SO₂', f'{pc(1/Mx/T)}'),
  [(P(f'{g(Mr, 3)} g/mol', 'Cl₂', f'{pc(1/71/(0.5 + 1/32 + 1/71))}'), 'قُرّبت الكتلة المولية المتوسطة إلى 5.5 قبل الطرح، والفرق بين عددين متقاربين حساس جدًا للتقريب.'),
   (P(f'{g(Mx, 2)} g/mol', 'SO₂', f'{pc(1/3)}'), 'تساوي الكتل لا يعني تساوي كميات المادة.'),
   (P(f'{g(Mx, 2)} g/mol', 'SO₂', f'{pc(1/Mx/(0.5 + 1/32))}'), 'قُسمت كمية SO₂ على كميتي H₂ وO₂ فقط دون إدخالها في المجموع.')],
  [f'$\\bar{{M}} = 0.2239\\times24.5 = {g(Mb, 4)}\\ \\text{{g/mol}}$.',
   f'لكتلة $m$ من كل غاز: $\\bar{{M}} = \\dfrac{{3m}}{{m/2 + m/32 + m/M}}$ ⇒ $1/M = 3/{g(Mb, 4)} - 0.5 - 0.03125 = {g(inv)}$ ⇒ $M = {g(Mx, 3)} \\approx 64\\ \\text{{g/mol}}$: SO₂ على الأرجح.',
   f'كميات المادة بنسبة $1/2 : 1/32 : 1/64$ ⇒ H₂ ${pc(0.5/T)}$، O₂ ${pc(1/32/T)}$، SO₂ ${pc(1/Mx/T)}$.'],
  kind='استنتاج'))

# ---- 5 ----
Mb = 1.649*VS; y = (Mb - 32)/12; Mx = 4.0
added = Mb/Mx; T = 1 + added
L.append(XQ('CY V-5',
  ('في مختبر للغازات الطبية، كثافة خليط من الأكسجين وCO₂ تساوي 1.649 g/dm³ في الظروف القياسية. أُضيفت إليه كتلة مساوية لكتلته من غاز عنصري آخر، فصارت الكثافة النسبية للخليط الجديد إلى الهيدروجين 3.64.',
   'In a medical-gas laboratory a mixture of oxygen and CO₂ has a density of 1.649 g/dm³ in standard state. An equal mass of another elementary gas was added, and the relative density of the new mixture referred to hydrogen became 3.64.'),
  ('ما تركيب الخليط الأصلي، وما الغاز المضاف؟', 'What is the composition of the original mixture, and which gas was added?'),
  P(f'CO₂ {pc(y)} · O₂ {pc(1 - y)}', 'He', f'He في الخليط الجديد · in new mixture {pc(added/T)}'),
  [(P(f'CO₂ {pc(1 - y)} · O₂ {pc(y)}', 'He', f'He في الخليط الجديد · in new mixture {pc(added/T)}'), 'بُدّلت نسبتا CO₂ وO₂.'),
   (P(f'CO₂ {pc(y)} · O₂ {pc(1 - y)}', 'H₂', f'H₂ في الخليط الجديد · in new mixture {pc((Mb/2)/(1 + Mb/2))}'), 'أُخذت الكتلة المولية للخليط الجديد 3.64 دون ضربها في 2، فخرجت الكتلة المولية ≈ 1.9 وظُن الغاز H₂.'),
   (P(f'CO₂ {pc(y)} · O₂ {pc(1 - y)}', 'He', 'He في الخليط الجديد · in new mixture 50.0%'), 'تساوي الكتل لا يعني تساوي كميات المادة.')],
  [f'$\\bar{{M}} = 1.649\\times24.5 = {g(Mb, 4)}$ ⇒ $44y + 32(1 - y) = {g(Mb, 4)}$ ⇒ $y(\\text{{CO}}_2) = {g(y)}$.',
   f'لكل 1 mol من الخليط (كتلته {g(Mb, 4)} g) أُضيفت {g(Mb, 4)} g من الغاز: $\\bar{{M}}_\\text{{جديد}} = 2\\times{g(Mb, 4)}/(1 + {g(Mb, 4)}/M) = 3.64\\times2 = 7.28$.',
   f'$1 + {g(Mb, 4)}/M = {g(2*Mb/7.28, 4)}$ ⇒ $M = {g(Mb/(2*Mb/7.28 - 1), 3)} \\approx 4\\ \\text{{g/mol}}$: الهيليوم.',
   f'الخليط الجديد: He ${g(added, 3)}$، CO₂ {g(y)}، O₂ {g(1 - y)} mol ⇒ He ${pc(added/T)}$، CO₂ ${pc(y/T)}$، O₂ ${pc((1 - y)/T)}$.'],
  kind='استنتاج'))

write('../questions/2-12.json', 'اختبر نفسك V', L)
