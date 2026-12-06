# الجزء 4، الدرسان 8 و9: اختبر نفسك VIII (مخاليط، تفاعلات غير عضوية) وIX (مخاليط، تفاعلات عضوية)
from qlib import *
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
VS, VN = 24.5, 22.41

def pc(x):
    assert 0 <= x <= 1.0000001, x
    return f'{g(x*100)}%'

def two(s1, s2, b1, c1, c2, b2):
    """حل $s_1 a + s_2 b = b_1$ و$c_1 a + c_2 b = b_2$."""
    d = s1*c2 - s2*c1; a, b = (b1*c2 - s2*b2)/d, (s1*b2 - b1*c1)/d
    assert a > 0 and b > 0, (a, b); return a, b

# ======== CY VIII ========
bc = 0.245/VS*197.3; mt = bc + 0.527
bcx = 0.245/VN*197.3; mtx = bcx + 0.527
nm = 2*0.280/VS; rb, k = two(1, 1, nm, 85.5, 39.1, 1.00)
cs, rb2 = two(1, 1, nm/2, 132.9, 85.5, 1.00)
L.append(XQ('CY VIII 1–2',
  ('(1) أُذيب خليط BaCO₃–BaSO₄ في حمض الهيدروكلوريك فانطلق 245 cm³ من الغاز (قياسية) وبقي 527.0 mg من صلب غير ذائب (المحلول ما زال حمضيًا). (2) 1.00 g من سبيكة فلزين قلويين متتاليين في المجموعة يتفاعل مع 50 cm³ من الماء ثم يُخفّف المحلول إلى 500 cm³؛ وانطلق 280 cm³ من H₂ (قياسية).',
   '(1) A BaCO₃–BaSO₄ mixture was dissolved in hydrochloric acid: 245 cm³ gas (standard) evolved and 527.0 mg insoluble solid remained (the solution is still acidic). (2) 1.00 g of an alloy of two alkali metals one below the other is reacted with 50 cm³ water, then diluted to 500 cm³; 280 cm³ H₂ (standard) evolved.'),
  ('ما كتلة الخليط (1) ونسبة BaCO₃ فيه، وما الفلزان في (2) ونسبة الأخف بالمول، وتركيز OH⁻؟', 'What are the mass of mixture (1) and its w/w% BaCO₃, the metals in (2) with the n/n% of the lighter, and [OH⁻]?'),
  P(f'(1) {g(mt)} g · BaCO₃ {pc(bc/mt)}', f'(2) K–Rb · K {pc(k/nm)}', f'[OH⁻] {g(nm/0.5)} mol/dm³'),
  [(P(f'(1) {g(mt)} g · BaCO₃ {pc(bc/mt)}', f'(2) K–Rb · K {pc(k/nm)}', f'[OH⁻] {g(nm/0.05)} mol/dm³'), 'حُسب التركيز في 50 cm³ قبل التخفيف.'),
   (P(f'(1) {g(mt)} g · BaCO₃ {pc(bc/mt)}', f'(2) Rb–Cs · Rb {pc(rb2/(nm/2))}', f'[OH⁻] {g(nm/2/0.5)} mol/dm³'), 'أُخذت كمية الفلز = كمية H₂، فصارت الكتلة المولية المتوسطة 87.5 واختير Rb–Cs.'),
   (P(f'(1) {g(mtx)} g · BaCO₃ {pc(bcx/mtx)}', f'(2) K–Rb · K {pc(k/nm)}', f'[OH⁻] {g(nm/0.5)} mol/dm³'), 'في (1) استُعمل الحجم المولي العادي 22.41.')],
  [f'(1) CO₂ $= 0.245/24.5 = 0.0100$ ⇒ BaCO₃ {g(bc, 4)} g؛ BaSO₄ لا يذوب: 0.527 g ⇒ الكتلة {g(mt)} g.',
   f'(2) $2\\text{{M}} + 2\\text{{H}}_2\\text{{O}} \\to 2\\text{{MOH}} + \\text{{H}}_2$: الفلز $= 2 \\times 0.0114 = {g(nm)}$ ⇒ $\\bar{{M}} = {g(1/nm)}$ بين K (39.1) وRb (85.5).',
   f'$39.1a + 85.5b = 1.00$ ⇒ K {g(k)}، Rb {g(rb)} mol؛ OH⁻ $= {g(nm)}/0.500 = {g(nm/0.5)}$ mol/dm³.'],
  kind='تحليل'))

# ---- 3 + 4 ----
fe, ni = two(3, 2, 0.09, 55.8, 58.7, 2.319)
z, al = two(1, 1.5, 0.06, 65.4, 27.0, 3.06 - 0.558)
zx, alx = two(1, 1.5, 0.07, 65.4, 27.0, 3.06)
L.append(XQ('CY VIII 3–4',
  ('(1) تؤكسَد 2.3190 g من سبيكة حديد–نيكل بفائض من الكلور فيتكوّن 5.5140 g من صلب يختلف فيه عددا تأكسد الفلزين (Fe = 55.8، Ni = 58.7). (2) 3.06 g من خليط خارصين–ألومنيوم–حديد يطلق 1.715 dm³ من H₂ مع فائض HCl و1.470 dm³ مع فائض NaOH (قياسية).',
   '(1) 2.3190 g iron–nickel alloy is oxidised with excess chlorine: 5.5140 g solid forms in which the oxidation numbers of the two metals differ (Fe = 55.8, Ni = 58.7). (2) 3.06 g zinc–aluminium–iron mixture evolves 1.715 dm³ H₂ with excess HCl and 1.470 dm³ with excess NaOH (standard).'),
  ('ما نسبة الحديد الكتلية في (1) وحجم H₂ الذي تطلقه العينة مع HCl عند 25 °C، وما التركيب المولي في (2)؟', 'What is the w/w% Fe in (1) and the H₂ volume the sample evolves with HCl at 25 °C, and the n/n% composition in (2)?'),
  P(f'(1) Fe {pc(fe*55.8/2.319)} · 0.980 dm³', '(2) Zn 50.0 : Al 33.3 : Fe 16.7'),
  [(P(f'(1) Fe {pc(fe*55.8/2.319)} · 1.47 dm³', '(2) Zn 50.0 : Al 33.3 : Fe 16.7'), 'في (1) عُدّ الحديد يعطي FeCl₃ مع الحمض أيضًا (1.5 H₂ لكل مول)، والحمض يعطي Fe²⁺.'),
   (P(f'(1) Fe {pc(ni*58.7/2.319)} · 0.980 dm³', '(2) Zn 50.0 : Al 33.3 : Fe 16.7'), 'في (1) أُعطيت نسبة النيكل.'),
   (P(f'(1) Fe {pc(fe*55.8/2.319)} · 0.980 dm³', f'(2) Zn {g(zx/(zx + alx)*100)} : Al {g(alx/(zx + alx)*100)} : Fe 0'), 'في (2) نُسب H₂ مع HCl كله إلى Zn وAl، ونُسي الحديد.')],
  [f'(1) Cl $= (5.5140 - 2.3190)/35.5 = 0.0900$ mol: FeCl₃ وNiCl₂ ⇒ $3a + 2b = 0.0900$، $55.8a + 58.7b = 2.319$ ⇒ Fe {g(fe)}، Ni {g(ni)} mol.',
   'مع HCl: Fe → Fe²⁺، Ni → Ni²⁺ ⇒ H₂ $= 0.0400$ mol ⇒ $0.0400 \\times 24.5 = 0.980$ dm³.',
   '(2) NaOH يذيب Zn وAl: H₂ 0.0600؛ HCl: 0.0700 ⇒ Fe 0.0100 (0.558 g)؛ $z + 1.5a = 0.0600$، $65.4z + 27a = 2.502$ ⇒ Zn 0.0300، Al 0.0200.'],
  kind='تحليل',
  note='(تكييف: في المرجع 1.1715 dm³ مع HCl، وهو أقل من حجم NaOH وهذا مستحيل؛ استُعمل 1.715 dm³ الذي يعطي حلًّا صحيحًا.)'))

# ---- 5 ----
ag = 0.717/143.4; cu = 0.795/79.5; h = 0.419/VS
zn, mg = two(1, 1, h, 65.4, 24.3, 2 - ag*107.9 - cu*63.5)
W = [ag*107.9/2, cu*63.5/2, zn*65.4/2, mg*24.3/2]
znx, mgx = two(1, 1, h, 65.4, 24.3, 2 - ag*107.9 - 0.795)
Wx = [ag*107.9/2, 0.795/2, znx*65.4/2, mgx*24.3/2]
R = lambda w: ' : '.join(g(v*100) for v in w)
L.append(XQ('CY VIII 5',
  ('2.0000 g من سبيكة فضة–نحاس–خارصين–مغنيسيوم مع فائض HCl يطلق 419 cm³ من H₂ (قياسية). الجزء غير الذائب يُرشّح ويُذاب في حمض النيتريك المركّز؛ من المحلول يُرسّب 0.7170 g من راسب أبيض بحمض الهيدروكلوريك. بعد إزالته يُقلوَن المحلول بـ NaOH، ويُسخّن الراسب الأزرق حتى ثبات الكتلة فيبقى 0.7950 g من مركّب أسود.',
   '2.0000 g silver–copper–zinc–magnesium alloy with excess HCl evolves 419 cm³ H₂ (standard). The insoluble part is filtered and dissolved in concentrated nitric acid; 0.7170 g white precipitate is deposited from it with HCl. After its removal the solution is made alkaline with NaOH, and the blue precipitate is heated to constant mass: 0.7950 g black compound.'),
  ('ما التركيب الكتلي (Ag : Cu : Zn : Mg)؟', 'What is the w/w% composition (Ag : Cu : Zn : Mg)?'),
  R(W),
  [(R(Wx), 'عُدّ المركّب الأسود نحاسًا فلزيًا، وهو CuO.'),
   (R([W[1], W[0], W[2], W[3]]), 'نُسب الراسب الأبيض إلى النحاس والأسود إلى الفضة.'),
   (R([ag*107.9/2, cu*63.5/2, mg*65.4/2, zn*24.3/2]), 'بُدّلت كميتا الخارصين والمغنيسيوم بعد حل المعادلتين.')],
  [f'HCl يذيب Zn وMg فقط: $z + m = {g(h, 4)}$. الراسب الأبيض AgCl: $0.7170/143.4 = 0.00500$ ⇒ Ag 0.540 g.',
   f'Cu²⁺ + 2 OH⁻ → Cu(OH)₂ (أزرق) → CuO (أسود) 0.795/79.5 = 0.0100 ⇒ Cu 0.635 g.',
   f'Zn + Mg $= 2.0000 - 0.540 - 0.635 = {g(2 - ag*107.9 - cu*63.5, 4)}$ g ⇒ $65.4z + 24.3m$ ⇒ Zn {g(zn)}، Mg {g(mg)} mol.'],
  kind='تحليل'))

write('../questions/4-8.json', 'اختبر نفسك VIII', L)

# ======== CY IX ========
L = []
nb = 6.25/160; al, ac = two(1, 1, nb, 58, 72, 2.50)
eth = 2*0.3471/VS - 0.01835; X2 = [eth, 0.01, 0.01835]; m2 = 46*eth + 0.44 + 60*0.01835
L.append(XQ('CY IX 1–2',
  ('(1) 2.50 g من خليط بروب-2-إن-1-ول وحمض البروبينويك يضيف 6.25 g من البروم (Br = 80). (2) ثلاث عينات متساوية من إيثانول–إيثانال–حمض الأسيتيك: الأولى ترسّب 2.16 g من الفضة من محلول نترات الفضة الأمونياكي، والثانية تتعادل مع 36.7 cm³ من NaOH ‏0.50 mol/dm³، والثالثة تطلق 347.1 cm³ من H₂ (قياسية) مع فائض الصوديوم.',
   '(1) 2.50 g propenol (2-propene-1-ol) and propenoic acid attaches 6.25 g bromine (Br = 80). (2) Three identical samples of ethanol–ethanal–acetic acid: the first precipitates 2.16 g silver from ammoniacal silver nitrate, the second is neutralised by 36.7 cm³ 0.50 mol/dm³ NaOH, the third evolves 347.1 cm³ H₂ (standard) with excess sodium.'),
  ('ما النسبة المولية للكحول في (1)، وكتلة العينة والتركيب المولي في (2)؟', 'What is the n/n% of the alcohol in (1), and the sample mass and n/n% composition in (2)?'),
  P(f'(1) {pc(al/nb)}', f'(2) {g(m2)} g · ' + ' : '.join(g(v/sum(X2)*100) for v in X2)),
  [(P(f'(1) {pc(al*58/2.5)}', f'(2) {g(m2)} g · ' + ' : '.join(g(v/sum(X2)*100) for v in X2)), 'في (1) أُعطيت النسبة الكتلية.'),
   (P(f'(1) {pc(al/nb)}', f'(2) {g(46*0.01835 + 0.44 + 60*0.01835)} g · ' + ' : '.join(g(v/0.04670*100) for v in [0.01835, 0.01, 0.01835])), 'في (2) عُدّت الكحول كمية الحمض نفسها (0.01835) دون استعمال بيانات H₂.'),
   (P(f'(1) {pc(ac/nb)}', f'(2) {g(m2)} g · ' + ' : '.join(g(v/sum(X2)*100) for v in X2)), 'في (1) أُعطيت نسبة الحمض.')],
  [f'(1) لكلٍّ رابطة C=C واحدة ⇒ $n = 6.25/160 = {g(nb, 4)}$؛ $58a + 72b = 2.50$ ⇒ الكحول {g(al)}، الحمض {g(ac)} mol.',
   '(2) Ag 0.0200 ⇒ الإيثانال 0.0100؛ NaOH 0.01835 ⇒ الحمض.',
   f'H₂ $= 0.3471/24.5 = 0.01417$ ⇒ الكحول + الحمض 0.02834 ⇒ الإيثانول {g(eth)} ⇒ الكتلة {g(m2)} g.'],
  kind='تحليل'))

# ---- 3 + 4 ----
a3 = 132/162; ab3 = 210/215.8; b3 = ab3 - a3; c3 = 1 - ab3
lo, hi = 1e-6, 4.70/80 - 1e-6
f = lambda a: 32*a + 46*(4.70 - 80*a)/142 - (2*a + 3*(4.70 - 80*a)/142)/(a + 2*(4.70 - 80*a)/142)
for _ in range(200):
    mid = (lo + hi)/2
    if f(lo)*f(mid) <= 0: hi = mid
    else: lo = mid
a4 = lo; b4 = (4.70 - 80*a4)/142; m4 = 32*a4 + 46*b4
L.append(XQ('CY IX 3–4',
  ('(1) الكتلة المولية المتوسطة لخليط جلوكوز–مالتوز–سكروز 210 g/mol، وكتلة الفضة المترسّبة في تفاعل مرآة الفضة تساوي كتلة الخليط (Ag = 107.9). (2) كتلة خليط ميثانول–إيثانول بالغرام تساوي النسبة بين كميتي الماء وCO₂ الناتجين عن احتراقه، ومجموع كتلتي الماء وCO₂ ‏4.70 g.',
   '(1) The average molar mass of a glucose–maltose–saccharose mixture is 210 g/mol, and the mass of silver precipitated in the silver mirror reaction equals the mass of the mixture (Ag = 107.9). (2) The mass (in grams) of a methanol–ethanol mixture equals the amount ratio of water to CO₂ formed in its combustion; the total mass of water and CO₂ is 4.70 g.'),
  ('ما التركيب المولي في (1)، وكتلة الخليط (2) ونسبة الميثانول المولية؟', 'What is the n/n% composition in (1), and the mass of mixture (2) and its n/n% methanol?'),
  P('(1) ' + ' : '.join(g(v*100) for v in [a3, b3, c3]), f'(2) {g(m4)} g · CH₃OH {pc(a4/(a4 + b4))}'),
  [(P('(1) ' + ' : '.join(g(v*100) for v in [a3, c3, b3]), f'(2) {g(m4)} g · CH₃OH {pc(a4/(a4 + b4))}'), 'في (1) بُدّل المالتوز والسكروز: السكروز لا يرسّب الفضة.'),
   (P('(1) ' + ' : '.join(g(v*100) for v in [a3, b3, c3]), f'(2) {g(m4)} g · CH₃OH {pc(b4/(a4 + b4))}'), 'في (2) أُعطيت نسبة الإيثانول.'),
   (P('(1) ' + ' : '.join(g(v*100) for v in [a3, 1 - a3, 0.0]), f'(2) {g(m4)} g · CH₃OH {pc(a4/(a4 + b4))}'), 'في (1) استُعملت الكتلة المولية المتوسطة وحدها فأُهمل السكروز.')],
  ['(1) لكل مول: $180a + 342(1 - a) = 210$ ⇒ الجلوكوز $a = 0.815$؛ الجلوكوز والمالتوز مختزلان (2 Ag): $215.8(a + b) = 210$ ⇒ $a + b = 0.973$.',
   '(2) CO₂ $a + 2b$، H₂O $2a + 3b$: $44(a + 2b) + 18(2a + 3b) = 4.70$ ⇒ $80a + 142b = 4.70$.',
   f'$32a + 46b = \\dfrac{{2a + 3b}}{{a + 2b}}$ ⇒ (بالتجريب العددي) $a = {g(a4)}$، $b = {g(b4)}$ ⇒ الكتلة {g(m4)} g.'],
  kind='تحليل'))

# ---- 5 ----
x5 = [0.02, 0.01, 0.02]; M5 = [68, 84, 58]
w5 = [a*b/3.36 for a, b in zip(x5, M5)]
L.append(XQ('CY IX 5',
  ('بُخّر 3.36 g من سائل إيزوبرين–هكسان حلقي–أسيتون في 10.0 dm³ من الأكسجين (قياسية) وأُحرق تمامًا. مُرّر الغاز الساخن في حمض كبريتيك مركّز فزادت كتلته 3.60 g، ثم في محلول KOH فزادت كتلته 9.68 g، وبقي 2.41 dm³ من الغاز في الظروف الأصلية.',
   '3.36 g isoprene–cyclohexane–acetone liquid was vaporised in 10.0 dm³ oxygen (standard) and burned completely. The hot gas was taken through concentrated sulphuric acid, whose mass increased by 3.60 g, then through KOH, whose mass increased by 9.68 g; 2.41 dm³ gas remained in the original state.'),
  ('ما التركيب الكتلي والمولي للخليط؟', 'What is the w/w% and n/n% composition of the mixture?'),
  P('w/w ' + ' : '.join(g(v*100) for v in w5), 'n/n 40.0 : 20.0 : 40.0'),
  [(P('w/w ' + ' : '.join(g(v*100) for v in w5), 'n/n 20.0 : 40.0 : 40.0'), 'بُدّلت كميتا الإيزوبرين والهكسان الحلقي في النسبة المولية.'),
   (P('w/w 40.0 : 20.0 : 40.0', 'n/n ' + ' : '.join(g(v*100) for v in w5)), 'بُدّلت النسبتان الكتلية والمولية.'),
   (P('w/w ' + ' : '.join(g(v*100) for v in w5), 'n/n 40.0 : 40.0 : 20.0'), 'بُدّلت كميتا الهكسان الحلقي والأسيتون في النسبة المولية.')],
  ['H₂SO₄ يمتص الماء: $3.60/18 = 0.200$؛ KOH يمتص CO₂: $9.68/44 = 0.220$؛ الإيزوبرين C₅H₈ وحده يعطي CO₂ أكثر من الماء بمول لكل مول.',
   '$5a + 6b + 3c = 0.220$ و$4a + 6b + 3c = 0.200$ ⇒ $a = 0.0200$؛ $84b + 58c = 3.36 - 1.36 = 2.00$ و$6b + 3c = 0.120$ ⇒ $b = 0.0100$، $c = 0.0200$.',
   'تحقّق: O₂ المستهلك $7a + 9b + 4c = 0.310$، والمتبقي $0.408 - 0.310 = 0.098$ mol $= 2.41$ dm³ ✓.'],
  kind='تحليل'))

write('../questions/4-9.json', 'اختبر نفسك IX', L)
