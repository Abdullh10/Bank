# الجزء 5، الدرس 3: حرارة التفاعل في المسائل الحسابية (437–445) بأسلوب السؤال المطوَّر
import numpy as np
from qlib import *
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
VS, VN = 24.5, 22.41

def pc(x):
    assert 0 <= x <= 1.0000001, x
    return f'{g(x*100)}%'

def solve(A, b):
    x = np.linalg.solve(np.array(A, float), np.array(b, float))
    assert (x > 0).all(), x; return [float(v) for v in x]

neg = lambda s: s.replace('-', '−')
E = lambda x, n=3: neg(sci(x, n)) + ' kJ'
EM = lambda x: ('+' if x > 0 else '') + neg(g(x, 4) if abs(x) >= 1000 else (f'{x:.1f}'.rstrip('0').rstrip('.'))) + ' kJ/mol'

# ---- 437 ----
dEt = (6*337 + 344 + 3.5*500) - (4*725 + 6*463)
q1 = -dEt*500/30
dCl = 436 + 243 - 2*432; q2 = -dCl*0.2/VS/2
L.append(XQ('437-A, 437-B',
  ('(1) الاحتراق التام لـ 0.500 kg من الإيثان (يتكوّن بخار الماء)؛ طاقات الروابط: ΔU(O₂) = 500، E(C–H) = 337، E(C=O) = 725، E(O–H) = 463، E(C–C) = 344 kJ/mol. (2) انفجار «غاز الكلور المتفجّر» (H₂ وCl₂ بنسبة 1 : 1) في أنبوب سعته 200 cm³ (قياسية)؛ ΔU(H₂) = 436، ΔU(Cl₂) = 243، ΔU(HCl) = 432 kJ/mol.',
   '(1) Complete combustion of 0.500 kg ethane (water vapour forms); bond energies: ΔU(O₂) = 500, E(C–H) = 337, E(C=O) = 725, E(O–H) = 463, E(C–C) = 344 kJ/mol. (2) Detonation of chlorine detonating gas (H₂ and Cl₂ 1 : 1) in a 200 cm³ test tube (standard); ΔU(H₂) = 436, ΔU(Cl₂) = 243, ΔU(HCl) = 432 kJ/mol.'),
  ('ما كمية الحرارة المتحرّرة في كل حالة؟', 'What amount of heat is liberated in each case?'),
  P(f'(1) {E(q1)}', f'(2) {E(q2)}'),
  [(P(f'(1) {E(-((6*337 + 3.5*500) - (4*725 + 6*463))*500/30)}', f'(2) {E(q2)}'), 'في (1) نُسيت رابطة C–C في الإيثان.'),
   (P(f'(1) {E(q1)}', f'(2) {E(2*q2)}'), 'في (2) عُدّ حجم الأنبوب كله هيدروجينًا، وهو نصف الخليط.'),
   (P(f'(1) {E(q1/2)}', f'(2) {E(q2)}'), 'في (1) حُسبت الحرارة لمعادلة $2\\text{C}_2\\text{H}_6 + 7\\text{O}_2$ ثم قُسمت كمية الإيثان على 2 مرة أخرى.')],
  [f'(1) $\\text{{C}}_2\\text{{H}}_6 + 3.5\\text{{O}}_2 \\to 2\\text{{CO}}_2 + 3\\text{{H}}_2\\text{{O}}$: المكسورة $6(337) + 344 + 3.5(500) = 4116$؛ المتكوّنة $4(725) + 6(463) = 5678$ ⇒ $\\Delta H = {dEt:g}$ kJ/mol.',
   f'الإيثان $500/30 = 16.67$ mol ⇒ الحرارة {E(q1)}.',
   f'(2) $\\text{{H}}_2 + \\text{{Cl}}_2 \\to 2\\text{{HCl}}$: $436 + 243 - 864 = {dCl}$ kJ؛ H₂ $= 0.200/24.5/2 = {g(0.2/VS/2)}$ mol ⇒ {E(q2)}.'],
  kind='حساب'))

# ---- 438 + 439 ----
hb = -(6*-394 + 3*-242 - 49); nbz = 5.0*0.866/78
hp = -(3*-394 + 4*-242 + 105); hbt = -(4*-394 + 5*-242 + 144)
xA = (58 - 47.5)/14; qA = 1000/VS*(xA*hp + (1 - xA)*hbt)
MB = 2.2133*VN; xB = (58 - MB)/14; qB = 11000/MB*(xB*hp + (1 - xB)*hbt)
L.append(XQ('438–439',
  ('(1) الاحتراق التام لـ 5.0 cm³ من البنزين (الكثافة 0.866 g/cm³؛ ΔfH = +49 kJ/mol) ويتكوّن بخار الماء. (2) خلط 100 cm³ من AgNO₃ ‏0.100 mol/dm³ مع 100 cm³ من NaCl ‏0.100 mol/dm³ (ΔrH = −65 kJ/mol). (3) خليط بروبان–بيوتان كثافته النسبية إلى الهيدروجين 23.75: احتراق 1.000 m³ منه (قياسية). (4) خليط بروبان–بيوتان كثافته العادية 2.2133 g/dm³: احتراق 11.00 kg منه. (ΔfH: CO₂ ‏−394، H₂O(g) ‏−242، C₃H₈ ‏−105، C₄H₁₀ ‏−144 kJ/mol)',
   '(1) Complete combustion of 5.0 cm³ benzene (density 0.866 g/cm³; ΔfH = +49 kJ/mol), forming water vapour. (2) 100 cm³ 0.100 mol/dm³ AgNO₃ is mixed with 100 cm³ 0.100 mol/dm³ NaCl (ΔrH = −65 kJ/mol). (3) A propane–butane mixture with relative density to hydrogen 23.75: combustion of 1.000 m³ (standard). (4) A propane–butane mixture of normal density 2.2133 g/dm³: combustion of 11.00 kg. (ΔfH: CO₂ −394, H₂O(g) −242, C₃H₈ −105, C₄H₁₀ −144 kJ/mol)'),
  ('ما الحرارة المتحرّرة في كل حالة؟', 'What amount of heat is liberated in each case?'),
  P(f'(1) {E(nbz*hb)}', '(2) 0.650 kJ', f'(3) {E(qA)}', f'(4) {E(qB)}'),
  [(P(f'(1) {E(nbz*hb)}', '(2) 1.30 kJ', f'(3) {E(qA)}', f'(4) {E(qB)}'), 'في (2) جُمعت كميتا الأيونين (0.0200 mol) والمتفاعل فعليًا 0.0100 mol.'),
   (P(f'(1) {E(nbz*hb)}', '(2) 0.650 kJ', f'(3) {E(1000/VS*(0.25*hp + 0.75*hbt))}', f'(4) {E(11000/MB*((1 - xB)*hp + xB*hbt))}'), 'بُدّلت نسبتا البروبان والبيوتان.'),
   (P(f'(1) {E(5.0/78*hb)}', '(2) 0.650 kJ', f'(3) {E(qA)}', f'(4) {E(qB)}'), 'في (1) أُخذ الحجم كتلةً ونُسيت الكثافة.')],
  [f'(1) $\\text{{C}}_6\\text{{H}}_6 + 7.5\\text{{O}}_2 \\to 6\\text{{CO}}_2 + 3\\text{{H}}_2\\text{{O}}$: $6(-394) + 3(-242) - 49 = {-hb:g}$ kJ/mol؛ $4.33/78 = {g(nbz)}$ mol ⇒ {E(nbz*hb)}. (2) 0.0100 mol AgCl × 65 = 0.650 kJ.',
   f'(3) $\\bar M = 47.5$ ⇒ البروبان {pc(xA)}؛ للمول: البروبان {g(hp, 4)} kJ، البيوتان {g(hbt, 4)} kJ؛ $1000/24.5 = 40.8$ mol ⇒ {E(qA)}.',
   f'(4) $\\bar M = 2.2133 \\times 22.41 = {g(MB)}$ ⇒ البروبان {pc(xB)}؛ $11000/{g(MB)} = {g(11000/MB, 4)}$ mol ⇒ {E(qB)}.'],
  kind='حساب'))

# ---- 440 + 441 ----
f1 = 6*-394 + 6*-242 + 43.54*84; f2 = 2*-394 + 3*-286 + 52.0*30
Mo = 20.885/0.373; f3 = 4*-394 + 4*-242 + 45.250*56; f4 = 12*-394 + 11*-286 + 16.53*342
L.append(XQ('440–441',
  ('(1) احتراق 1.000 g من الهكسان الحلقي يحرّر 43.54 kJ (بخار الماء). (2) احتراق 1.00 g من الإيثان يحرّر 52.0 kJ (ماء سائل). (3) ألكين مفتوح السلسلة أحادي الرابطة الثنائية: كتلة ناتج إضافة الكلور تزيد 37.3% على كتلة ناتج إضافة HCl، واحتراق 1.000 kg منه يحرّر 45250 kJ (بخار الماء). (4) احتراق 1.00 g من السكروز يحرّر 16.53 kJ (ماء سائل). (ΔfH: CO₂ ‏−394، H₂O(g) ‏−242، H₂O(l) ‏−286 kJ/mol)',
   '(1) Burning 1.000 g cyclohexane releases 43.54 kJ (water vapour). (2) Burning 1.00 g ethane releases 52.0 kJ (liquid water). (3) An open-chain monoolefin: the chlorine adduct is 37.3% heavier than the HCl adduct; burning 1.000 kg releases 45250 kJ (water vapour). (4) Burning 1.00 g saccharose releases 16.53 kJ (liquid water). (ΔfH: CO₂ −394, H₂O(g) −242, H₂O(l) −286 kJ/mol)'),
  ('ما حرارة تكوين كل مركّب (وما الألكين في (3))؟', 'What is the heat of formation of each compound (and which olefin is (3))?'),
  P(f'(1) {EM(f1)}', f'(2) {EM(f2)}', f'(3) C₄H₈ {EM(f3)}', f'(4) {EM(f4)}'),
  [(P(f'(1) {EM(-f1)}', f'(2) {EM(-f2)}', f'(3) C₄H₈ {EM(-f3)}', f'(4) {EM(-f4)}'), 'عُكست الإشارة.'),
   (P(f'(1) {EM(f1)}', f'(2) {EM(2*-394 + 3*-242 + 52.0*30)}', f'(3) C₄H₈ {EM(f3)}', f'(4) {EM(12*-394 + 11*-242 + 16.53*342)}'), 'في (2) و(4) استُعملت حرارة بخار الماء، والماء سائل.'),
   (P(f'(1) {EM(f1)}', f'(2) {EM(f2)}', f'(3) C₃H₆ {EM(3*-394 + 3*-242 + 45.250*42)}', f'(4) {EM(f4)}'), 'في (3) أُخذت النسبة $71/36.5$ مباشرة دون كتلة الألكين، فاختير البروبين.')],
  [f'(1) $\\text{{C}}_6\\text{{H}}_{{12}} + 9\\text{{O}}_2 \\to 6\\text{{CO}}_2 + 6\\text{{H}}_2\\text{{O}}$؛ $\\Delta_c H = -43.54 \\times 84 = -3657$ ⇒ $\\Delta_f H = -2364 - 1452 + 3657 = {g(f1, 4)}$. (2) $-52.0 \\times 30 = -1560$ ⇒ $-788 - 858 + 1560 = {g(f2)}$.',
   f'(3) $M + 71 = 1.373(M + 36.5)$ ⇒ $M = {g(Mo)}$ ⇒ C₄H₈؛ $\\Delta_c H = -45.25 \\times 56 = -2534$ ⇒ $-1576 - 968 + 2534 = {g(f3)}$.',
   f'(4) $\\text{{C}}_{{12}}\\text{{H}}_{{22}}\\text{{O}}_{{11}} + 12\\text{{O}}_2 \\to 12\\text{{CO}}_2 + 11\\text{{H}}_2\\text{{O(l)}}$: $-16.53 \\times 342 = -5653$ ⇒ $-4728 - 3146 + 5653 = {g(f4, 4)}$ kJ/mol.'],
  kind='حساب'))

# ---- 442 + 443-A ----
qcu = (-770 + 5*-242 + 2280)*100/249.6; mC = qcu/394*12
qhg = 180.8*3.5/VS/0.2; mCH4 = qhg/803.1*16
qco = 172/2*1/VN*6; mC2 = qco/394*12
L.append(XQ('442, 443-A',
  ('(1) لإزالة ماء التبلّر من 100 g من CuSO₄·5H₂O (يتكوّن بخار الماء) تُستعمل كل حرارة احتراق كربون. (2) 2 HgO(s) → 2 Hg(l) + O₂(g)، ΔfH[HgO] = −90.4 kJ/mol؛ لإنتاج 3.50 dm³ من O₂ (قياسية) تُحرق كمية من الغاز الطبيعي (ميثان، بخار الماء) لا يصل منها إلى التفاعل إلا 20%. (3) لإنتاج 1.000 dm³ من CO (عادية) بالتفاعل C + CO₂ → 2 CO تُقدَّم الحرارة بفائض 500% من احتراق الكربون. (ΔfH: CuSO₄ ‏−770، CuSO₄·5H₂O ‏−2280، H₂O(g) ‏−242، CO₂ ‏−394، CO ‏−111، CH₄ ‏−74.9 kJ/mol)',
   '(1) To remove the crystal water from 100 g CuSO₄·5H₂O (water vapour forms), all the heat of burning carbon is used. (2) 2 HgO(s) → 2 Hg(l) + O₂(g), ΔfH[HgO] = −90.4 kJ/mol; to produce 3.50 dm³ O₂ (standard), natural gas (methane, water vapour) is burned and only 20% of its energy reaches the reaction. (3) To produce 1.000 dm³ CO (normal) by C + CO₂ → 2 CO, the heat is supplied with a 500% excess by burning carbon. (ΔfH: CuSO₄ −770, CuSO₄·5H₂O −2280, H₂O(g) −242, CO₂ −394, CO −111, CH₄ −74.9 kJ/mol)'),
  ('ما كتلة الوقود المحترق في كل حالة؟', 'What mass of fuel is burned in each case?'),
  P(f'(1) C {g(mC)} g', f'(2) CH₄ {g(mCH4)} g', f'(3) C {g(mC2)} g'),
  [(P(f'(1) C {g(mC)} g', f'(2) CH₄ {g(mCH4*0.2)} g', f'(3) C {g(mC2)} g'), 'في (2) أُخذت الحرارة اللازمة دون القسمة على 20%.'),
   (P(f'(1) C {g(mC)} g', f'(2) CH₄ {g(mCH4)} g', f'(3) C {g(mC2*5/6)} g'), 'في (3) فُسّر فائض 500% بأنه خمسة أضعاف، والصحيح ستة أضعاف (100% + 500%).'),
   (P(f'(1) C {g((-770 + 5*-286 + 2280)*100/249.6/394*12)} g', f'(2) CH₄ {g(mCH4)} g', f'(3) C {g(mC2)} g'), 'في (1) استُعملت حرارة الماء السائل.')],
  [f'(1) $\\text{{CuSO}}_4\\cdot5\\text{{H}}_2\\text{{O}} \\to \\text{{CuSO}}_4 + 5\\text{{H}}_2\\text{{O(g)}}$: $-770 - 1210 + 2280 = +300$ kJ/mol؛ 100 g = 0.4006 mol ⇒ {g(qcu)} kJ ⇒ C $= {g(qcu)}/394 \\times 12 = {g(mC)}$ g.',
   f'(2) لكل مول O₂: $+180.8$ kJ؛ O₂ 0.1429 mol ⇒ 25.8 kJ؛ مع 20%: {g(qhg)} kJ؛ CH₄ يعطي 803.1 kJ/mol ⇒ {g(mCH4)} g.',
   f'(3) $+172$ kJ لكل 2 CO؛ CO $= 1/22.41 = 0.04462$ ⇒ 3.84 kJ؛ ×6 = {g(qco)} kJ ⇒ C {g(mC2)} g.'],
  kind='حساب', note='(في جدول المرجع «CuSO₄×H₂O»، والقيمة −2280 لخماسي الماء.)'))

# ---- 443-B, 443-C ----
hw = -111 + 74.9 + 242; nco = 1000/VS/4; vch4 = nco*hw/891.1*VS
hd = 226.9 + 2*74.9; burned = 4*hd/803.1; frac = burned/(2 + burned)
L.append(XQ('443-B, 443-C',
  ('(1) الغاز المائي: CH₄(g) + H₂O(g) → CO(g) + 3 H₂(g)؛ تُقدَّم الطاقة لتحضير 1.000 m³ منه (قياسية) باحتراق الميثان إلى CO₂ وماء سائل. (2) يُحضَّر الأسيتيلين بالتفكك الحراري للميثان (ويتكوّن الهيدروجين ناتجًا ثانويًا)، وتُقدَّم الطاقة بفائض 300% بحرق جزء من الميثان (بخار الماء). (ΔfH: CH₄ ‏−74.9، CO ‏−111، C₂H₂ ‏+226.9، CO₂ ‏−394، H₂O(g) ‏−242، H₂O(l) ‏−286 kJ/mol)',
   '(1) Gas water: CH₄(g) + H₂O(g) → CO(g) + 3 H₂(g); the energy to prepare 1.000 m³ of it (standard) comes from burning methane to CO₂ and liquid water. (2) Acetylene is made by thermal dissociation of methane (hydrogen is a by-product); the energy is supplied with a 300% excess by burning part of the methane (water vapour). (ΔfH: CH₄ −74.9, CO −111, C₂H₂ +226.9, CO₂ −394, H₂O(g) −242, H₂O(l) −286 kJ/mol)'),
  ('ما حجم الميثان المحروق لتوفير الطاقة في (1)، وما النسبة الحجمية للميثان المحروق من الميثان الكلي في (2)؟', 'What volume of methane is burned for energy in (1), and what percent of the total methane volume is burned in (2)?'),
  P(f'(1) {g(vch4)} dm³', f'(2) {pc(frac)}'),
  [(P(f'(1) {g(vch4*4)} dm³', f'(2) {pc(frac)}'), 'في (1) عُدّ الغاز المائي كله CO، وهو ربع الكمية.'),
   (P(f'(1) {g(vch4)} dm³', f'(2) {pc(3*hd/803.1/(2 + 3*hd/803.1))}'), 'في (2) فُسّر فائض 300% بثلاثة أضعاف لا أربعة.'),
   (P(f'(1) {g(nco*hw/803.1*VS)} dm³', f'(2) {pc(frac)}'), 'في (1) استُعملت حرارة الاحتراق مع بخار الماء (803.1)، والماء سائل.')],
  [f'(1) $\\Delta H = -111 + 74.9 + 242 = +{g(hw, 4)}$ kJ؛ 1.000 m³ = 40.8 mol (CO : H₂ = 1 : 3) ⇒ CO {g(nco, 4)} mol ⇒ {g(nco*hw, 4)} kJ.',
   f'احتراق CH₄ إلى ماء سائل: $-394 - 572 + 74.9 = -891.1$ kJ/mol ⇒ {g(nco*hw/891.1)} mol ⇒ {g(vch4)} dm³.',
   f'(2) $2\\text{{CH}}_4 \\to \\text{{C}}_2\\text{{H}}_2 + 3\\text{{H}}_2$: $+{g(hd, 4)}$ kJ؛ مع فائض 300% يلزم $4 \\times {g(hd, 4)}$ kJ ⇒ {g(burned)} mol CH₄ لكل 2 mol متفكك ⇒ {pc(frac)}.'],
  kind='حساب'))

# ---- 444 ----
x2 = solve([[16, 30, 28], [1, 1, 1], [803.1, 1429.4, 0]], [1.1122*VS, 1, 25982/(1000/VS)])
a3 = (2045 - 52584/50)/(2045 - 803.1)
x4 = solve([[1, 2], [891.1, 569]], [0.2/VS, 6.284])
x4b = solve([[1, 2], [803.1, 569]], [0.2/VS, 6.284]); nn3 = [x4b[0]/(0.2/VS), x4b[1]/(0.2/VS), x4b[1]/(0.2/VS)]
L.append(XQ('444-B, 444-C, 444-D',
  ('(1) خليط ميثان–إيثان–نيتروجين كثافته 1.1122 g/dm³ (قياسية)، واحتراق 1.000 m³ منه يحرّر 25982 kJ (بخار الماء). (2) احتراق 1.225 m³ (قياسية) من ميثان–بروبان يحرّر 52584 kJ (بخار الماء). (3) خليط ميثان–أول أكسيد الكربون–هيدروجين، فيه كمية CO تساوي كمية H₂: احتراق 200.0 cm³ (قياسية) منه حتى يتكثف الماء يحرّر 6.284 kJ. (لكل مول: CH₄ ‏803.1 (بخار) أو 891.1 (سائل)، C₂H₆ ‏1429.4، C₃H₈ ‏2045، CO ‏283، H₂ ‏286 kJ)',
   '(1) A methane–ethane–nitrogen mixture of density 1.1122 g/dm³ (standard); burning 1.000 m³ releases 25982 kJ (water vapour). (2) Burning 1.225 m³ (standard) methane–propane releases 52584 kJ (water vapour). (3) A methane–carbon monoxide–hydrogen mixture with equal amounts of CO and H₂: burning 200.0 cm³ (standard) and letting the water condense releases 6.284 kJ. (Per mol: CH₄ 803.1 (vapour) or 891.1 (liquid), C₂H₆ 1429.4, C₃H₈ 2045, CO 283, H₂ 286 kJ)'),
  ('ما التركيب الحجمي لكل خليط (بترتيب ذكر المكوّنات)؟', 'What is the V/V% composition of each mixture (in the order named)?'),
  P('(1) ' + ' : '.join(g(v*100) for v in x2), f'(2) {g(a3*100)} : {g((1 - a3)*100)}', '(3) 80.0 : 10.0 : 10.0'),
  [(P('(1) ' + ' : '.join(g(v*100) for v in x2), f'(2) {g((1 - a3)*100)} : {g(a3*100)}', '(3) 80.0 : 10.0 : 10.0'), 'في (2) بُدّل الميثان والبروبان.'),
   (P('(1) ' + ' : '.join(g(v*100) for v in x2), f'(2) {g(a3*100)} : {g((1 - a3)*100)}', '(3) ' + ' : '.join(g(v*100) for v in nn3)), 'في (3) استُعملت حرارة الميثان مع بخار الماء (803.1)، والماء تكثّف.'),
   (P('(1) ' + ' : '.join(g(v*100) for v in [x2[1], x2[0], x2[2]]), f'(2) {g(a3*100)} : {g((1 - a3)*100)}', '(3) 80.0 : 10.0 : 10.0'), 'في (1) بُدّل الميثان والإيثان.')],
  [f'(1) $\\bar M = 1.1122 \\times 24.5 = 27.25$؛ $16a + 30b + 28c = 27.25$، $a + b + c = 1$، $803.1a + 1429.4b = 25982/40.82 = 636.6$ ⇒ {g(x2[0])}، {g(x2[1])}، {g(x2[2])}.',
   f'(2) 50.0 mol ⇒ 1051.7 kJ/mol: $803.1a + 2045(1 - a) = 1051.7$ ⇒ $a = {g(a3)}$.',
   f'(3) $a + 2b = 0.2/24.5 = 0.008163$، $891.1a + (283 + 286)b = 6.284$ ⇒ CH₄ {g(x4[0])}، CO = H₂ = {g(x4[1])} mol.'],
  kind='تحليل'))

# ---- 445 ----
y1 = solve([[40.3, 58.3], [146, 110]], [39.23, 104.9]); y2 = solve([[120, 78], [222, 98]], [14.80, 24.3])
L.append(XQ('445',
  ('(1) يُذاب 39.23 g من MgO–Mg(OH)₂ في حمض الهيدروكلوريك فيتحرّر 104.9 kJ. (2) يُذاب 14.80 g من Al₂O₃·H₂O–Al(OH)₃ في حمض الهيدروكلوريك فيتحرّر 24.3 kJ.',
   '(1) 39.23 g MgO–Mg(OH)₂ dissolves in hydrochloric acid releasing 104.9 kJ. (2) 14.80 g Al₂O₃·H₂O–Al(OH)₃ dissolves in hydrochloric acid releasing 24.3 kJ.'),
  ('ما النسبة الكتلية للمكوّن الأول في كل خليط؟', 'What is the w/w% of the first component in each mixture?'),
  P(f'(1) MgO {pc(y1[0]*40.3/39.23)}', f'(2) Al₂O₃·H₂O {pc(y2[0]*120/14.8)}'),
  [(P(f'(1) MgO {pc(y1[0]/sum(y1))}', f'(2) Al₂O₃·H₂O {pc(y2[0]/sum(y2))}'), 'هذه النسب المولية.'),
   (P(f'(1) MgO {pc(y1[1]*58.3/39.23)}', f'(2) Al₂O₃·H₂O {pc(y2[1]*78/14.8)}'), 'أُعطيت نسبة المكوّن الثاني.'),
   (P(f'(1) MgO {pc(y1[0]*40.3/39.23)}', f'(2) Al₂O₃·H₂O {pc(y2[1]*78/14.8)}'), 'في (2) أُعطيت نسبة Al(OH)₃.')],
  ['(1) $\\text{MgO} + 2\\text{H}^+ \\to \\text{Mg}^{2+} + \\text{H}_2\\text{O}$: $-462 - 286 + 602 = -146$؛ $\\text{Mg(OH)}_2 + 2\\text{H}^+$: $-462 - 572 + 924 = -110$ kJ/mol.',
   f'$40.3a + 58.3b = 39.23$، $146a + 110b = 104.9$ ⇒ $a = {g(y1[0])}$، $b = {g(y1[1])}$.',
   f'(2) $\\text{{Al}}_2\\text{{O}}_3\\cdot\\text{{H}}_2\\text{{O}} + 6\\text{{H}}^+ \\to 2\\text{{Al}}^{{3+}} + 4\\text{{H}}_2\\text{{O}}$: $-1050 - 1144 + 1972 = -222$؛ $\\text{{Al(OH)}}_3 + 3\\text{{H}}^+$: $-525 - 858 + 1285 = -98$ ⇒ $a = {g(y2[0])}$، $b = {g(y2[1])}$.'],
  stimulus={'headers': ['المادة / Substance', 'ΔfH (kJ/mol)'], 'rows': [['MgO(s)', '−602'], ['Mg(OH)₂(s)', '−924'], ['Mg²⁺(aq)', '−462'], ['Al₂O₃·H₂O(s)', '−1972'], ['Al(OH)₃(s)', '−1285'], ['Al³⁺(aq)', '−525'], ['H₂O(l)', '−286'], ['H⁺(aq)', '0']]},
  kind='تحليل'))

write('../questions/5-3.json', 'حرارة التفاعل في المسائل الحسابية', L)
