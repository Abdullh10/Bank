# الجزء 1، الدرس 25: اختبر نفسك II، والدرس 26: اختبر نفسك III
from qlib import *
VS = 24.5
L25, L26 = [], []
g = sig
two = lambda a, la, b, lb: f'{la}: {a} · {lb}: {b}'
def nq(L, ref, ar, en, ans, unit, w, expl, **k):
    L.append(NQ(ref, ar, en, ans, unit, w, expl, **{'diff': 'صعب', **k}))
def cq(L, ref, ar, en, c, w, expl, **k):
    L.append(choice(ref, ar, en, c, w, expl, **{'level': 'تحليل', 'diff': 'صعب', 'kind': 'حساب', **k}))

CY1 = ('خُلط 1 mol من CO و4 mol من H₂ في إناء حجمه 50 dm³، فتحوّل 20% من أول أكسيد الكربون حتى الاتزان: CO(g) + 2 H₂(g) ⇌ CH₃OH(g). ', 'By mixing 1 mol CO and 4 mol H₂ in a vessel of 50 dm³, 20% of the carbon monoxide transforms until equilibrium: CO(g) + 2 H₂(g) ⇌ CH₃OH(g). ')
nq(L25, 'CY2.1-a', CY1[0] + 'ما النسبة المئوية لتحول الهيدروجين؟', CY1[1] + 'What is the conversion percentage of hydrogen?', 10.0, '%',
  [(20.0, 'عُدّ تحول H₂ مساويًا لتحول CO.'), (5.0, 'لم يُضرب المتحول من CO في 2.'), (40.0, 'قُسم 0.4 mol على 1 mol بدل 4 mol.')],
  'تحوّل $0.20\\ \\text{mol}$ CO فاستُهلك $0.40\\ \\text{mol}$ H₂ من $4\\ \\text{mol}$، أي $10\\%$.', diff='متوسط')
K = 0.004/(0.016*0.072**2)
nq(L25, 'CY2.1-b', CY1[0] + 'ما ثابت الاتزان؟', CY1[1] + 'Determine the equilibrium constant.', K, '',
  [(0.2/(0.8*3.6**2), 'استُعملت كميات المادة (mol) بدل التراكيز.'), (0.004/(0.016*0.072), 'لم يُرفع [H₂] إلى الأس 2.'), (0.004/(0.016*0.076**2), 'طُرح 0.2 mol فقط من الهيدروجين.')],
  f'التراكيز: $[\\text{{CO}}] = 0.8/50 = 0.016$، $[\\text{{H}}_2] = 3.6/50 = 0.072$، $[\\text{{CH}}_3\\text{{OH}}] = 0.2/50 = 0.004$؛ $K = \\dfrac{{0.004}}{{0.016\\times0.072^2}} = {g(K)}$.')
cq(L25, 'CY2.2', 'كم جرامًا من الملح يمكن إذابتها بعد في 150 g من محلول نترات الأمونيوم تركيزه 10% بالكتلة عند 20 °C؟ وكم جرامًا يتبلور إذا بُرّد المحلول الجديد إلى 0 °C؟ (يذيب 100 g ماء 192 g NH₄NO₃ عند 20 °C، وتركيز المشبع عند 0 °C هو 54.2% بالكتلة)', 'How many g salt can still be dissolved in 150 g 10 w/w% ammonium nitrate solution at 20 °C? How many g salt crystallizes if the new solution is cooled to 0 °C? (100 g water dissolves 192 g NH₄NO₃ at 20 °C; the saturated solution is 54.2 w/w% at 0 °C.)',
  two('244 g', 'يذوب', '99.4 g', 'يتبلور'), [(two('273 g', 'يذوب', '128 g', 'يتبلور'), 'حُسبت الذائبية لـ 150 g ماء لا لـ 135 g.'), (two('244 g', 'يذوب', '186 g', 'يتبلور'), 'عوملت 54.2% كأنها g لكل 100 g ماء.'), (two('259 g', 'يذوب', '99.4 g', 'يتبلور'), 'لم يُطرح الملح الموجود (15 g).')],
  'في المحلول $15\\ \\text{g}$ ملح و$135\\ \\text{g}$ ماء؛ عند 20 °C يذيب الماء $135\\times1.92 = 259.2\\ \\text{g}$، فيمكن إضافة $244\\ \\text{g}$. عند 0 °C الذائبية $54.2/45.8 = 1.183\\ \\text{g}$ لكل g ماء، فيبقى $159.8\\ \\text{g}$ ويتبلور $259.2 - 159.8 = 99.4\\ \\text{g}$.')
n = 2/VS; m = n*74
CY3 = ('أُذيب 6.25 g من كربونات الليثيوم الرطبة في 100 cm³ من حمض الهيدروكلوريك تركيزه 4.00 mol/dm³ وكثافته 1.066 g/cm³، فانطلق 2.000 dm³ من CO₂ في الظروف القياسية. (Li₂CO₃ + 2 HCl → 2 LiCl + CO₂ + H₂O، Li = 7) ', '6.25 g lithium carbonate (containing moisture) is dissolved in 100 cm³ 4.00 mol/dm³ hydrochloric acid with the density of 1.066 g/cm³. 2.000 dm³ standard-state carbon dioxide evolves. ')
nq(L25, 'CY2.3-a', CY3[0] + 'ما النسبة المئوية بالكتلة للرطوبة في العينة؟', CY3[1] + 'What was the w/w% moisture content of lithium carbonate?', (6.25 - m)/6.25*100, '%',
  [(m/6.25*100, 'هذه نسبة الكربونات الجافة.'), ((6.25 - 2/22.41*74)/6.25*100, 'استُعمل الحجم المولاري للظروف العادية.'), ((6.25 - n*2*74)/6.25*100 if False else (6.25 - n*67)/6.25*100, 'حُسبت الكتلة المولية لـ Li₂CO₃ بليثيوم واحد (67).')],
  f'$n(\\text{{CO}}_2) = 2.000/24.5 = {g(n)}\\ \\text{{mol}} = n(\\text{{Li}}_2\\text{{CO}}_3)$، كتلتها ${g(n)}\\times74 = {g(m)}\\ \\text{{g}}$، فالرطوبة ${g(6.25 - m)}\\ \\text{{g}}$ أي ${g((6.25 - m)/6.25*100)}\\%$.')
nq(L25, 'CY2.3-b', CY3[0] + 'ما النسبة المئوية لكلوريد الهيدروجين المذاب التي تبقى بعد التفاعل؟', CY3[1] + 'What percent of dissolved hydrogen chloride remains at the end of the reaction?', (0.4 - 2*n)/0.4*100, '%',
  [((0.4 - n)/0.4*100, 'عُدّت نسبة HCl إلى CO₂ 1 : 1.'), (2*n/0.4*100, 'هذه نسبة المستهلك.'), ((0.4 - 2*6.25/74)/0.4*100, 'حُسبت الكربونات من الكتلة الرطبة.')],
  f'$n(\\text{{HCl}}) = 0.400\\ \\text{{mol}}$ استُهلك منه $2\\times{g(n)} = {g(2*n)}\\ \\text{{mol}}$، فيبقى ${g(0.4 - 2*n)}\\ \\text{{mol}}$ أي ${g((0.4 - 2*n)/0.4*100)}\\%$.')
V = 100/1.84; mt = 561.5 + 920; c = (1 + 920*0.98/98)/(mt/1.585)*1000
cq(L25, 'CY2.4', 'يُحضَّر 500 cm³ من حمض الكبريتيك تركيزه 2.00 mol/dm³ (كثافته 1.123 g/cm³) من حمض تركيزه 98% بالكتلة وكثافته 1.84 g/cm³. كم cm³ من الحمض المركز يلزم؟ وما مولارية محلول ناتج من خلط 500 cm³ من الحمض 2.00 mol/dm³ مع 500 cm³ من الحمض المركز، إذا كانت كثافته 1.585 g/cm³؟', '500 cm³ 2.00 mol/dm³ sulfuric acid (ρ = 1.123 g/cm³) is produced from 98 w/w% acid (ρ = 1.84 g/cm³). How many cm³ concentrated acid is needed? What is the molarity of the solution made of 500 cm³ 2.00 mol/dm³ acid and 500 cm³ concentrated acid if its density is 1.585 g/cm³?',
  two(f'{g(V)} cm³', 'المركز', f'{g(c)} mol/dm³', 'الخليط'), [(two(f'{g(V)} cm³', 'المركز', f'{g(10.2)} mol/dm³', 'الخليط'), 'افتُرض أن حجم الخليط 1000 cm³ (الحجوم لا تُجمع).'), (two('53.3 cm³', 'المركز', f'{g(c)} mol/dm³', 'الخليط'), 'أُهملت النسبة 98% (عومل المركز كأنه حمض نقي).'), (two('100 cm³', 'المركز', f'{g(c)} mol/dm³', 'الخليط'), 'هذه كتلة المركز (g) لا حجمه.')],
  f'يلزم $1.00\\ \\text{{mol}} = 98\\ \\text{{g}}$ حمض في $100\\ \\text{{g}}$ من المركز، حجمها $100/1.84 = {g(V)}\\ \\text{{cm}}^3$. الخليط: $561.5 + 920 = 1481.5\\ \\text{{g}}$ حجمه ${g(mt/1.585)}\\ \\text{{cm}}^3$، وفيه $1.00 + 9.20 = 10.2\\ \\text{{mol}}$، فـ $c = {g(c)}\\ \\text{{mol/dm}}^3$.')
nw = 80/18; na = 0.0667*nw/(1 - 0.0667); M = 20/na
cq(L25, 'CY2.5', 'محلول حمض أحادي البروتون تركيزه 20.00% بالكتلة، ونسبته بكمية المادة 6.67%، ومولاريته 3.54 mol/dm³. ما الكتلة المولية للحمض، وما هو إذا كان في جزيئه 76.2% أكسجين بالكتلة، وما كثافة المحلول؟', 'A 20.00 w/w% solution of a monoprotic acid is 6.67 n/n% and has the concentration of 3.54 mol/dm³. Determine the molar mass of the acid, identify it if its molecule contains 76.2 w/w% oxygen, and determine the density of the solution.',
  'M = 63 g/mol · HNO₃ · ρ = 1.12 g/cm³', [('M = 98 g/mol · H₂SO₄ · ρ = 1.73 g/cm³', 'H₂SO₄ ثنائي البروتون، ونسبة الأكسجين فيه 65.3%.'), ('M = 63 g/mol · HNO₃ · ρ = 0.223 g/cm³', 'لم يُقسم التركيز الكتلي على 0.20.'), ('M = 300 g/mol · HNO₃ · ρ = 1.12 g/cm³', 'عوملت النسبة بكمية المادة كأنها بالكتلة.')],
  f'في 100 g: $80\\ \\text{{g}}$ ماء $= 4.44\\ \\text{{mol}}$، و$\\dfrac{{n}}{{n + 4.44}} = 0.0667$ فـ $n = {g(na)}\\ \\text{{mol}}$ و$M = 20.00/{g(na)} = {g(M, 2)}\\ \\text{{g/mol}}$؛ و$48/63 = 76.2\\%$ أكسجين: HNO₃. الكثافة: $3.54\\times63 = 223\\ \\text{{g}}$ في اللتر تمثل 20%، فكتلة اللتر $1115\\ \\text{{g}}$ أي $1.12\\ \\text{{g/cm}}^3$.', kind='استنتاج')
write('../questions/1-25.json', 'اختبر نفسك II', L25)

# ======================= الدرس 26 =======================
r = 34/66/17*24*1000
nq(L26, 'CY3.1', 'لإثبات الذائبية العالية للأمونيا في الماء: كم مرة قدر حجمه يستطيع الماء المقطر أن يذيب من الأمونيا عند 20 °C و0.101 MPa؟ (كثافة الماء 1 g/cm³، وتركيز محلول الأمونيا المشبع 34% بالكتلة عند 20 °C، والحجم المولاري عند هذه الظروف 24 dm³/mol)', 'Let us prove the excellent solubility of ammonia in water. Calculate what proportion of its own volume distilled water can dissolve of ammonia at 20 °C and 0.101 MPa. (ρ(water) ≈ 1 g/cm³; the saturated solution is 34 w/w% at 20 °C; molar volume 24 dm³/mol.)', r, '',
  [(0.34/17*24*1000, 'حُسبت 34% من كتلة الماء بدل كتلة المحلول.'), (34/66/17*22.41*1000, 'استُعمل الحجم المولاري للظروف العادية.'), (34/66, 'هذه نسبة الكتلتين لا الحجمين.')],
  f'في 100 g محلول: $34\\ \\text{{g}}$ NH₃ في $66\\ \\text{{g}}$ ماء؛ لكل $1\\ \\text{{cm}}^3$ ماء $0.515\\ \\text{{g}} = 0.0303\\ \\text{{mol}}$ أي $0.727\\ \\text{{dm}}^3 = 727\\ \\text{{cm}}^3$: يذيب الماء نحو {g(r)} ضعف حجمه.', level='تحليل')
add = 300*0.4 - 20; V = add/36.5*22.41
cq(L26, 'CY3.2', 'كم cm³ من HCl في الظروف العادية يمكن إذابتها في 200 g من حمض الهيدروكلوريك تركيزه 10% بالكتلة للحصول على حمض مركز تركيزه 40%؟ وبأي نسبة يتغير حجم المحلول؟ (ρ(10%) = 1.05 g/cm³، ρ(40%) = 1.20 g/cm³)', 'How many cm³ HCl in normal state can still be dissolved in 200 g 10 w/w% hydrochloric acid if the concentrated acid contains 40 w/w% HCl? To what proportion does the volume change? (ρ(10%) = 1.05 g/cm³; ρ(40%) = 1.20 g/cm³)',
  two(f'{sci(V*1000)} cm³', 'HCl', '1.31', 'نسبة الحجم'), [(two(f'{sci(60/36.5*22.41*1000)} cm³', 'HCl', '1.31', 'نسبة الحجم'), 'حُسبت الإضافة من 200 g كأنها لا تتغير: $0.40\\times200 - 20$.'), (two(f'{sci(add/36.5*VS*1000)} cm³', 'HCl', '1.31', 'نسبة الحجم'), 'استُعمل الحجم المولاري للظروف القياسية.'), (two(f'{sci(V*1000)} cm³', 'HCl', '1.50', 'نسبة الحجم'), 'أُهملت الكثافتان (نسبة الكتل 300/200).')],
  f'الماء $180\\ \\text{{g}}$ ثابت ويمثل 60% من المحلول المركز، فكتلته $300\\ \\text{{g}}$ وفيه $120\\ \\text{{g}}$ HCl؛ يُضاف $100\\ \\text{{g}} = 2.74\\ \\text{{mol}}$ أي ${sci(V*1000)}\\ \\text{{cm}}^3$. الحجمان: $200/1.05 = 190.5$ و$300/1.20 = 250\\ \\text{{cm}}^3$، والنسبة $1.31$.')
nH = 8550/VS; mS = nH*63/0.7
cq(L26, 'CY3.3', 'يُنتج حمض النيتريك من 5.00 m³ من النيتروجين (في الظروف القياسية) وهيدروجين بالكمية الحسابية: N₂ + 3 H₂ → 2 NH₃ ، 4 NH₃ + 5 O₂ → 4 NO + 6 H₂O ، 2 NO + O₂ → 2 NO₂ ، 2 NO₂ + ½ O₂ + H₂O → 2 HNO₃. إذا كان تحول تخليق الأمونيا 95% وأكسدتها 90% والباقي كاملًا، فما حجم الهيدروجين اللازم وكتلة حمض النيتريك 70% الناتج؟', 'Nitric acid is produced from 5.00 m³ standard-state nitrogen and stoichiometric hydrogen (N₂ + 3 H₂ → 2 NH₃; 4 NH₃ + 5 O₂ → 4 NO + 6 H₂O; 2 NO + O₂ → 2 NO₂; 2 NO₂ + ½ O₂ + H₂O → 2 HNO₃). The ammonia synthesis conversion is 95%, the ammonia oxidation 90%, the rest complete. What volume of hydrogen is needed and what mass of 70 w/w% nitric acid is produced?',
  two('15.0 m³', 'H₂', f'{g(mS/1000)} kg', 'HNO₃ 70%'), [(two('15.0 m³', 'H₂', f'{g(10000/VS*63/0.7/1000)} kg', 'HNO₃ 70%'), 'أُهمل التحولان 95% و90%.'), (two('14.3 m³', 'H₂', f'{g(mS/1000)} kg', 'HNO₃ 70%'), 'ضُرب الهيدروجين في 95%؛ يُخلط بالكمية الحسابية.'), (two('15.0 m³', 'H₂', f'{g(nH*63/1000)} kg', 'HNO₃ 70%'), 'هذه كتلة HNO₃ النقي لا المحلول 70%.')],
  f'$V(\\text{{H}}_2) = 3\\times5.00 = 15.0\\ \\text{{m}}^3$. NH₃ $= 2\\times5.00\\times0.95 = 9.50\\ \\text{{m}}^3$، وNO $= 0.90\\times9.50 = 8.55\\ \\text{{m}}^3$، ولكل NO جزيء HNO₃: $8550/24.5 = {g(nH)}\\ \\text{{mol}}$ أي ${g(nH*63/1000)}\\ \\text{{kg}}$ حمض، فالمحلول 70%: ${g(mS/1000)}\\ \\text{{kg}}$.')
na = 18/100.5; xw = 82/18
cq(L26, 'CY3.4', 'محلول حمض البيركلوريك HClO₄ تركيزه 2.00 mol/dm³ و18% بالكتلة. ما تركيزه الكتلي ونسبته بكمية المادة وكثافته؟ (Cl = 35.5)', 'The 2 mol/dm³ perchloric acid (HClO₄) is 18 w/w%. Determine the mass concentration, the n/n% composition and the density of the solution.',
  f'201 g/dm³ · {g(na/(na + xw)*100)}% · 1.12 g/cm³', [(f'201 g/dm³ · 18.0% · 1.12 g/cm³', 'النسبة بكمية المادة ليست هي النسبة بالكتلة.'), (f'201 g/dm³ · {g(na/(na + xw)*100)}% · 0.201 g/cm³', 'أُخذ التركيز الكتلي كأنه الكثافة.'), (f'36.2 g/dm³ · {g(na/(na + xw)*100)}% · 1.12 g/cm³', 'ضُرب التركيز الكتلي في 0.18 بلا مبرر.')],
  f'$M = 100.5$: التركيز الكتلي $= 2.00\\times100.5 = 201\\ \\text{{g/dm}}^3$، وهي 18% من كتلة اللتر $= 1117\\ \\text{{g}}$ فالكثافة $1.12\\ \\text{{g/cm}}^3$. في 100 g: $0.179\\ \\text{{mol}}$ حمض و$4.56\\ \\text{{mol}}$ ماء: ${g(na/(na + xw)*100)}\\%$.')
write('../questions/1-26.json', 'اختبر نفسك III', L26)
