# الجزء 3، الدرس 4: صيغ هيدروكربونات مجهولة درجة التشبع (291–298) بأسلوب السؤال المطوَّر
from qlib import *
from figlib import flow_png
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'
VS, VN = 24.5, 22.41

# ---- 291 + 292 ----
L.append(XQ('291–292',
  ('المعادلة العامة للاحتراق التام لهيدروكربون CₓHᵧ تُستعمل لمقارنة الوقود. قارن نواتج احتراق الأوكتان (C₈H₁₈) والأيزوبرين (C₅H₈).',
   'The general equation of complete combustion of a CₓHᵧ hydrocarbon is used to compare fuels. Compare the combustion products of octane (C₈H₁₈) and isoprene (C₅H₈).'),
  ('ما معامل O₂ في المعادلة العامة، وما نسبة H₂O : CO₂ لكل وقود؟', 'What is the coefficient of O₂ in the general equation, and the H₂O : CO₂ ratio for each fuel?'),
  P('x + y/4', 'C₈H₁₈ 9 : 8', 'C₅H₈ 4 : 5'),
  [(P('x + y/2', 'C₈H₁₈ 9 : 8', 'C₅H₈ 4 : 5'), 'عُدّ كل ذرة H تحتاج ذرة أكسجين كاملة؛ كل 4 ذرات H تحتاج جزيء O₂ واحدًا.'),
   (P('x + y/4', 'C₈H₁₈ 18 : 8', 'C₅H₈ 8 : 5'), 'عُدّت ذرات الهيدروجين بدل جزيئات الماء.'),
   (P('x + y/4', 'C₈H₁₈ 9 : 8', 'C₅H₈ 5 : 4'), 'قُلبت نسبة الأيزوبرين: CO₂ فيه أكثر من الماء.')],
  ['CₓHᵧ + $(x + \\frac{y}{4})$ O₂ → x CO₂ + $\\frac{y}{2}$ H₂O.',
   'الأوكتان: 9 H₂O و8 CO₂ ⇒ 9 : 8. الأيزوبرين: 4 H₂O و5 CO₂ ⇒ 4 : 5 (CO₂ أكثر).'],
  level='تطبيق', diff='سهل'))

# ---- 293 (A+B) ----
L.append(XQ('293',
  ('حلّل مهندس غازات العادم لمحركين: (1) عدد جزيئات الماء 1.125 ضعف عدد جزيئات CO₂، (2) عدد جزيئات CO₂ ‏1.33 ضعف عدد جزيئات الماء.',
   'An engineer analysed the exhaust of two engines: (1) the number of water molecules is 1.125 times that of CO₂; (2) the number of CO₂ molecules is 1.33 times that of water.'),
  ('ما أبسط هيدروكربون ممكن لكل منهما؟', 'What is the simplest possible hydrocarbon in each case?'),
  P('(1) C₈H₁₈ أوكتان · octane', '(2) C₄H₆'),
  [(P('(1) C₈H₉', '(2) C₄H₆'), 'نُسي أن جزيء الماء فيه ذرتا هيدروجين: $y = 2\\times1.125x$.'),
   (P('(1) C₈H₁₈ أوكتان · octane', '(2) C₂H₃'), 'C₂H₃ صيغة أولية؛ عدد ذرات H في الهيدروكربون زوجي.'),
   (P('(1) C₈H₁₈ أوكتان · octane', '(2) C₃H₄'), 'في (2) أُخذت نسبة H : C مساوية لـ 4/3 مباشرة من 1.33 دون مراعاة أن الماء فيه ذرتا هيدروجين.')],
  ['(1) $y/2 = 1.125x$ ⇒ $y/x = 2.25 = 9/4$ ⇒ C₄H₉ ⇒ (هيدروكربون ⇒ H زوجي) C₈H₁₈: الأوكتان (مشبع، فلا مضاعفات أكبر).',
   '(2) $x = 1.33\\times y/2$ ⇒ $y/x = 1.5$ ⇒ C₂H₃ ⇒ C₄H₆ (بيوتاديين أو بيوتاين).'],
  kind='استنتاج', diff='متوسط'))

# ---- 294 (A+B) ----
nA = 0.1/VS; wA = 0.2204/18
nB = 101000*0.25e-3/(8.314*273.15); wB = 0.6024/18
L.append(XQ('294',
  ('(1) احترق 100.0 cm³ من هيدروكربون غازي في الظروف القياسية احتراقًا تامًا، فتكوّن 300 cm³ من CO₂ في الظروف نفسها و220.4 mg من الماء. (2) احترق 250 cm³ من هيدروكربون عند 0 °C و0.101 MPa فتكوّن 1.000 dm³ من CO₂ في الظروف نفسها و602.4 mg من الماء.',
   '(1) 100.0 cm³ of a hydrocarbon gas in standard state was burned completely, giving 300 cm³ CO₂ in the same state and 220.4 mg water. (2) 250 cm³ of a hydrocarbon at 0 °C and 0.101 MPa gave 1.000 dm³ CO₂ in the same state and 602.4 mg water.'),
  ('ما الهيدروكربونان؟', 'Which hydrocarbons are they?'),
  P('(1) C₃H₆', '(2) C₄H₆'),
  [(P('(1) C₃H₈', '(2) C₄H₁₀'), 'افتُرض أنهما ألكانان؛ درجة التشبع مجهولة وتُحسب من الماء.'),
   (P('(1) C₃H₃', '(2) C₄H₃'), 'عُدّ كل جزيء ماء ذرة هيدروجين واحدة.'),
   (P('(1) C₃H₆', '(2) C₂H₃'), 'C₂H₃ صيغة أولية؛ وعدد الكربون x = 4 معروف من نسبة حجمي CO₂ والغاز.')],
  [f'(1) $x = 300/100 = 3$؛ $n = 0.1000/24.5 = {g(nA, 4)}$، $n(\\text{{H}}_2\\text{{O}}) = 0.2204/18 = {g(wA, 4)}$ ⇒ $y/2 = {g(wA/nA, 3)}$ ⇒ C₃H₆.',
   f'(2) $x = 1.000/0.250 = 4$؛ $n = pV/RT = {g(nB, 4)}$ mol، $n(\\text{{H}}_2\\text{{O}}) = {g(wB, 4)}$ ⇒ $y/2 = {g(wB/nB, 3)}$ ⇒ C₄H₆.'],
  diff='متوسط'))

# ---- 295 (A+B) ----
cA = 1/VS; wA = 1.47/18; cB = 15.28/44; wB = 7.5/18
L.append(XQ('295',
  ('(1) احتراق تام لهيدروكربون مجهول أعطى 1.00 dm³ من CO₂ (ظروف قياسية) و1.47 g من الماء. (2) احتراق تام لهيدروكربون آخر أعطى 15.28 g من CO₂ و7.50 g من الماء.',
   '(1) Complete combustion of an unknown hydrocarbon gave 1.00 dm³ CO₂ (standard state) and 1.47 g water. (2) Complete combustion of another hydrocarbon gave 15.28 g CO₂ and 7.50 g water.'),
  ('ما صيغتاهما، وما الكتلة المحترقة من كل منهما؟', 'What can be their formulae, and what mass of each was burned?'),
  P(f'(1) CH₄ · {g(cA*12 + 2*wA)} g', f'(2) C₅H₁₂ · {g(cB*12 + 2*wB)} g'),
  [(P(f'(1) CH₂ · {g(cA*12 + wA)} g', f'(2) C₅H₆ · {g(cB*12 + wB)} g'), 'عُدّ كل جزيء ماء ذرة هيدروجين واحدة.'),
   (P(f'(1) CH₄ · {g(cA*12 + 2*wA + 1.47)} g', f'(2) C₅H₁₂ · {g(cB*12 + 2*wB + 7.5)} g'), 'أُضيفت كتلة الماء إلى كتلة الهيدروكربون؛ الكتلة = كتلة C + كتلة H.'),
   (P(f'(1) CH₄ · {g(cA*12 + 2*wA)} g', f'(2) C₂H₅ · {g(cB*12 + 2*wB)} g'), 'قُرّبت نسبة H : C (2.4) إلى 2.5 فخرجت صيغة فردية الهيدروجين مستحيلة.')],
  [f'(1) $n(\\text{{C}}) = 1.00/24.5 = {g(cA)}$؛ $n(\\text{{H}}) = 2\\times1.47/18 = {g(2*wA)}$ ⇒ H : C $= {g(2*wA/cA, 3)}$ ⇒ CH₄؛ $m = {g(cA*12)} + {g(2*wA)} = {g(cA*12 + 2*wA)}\\ \\text{{g}}$.',
   f'(2) $n(\\text{{C}}) = 15.28/44 = {g(cB, 4)}$؛ $n(\\text{{H}}) = 2\\times7.50/18 = {g(2*wB, 4)}$ ⇒ H : C $= {g(2*wB/cB, 3)} = 12 : 5$ ⇒ C₅H₁₂؛ $m = {g(cB*12 + 2*wB)}\\ \\text{{g}}$.'],
  diff='متوسط'))

# ---- 296 (A+B) ----
c = 0.98/VS; h = 2*0.72/18; cl = 11.48/143.5
c2 = 0.445/VS; h2 = 2*0.2452/18; cl2 = 0.2296/143.5*5.676
L.append(XQ('296',
  ('مركّبان من الكربون والهيدروجين والكلور: (1) احتراق كمية منه أعطى 980.0 cm³ من CO₂ (ظروف قياسية) و720.0 mg من الماء، والكمية نفسها أعطت بعد معالجة مناسبة 11.48 g من AgCl. (2) احتراق 567.6 mg منه أعطى 445.0 cm³ من CO₂ و245.2 mg من الماء، و100.0 mg منه أعطت 229.6 mg من AgCl.',
   'Two compounds of carbon, hydrogen and chlorine: (1) burning some of it gave 980.0 cm³ CO₂ (standard state) and 720.0 mg water, and the same amount gave 11.48 g AgCl after an appropriate process. (2) Burning 567.6 mg gave 445.0 cm³ CO₂ and 245.2 mg water, and 100.0 mg gave 229.6 mg AgCl.'),
  ('هل يمكن تحديد الصيغة الجزيئية لكل منهما بلا لبس؟', 'Can the molecular formula of each be determined unambiguously?'),
  P('(1) نعم: CH₂Cl₂ · yes', '(2) لا: الأولية C₂H₃Cl فقط · no, only C₂H₃Cl'),
  [(P('(1) لا: الأولية CH₂Cl₂ فقط · no', '(2) لا: الأولية C₂H₃Cl فقط · no'), 'مضاعفات CH₂Cl₂ مستحيلة (C₂H₄Cl₄ فيها 8 ذرات على كربونين أقصاها 6)، فالجزيئية محددة.'),
   (P('(1) نعم: CH₂Cl₂ · yes', '(2) نعم: C₂H₃Cl · yes'), 'C₄H₆Cl₂ (مثلًا) ممكنة أيضًا، فلا تكفي البيانات بلا كتلة مولية.'),
   (P('(1) نعم: CHCl₂ · yes', '(2) لا: الأولية C₂H₃Cl فقط · no'), 'لم تُضرب كمية الماء في 2 لحساب H، وCHCl₂ عدد ذراتها الأحادية فردي فهي مستحيلة.')],
  [f'(1) C $= 0.9800/24.5 = {g(c)}$، H $= 2\\times0.7200/18 = {g(h)}$، Cl $= 11.48/143.5 = {g(cl)}$ ⇒ $1 : 2 : 2$ ⇒ CH₂Cl₂، ومضاعفاتها مستحيلة ⇒ ثنائي كلوروميثان.',
   f'(2) في 567.6 mg: C $= {g(c2, 4)}$، H $= {g(h2, 4)}$، Cl $= 5.676\\times0.2296/143.5 = {g(cl2, 4)}$ ⇒ $2 : 3 : 1$ ⇒ C₂H₃Cl.',
   'C₂H₃Cl وC₄H₆Cl₂ وغيرهما ممكنة ⇒ يلزم الكتلة المولية.'],
  kind='استنتاج'))

# ---- 297 (A+B) ----
L.append(XQ('297',
  ('(1) احتراق هيدروكربون مجهول أعطى 13.20 g من CO₂ و4.50 g من الماء، والكمية نفسها تضيف 16.00 g من البروم. (2) احتراق هيدروكربون آخر أعطى 7.35 dm³ من CO₂ (ظروف قياسية) و5.40 g من الماء، وضعف الكمية يضيف 2.45 dm³ من الهيدروجين في الظروف القياسية.',
   '(1) Burning an unknown hydrocarbon gave 13.20 g carbon dioxide and 4.50 g water; the same amount attaches 16.00 g bromine. (2) Burning another hydrocarbon gave 7.35 dm³ CO₂ (standard state) and 5.40 g water; double the amount attaches 2.45 dm³ hydrogen in standard state.'),
  ('ما الصيغة الجزيئية لكل منهما؟', 'What molecular formula can be deduced for each?'),
  P('(1) C₆H₁₀', '(2) C₆H₁₂'),
  [(P('(1) C₃H₅', '(2) C₆H₁₂'), 'C₃H₅ صيغة أولية فقط.'),
   (P('(1) C₆H₁₀', '(2) C₃H₆'), 'لم تُقسم كمية H₂ على 2 (ضعف الكمية)، فخرجت كمية الهيدروكربون 0.100 mol.'),
   (P('(1) C₁₂H₂₀', '(2) C₆H₁₂'), 'C₁₂H₂₀ تحتاج 4 روابط ثنائية للبروم، ودرجة عدم تشبعها 3 فقط.')],
  ['(1) C $= 13.20/44 = 0.300$، H $= 2\\times4.50/18 = 0.500$ ⇒ C₃H₅ ⇒ C₆H₁₀ أو C₁₂H₂₀…؛ Br₂ $= 16.00/160 = 0.100$.',
   'C₆H₁₀: $n = 0.0500$ ⇒ رابطتان ثنائيتان (درجة عدم التشبع 2 ✓)؛ C₁₂H₂₀: $n = 0.025$ ⇒ 4 روابط > 3 ✗ ⇒ C₆H₁₀ بلا حلقة.',
   '(2) C $= 7.35/24.5 = 0.300$، H $= 0.600$ ⇒ CH₂؛ الكتلة $3.60 + 0.60 = 4.20$ g؛ H₂ للكمية نفسها $= 0.100/2 = 0.0500$ mol ⇒ رابطة لكل جزيء: $M = 4.20/0.0500 = 84$ ⇒ C₆H₁₂ (هكسين).'],
  kind='استنتاج'))

# ---- 298 (A، B، C) مع الشكل ----
FIG = '3-04-combustion-koh-train.png'
flow_png(IMGDIR + FIG, [['Gas sample', 'CxHy'], ['Combustion', 'excess O₂'], ['Hot products', 'CO₂ + H₂O(g)'], ['Conc. KOH', 'absorbs both', 'Δm']], ['', '', ''], H=460)
nA = 0.1/VN; nB = 0.22/VS; nC = 1/VS
L.append(XQ('298',
  ('يبيّن الشكل طريقة تحليل يُحرق فيها هيدروكربون غازي احتراقًا تامًا، وتُمرّر النواتج ساخنةً (ومعها بخار الماء) في محلول KOH مركز يمتص CO₂ والماء معًا. (1) 100 cm³ في الظروف العادية: كتلة CO₂ والماء معًا 1.187 g. (2) 220 cm³ في الظروف القياسية: زادت كتلة المحلول 1.67 g. (3) 1.000 dm³ في الظروف القياسية: زادت كتلة المحلول 3.2653 g.',
   'The figure shows an analysis in which a hydrocarbon gas is burned completely and the hot products (with water vapour) are led through concentrated KOH solution, which absorbs both CO₂ and water. (1) 100 cm³ in normal state: total mass of CO₂ and water 1.187 g. (2) 220 cm³ in standard state: the solution gained 1.67 g. (3) 1.000 dm³ in standard state: the solution gained 3.2653 g.'),
  ('ما الهيدروكربون في كل حالة؟', 'What is the hydrocarbon in each case?'),
  P('(1) C₄H₁₀', '(2) C₃H₆', '(3) CH₄'),
  [(P('(1) C₄H₁₀', '(2) C₃H₆', '(3) C₂H₂'), 'في (3) عُدّت الزيادة CO₂ فقط ($80/44 = 1.8$) ثم قُرّب إلى 2، والمحلول يمتص الماء أيضًا.'),
   (P('(1) C₄H₁₀', '(2) C₃H₈', '(3) CH₄'), 'في (2) افتُرض أنه ألكان: $62x + 18 = 186$ ⇒ $x = 2.71$ قُرّب إلى 3؛ والتحقق: C₃H₈ يعطي 204 لا 186.'),
   (P('(1) C₃H₈', '(2) C₃H₆', '(3) CH₄'), 'في (1) استُعمل الحجم المولاري القياسي 24.5 لغاز في الظروف العادية.')],
  [f'لكل مول: $44x + 9y = $ كتلة النواتج ÷ كمية الغاز. (1) $1.187/{g(nA, 4)} = {g(1.187/nA, 3)}$: $x = 4$ ⇒ $9y = 90$ ⇒ C₄H₁₀.',
   f'(2) $1.67/{g(nB, 4)} = {g(1.67/nB, 3)}$: $x = 3$ ⇒ $9y = 54$ ⇒ C₃H₆ (لا حل صحيح آخر لغاز).',
   f'(3) $3.2653/{g(nC, 4)} = {g(3.2653/nC, 3)}$: $x = 1$ ⇒ $9y = 36$ ⇒ CH₄.'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'مخطط: عينة غاز CxHy تُحرق في فائض من الأكسجين، والنواتج الساخنة CO2 وبخار الماء تمر في محلول KOH مركز يمتصهما معًا فتزداد كتلته'}],
  kind='تحليل'))

write('../questions/3-4.json', 'صيغ هيدروكربونات مجهولة درجة التشبع', L)
