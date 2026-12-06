# الجزء 6، الدرس 3: تطبيقات النسبة المئوية بالكتلة (474–488) بأسلوب السؤال المطوَّر
from qlib import *
g = sig
VS = 24.5; VN = 22.41

def pc(x):
    assert 0 < x < 1, x
    return f'{g(x*100)}%'

def gm(x, n=3):
    assert x > 0, x
    return f'{g(x, n)} g'

def cm(x, n=3):
    assert x > 0, x
    return f'{g(x, n)} cm³'

P2O5, H3PO4, SO3, H2SO4 = 142.0, 98.0, 80.0, 98.0
kP = 2*H3PO4/P2O5; kS = H2SO4/SO3   # كتلة الحمض الناتجة من 1 g أكسيد

L = []
# 474 + 476
a = 50*kP/0.45; b = 100*kS/0.60; c = 80*kP/0.20 - 80; d = 50*kS/0.50 - 50
L.append(MQ('474, 476',
  ('تُحضَّر أحماض من أكاسيدها اللافلزية: P₂O₅ + 3 H₂O → 2 H₃PO₄ وSO₃ + H₂O → H₂SO₄. (1) محلول H₃PO₄ تركيزه 45% من 50.0 g من P₂O₅؛ (2) محلول H₂SO₄ تركيزه 60% من 100 g من SO₃؛ (3) محلول H₃PO₄ تركيزه 20% من 80.0 g من P₂O₅؛ (4) محلول H₂SO₄ تركيزه 50% من 50.0 g من SO₃.',
   'Acids are prepared from their non-metal oxides: P₂O₅ + 3 H₂O → 2 H₃PO₄ and SO₃ + H₂O → H₂SO₄. (1) 45% H₃PO₄ from 50.0 g P₂O₅; (2) 60% H₂SO₄ from 100 g SO₃; (3) 20% H₃PO₄ from 80.0 g P₂O₅; (4) 50% H₂SO₄ from 50.0 g SO₃.'),
  ('ما كتلتا المحلولين في (1) و(2)، وكتلتا الماء اللازمتان في (3) و(4)؟', 'What are the solution masses in (1) and (2), and the masses of water needed in (3) and (4)?'),
  [f'(1) {gm(a)}', f'(2) {gm(b)}', f'(3) {gm(c)}', f'(4) {gm(d)}'],
  [(0, f'(1) {gm(50/0.45)}', 'عُدّ P₂O₅ نفسه هو المذاب دون تحويله إلى H₃PO₄.'),
   (2, f'(3) {gm(80*kP/0.20)}', 'أُعطيت كتلة المحلول لا كتلة الماء (لم تُطرح كتلة الأكسيد).'),
   (3, f'(4) {gm(50*kS/0.50 - 50*kS)}', 'طُرحت كتلة الحمض بدل كتلة الأكسيد، فأُهمل الماء الذي تفاعل مع SO₃.')],
  [f'من 1 g P₂O₅ ينتج $196/142 = {g(kP)}$ g H₃PO₄، ومن 1 g SO₃ ينتج $98/80 = {g(kS)}$ g H₂SO₄.',
   f'(1) ${g(50*kP, 4)}/0.45 = {g(a)}$ g؛ (2) ${g(100*kS, 4)}/0.60 = {g(b)}$ g.',
   f'(3) المحلول ${g(80*kP/0.2, 4)}$ g، والماء $= {g(80*kP/0.2, 4)} - 80.0 = {g(c)}$ g؛ (4) $122.5 - 50.0 = {g(d)}$ g (كتلة الماء = كتلة المحلول − كتلة الأكسيد، لأن جزءًا من الماء يتفاعل).'],
  kind='حساب', diff='متوسط'))
# 475
e = 20*kS/120; f_ = 100*kP/600
L.append(MQ('475',
  ('(1) أُذيب 20.0 g من SO₃ في 100 g من الماء؛ (2) أُذيب 100 g من P₂O₅ في 500 cm³ من الماء.',
   '(1) 20.0 g sulfur trioxide is dissolved in 100 g water; (2) 100 g diphosphorus pentoxide is dissolved in 500 cm³ water.'),
  ('ما النسبة الكتلية للحمض في كلٍّ من المحلولين؟', 'What is the percentage by mass of acid in each solution?'),
  [f'(1) H₂SO₄ {pc(e)}', f'(2) H₃PO₄ {pc(f_)}'],
  [(0, f'(1) H₂SO₄ {pc(20/120)}', 'حُسبت نسبة SO₃ لا نسبة H₂SO₄ الناتج.'),
   (0, f'(1) H₂SO₄ {pc(20*kS/(100 + 20*kS))}', 'أُضيفت كتلة الحمض إلى 100 g ماء كأن الماء لم يتفاعل.'),
   (1, f'(2) H₃PO₄ {pc(100*kP/500)}', 'قُسمت كتلة الحمض على كتلة الماء وحده.')],
  [f'(1) H₂SO₄ $= 20.0 \\times {g(kS)} = {g(20*kS, 3)}$ g، وكتلة المحلول $100 + 20.0 = 120$ g ⇒ {pc(e)}.',
   f'(2) H₃PO₄ $= 100 \\times {g(kP)} = {g(100*kP, 4)}$ g في $500 + 100 = 600$ g ⇒ {pc(f_)}.',
   'كتلة المحلول هي مجموع كتلتي الأكسيد والماء، لأن الماء المتفاعل يبقى داخل الحمض.'],
  kind='حساب', diff='متوسط',
  note='(الجزء C في المرجع — 5.0 g من الجير الحي في 100 g ماء — لم يُدرج لأن ذوبانية Ca(OH)₂ أقل بكثير من الناتج.)'))
# 477–478
x7 = (240*kS - 0.935*240)/(0.935 - 0.5); y7 = (71*kP - 0.85*71)/(0.85 - 0.6)
assert 0.5*x7 >= 240*(kS - 1)
z8 = (0.1225*60 - 0.049*60)/(kS - 0.1225); u8 = (0.85*150 - 0.65*150)/(kP - 0.85)
L.append(MQ('477–478',
  ('(1) كم غرامًا من محلول H₂SO₄ تركيزه 50.0% يجب أن يُذاب فيها 240 g من SO₃ ليصير التركيز 93.5%؟ (2) كم غرامًا من محلول H₃PO₄ تركيزه 60% يذاب فيه 71 g من P₂O₅ ليصير 85%؟ (3) كم غرامًا من SO₃ أُذيب في 60.0 g من محلول H₂SO₄ تركيزه 4.9% فصار 12.25%؟ (4) كم غرامًا من P₂O₅ أُذيب في 150 g من محلول H₃PO₄ تركيزه 65% فصار 85%؟',
   '(1) How many g of 50.0% sulfuric acid should 240 g SO₃ be dissolved in to give 93.5%? (2) How many g of 60% phosphoric acid should 71 g P₂O₅ be dissolved in to give 85%? (3) How many g SO₃ was dissolved in 60.0 g 4.9% sulfuric acid if it became 12.25%? (4) How many g P₂O₅ was dissolved in 150 g 65% phosphoric acid if it became 85%?'),
  ('ما الكتل الأربع؟', 'What are the four masses?'),
  [f'(1) {gm(x7)}', f'(2) {gm(y7, 4)}', f'(3) {gm(z8, 2)}', f'(4) {gm(u8, 4)}'],
  [(0, f'(1) {gm((240 - 0.935*240)/(0.935 - 0.5))}', 'عُدّ SO₃ مذابًا كما هو دون تحويله إلى H₂SO₄.'),
   (2, f'(3) {gm((0.1225*60 - 0.049*60)/(1 - 0.1225), 2)}', 'أُضيف SO₃ على أنه H₂SO₄ (من دون العامل 98/80).'),
   (3, f'(4) {gm((0.85*150 - 0.65*150)/(1 - 0.85), 4)}', 'عُدّ P₂O₅ هو الحمض المذاب نفسه.')],
  ['المعادلة العامة: $\\dfrac{w_1 m_1 + k\\,m_{أكسيد}}{m_1 + m_{أكسيد}} = w_2$، حيث $k$ كتلة الحمض من 1 g أكسيد.',
   f'(1) $\\dfrac{{0.500x + 294}}{{x + 240}} = 0.935$ ⇒ $x = {g(x7)}$ g (وفيه ماء كافٍ لتحويل SO₃)؛ (2) $\\dfrac{{0.60y + 98.0}}{{y + 71}} = 0.85$ ⇒ $y = {g(y7, 4)}$ g.',
   f'(3) $\\dfrac{{2.94 + {g(kS)}z}}{{60.0 + z}} = 0.1225$ ⇒ $z = {g(z8, 2)}$ g؛ (4) $\\dfrac{{97.5 + {g(kP)}u}}{{150 + u}} = 0.85$ ⇒ $u = {g(u8, 4)}$ g.'],
  kind='حساب'))
# 479
w9 = (90 + 10*kS)/0.70 - 100
o9 = (250*0.85 + 250*0.15*kS)/0.80
m0 = 100*1.84; s0 = 0.98*m0; m1 = s0/0.80; dV = m1/1.73 - 100
ko = 0.90 + 0.10*kS; mo = (0.98*m1 - s0)/(ko - 0.98)
L.append(MQ('479',
  ('الأوليوم حمض كبريتيك لامائي يحتوي SO₃ مذابًا. (1) 100 g من أوليوم فيه 10% SO₃ يُخفَّف إلى 70%؛ (2) 250 g من أوليوم فيه 15% SO₃ يُخفَّف إلى 80%. (3) تُرك 100.0 cm³ من حمض كبريتيك 98.0% (الكثافة 1.84 g/cm³) في وعاء مفتوح فامتصّ رطوبة الهواء حتى صارت كثافته 1.73 g/cm³، وهي كثافة محلول 80.0%.',
   'Oleum is anhydrous sulfuric acid containing dissolved SO₃. (1) 100 g oleum with 10% SO₃ is diluted to 70%; (2) 250 g oleum with 15% SO₃ is diluted to 80%. (3) 100.0 cm³ 98.0% sulfuric acid (density 1.84 g/cm³) is left open to air and absorbs moisture until its density is 1.73 g/cm³, that of an 80.0% solution.'),
  ('ما كتلة الماء في (1)، وكتلة المحلول في (2)، وزيادة الحجم في (3)، وكتلة أوليوم 10% اللازمة لإعادة محلول (3) إلى 98.0%؟', 'What mass of water in (1), mass of solution in (2), volume increase in (3), and mass of 10% oleum to restore solution (3) to 98.0%?'),
  [f'(1) {gm(w9)}', f'(2) {gm(o9)}', f'(3) {cm(dV)}', f'أوليوم {gm(mo)}'],
  [(0, f'(1) {gm(100/0.7 - 100)}', 'عُدّ الأوليوم كله H₂SO₄ ونُسي الماء الذي يستهلكه SO₃.'),
   (2, f'(3) {cm(m1 - m0)}', 'أُعطيت زيادة الكتلة (g) على أنها زيادة الحجم.'),
   (3, f'أوليوم {gm((0.98*m1 - s0)/(1 - 0.98))}', 'عُدّ الأوليوم H₂SO₄ نقيًّا من دون فائض SO₃.')],
  [f'(1) H₂SO₄ $= 90 + 10 \\times {g(kS)} = {g(90 + 10*kS, 4)}$ g ⇒ المحلول $/0.70 = {g((90 + 10*kS)/0.7, 4)}$ g ⇒ الماء {gm(w9)}؛ (2) $({g(212.5)} + {g(37.5*kS, 4)})/0.80 = {g(o9)}$ g.',
   f'(3) الحمض ${g(s0, 4)}$ g ثابت؛ الكتلة صارت ${g(s0, 4)}/0.800 = {g(m1, 4)}$ g (زيادة {gm(m1 - m0)})، والحجم ${g(m1, 4)}/1.73 = {g(m1/1.73, 4)}$ cm³ ⇒ زيادة {cm(dV)}.',
   f'1 g أوليوم يعطي ${g(ko)}$ g H₂SO₄ ⇒ $\\dfrac{{{g(s0, 4)} + {g(ko)}m}}{{{g(m1, 4)} + m}} = 0.980$ ⇒ $m = {g(mo)}$ g.'],
  kind='حساب'))
# 480–481
nNa = 15/23; n480 = nNa*40/(100 + 15 - nNa) ; nNaH = 15/24; n480b = nNaH*40/(250 + 15 - 2*nNaH)
hcl = 110*0.20/36.5; mca = hcl/2*40; s481 = hcl/2*111/(110 + mca - hcl)
koh = 250*1.14*0.15/56.1; v481 = koh*VS; s481b = koh*74.6/(250*1.14 + koh*36.5)
L.append(MQ('480–481',
  ('(1) أُذيب 15.0 g من الصوديوم في 100 cm³ من الماء؛ (2) 15.0 g من هيدريد الصوديوم NaH في 250 cm³ من الماء؛ (3) أُذيبت كمية مكافئة من الكالسيوم في 100 cm³ من HCl تركيزه 20% (الكثافة 1.10 g/cm³)؛ (4) مُرّر غاز HCl في 250 cm³ من KOH تركيزه 15% (الكثافة 1.14 g/cm³) حتى التعادل.',
   '(1) 15.0 g sodium is dissolved in 100 cm³ water; (2) 15.0 g sodium hydride NaH in 250 cm³ water; (3) a stoichiometric amount of calcium is dissolved in 100 cm³ 20% HCl (density 1.10 g/cm³); (4) HCl gas is led into 250 cm³ 15% KOH (density 1.14 g/cm³) until neutral.'),
  ('ما النسب الكتلية للمذاب الناتج في (1)–(3)، وحجم HCl الممتص (قياسية) في (4)؟', 'What are the w/w% of the product in (1)–(3), and the volume of HCl absorbed (standard) in (4)?'),
  [f'(1) {pc(n480)}', f'(2) {pc(n480b)}', f'(3) {pc(s481)}', f'(4) {g(v481)} dm³ (KCl {pc(s481b)})'],
  [(0, f'(1) {pc(nNa*40/100)}', 'قُسمت كتلة NaOH على كتلة الماء وحده.'),
   (1, f'(2) {pc(15/265)}', 'عُدّ NaH نفسه هو المذاب.'),
   (2, f'(3) {pc(hcl/2*111/110)}', 'أُهملت كتلة الكالسيوم المضاف وكتلة H₂ المتصاعد.')],
  [f'(1) $2Na + 2H_2O → 2NaOH + H_2$: NaOH ${g(nNa*40, 4)}$ g، وH₂ ${g(nNa, 3)}$ g ⇒ $\\dfrac{{{g(nNa*40, 4)}}}{{115 - {g(nNa, 3)}}}$ = {pc(n480)}؛ (2) NaH + H₂O → NaOH + H₂: NaOH 25.0 g، H₂ 1.25 g ⇒ {pc(n480b)}.',
   f'(3) HCl ${g(hcl)}$ mol ⇒ Ca ${g(mca, 4)}$ g وCaCl₂ ${g(hcl/2*111, 4)}$ g؛ المحلول $110 + {g(mca, 4)} - {g(hcl, 3)}$ g ⇒ {pc(s481)}.',
   f'(4) KOH ${g(koh)}$ mol ⇒ HCl $\\times 24.5 = {g(v481)}$ dm³؛ KCl ${g(koh*74.6, 4)}$ g في ${g(285 + koh*36.5, 4)}$ g ⇒ {pc(s481b)}.'],
  kind='حساب'))
# 482
ca = 9/40; cao = 1/56; nC = ca + cao; acid = 2*nC*36.5/0.10; mass = acid + 10 - 2*ca
mg = 9.5/24.3; mgo = 0.5/40.3; nM = mg + mgo; acid2 = nM*98/0.15; mass2 = acid2 + 10 - 2*mg
L.append(MQ('482',
  ('(1) 10 g من برادة الكالسيوم تحتوي 10% CaO أُذيبت في كمية مكافئة من HCl تركيزه 10%. (2) 10.0 g من المغنيسيوم تحتوي 5% MgO أُذيبت في كمية مكافئة من H₂SO₄ تركيزه 15%.',
   '(1) 10 g calcium filings containing 10% CaO is dissolved in a stoichiometric amount of 10% HCl. (2) 10.0 g magnesium containing 5% MgO is dissolved in a stoichiometric amount of 15% H₂SO₄.'),
  ('ما حجم H₂ (قياسية في (1)، ومعيارية في (2))، والنسبة الكتلية للملح، وكتلة البلورات CaCl₂·6H₂O وMgSO₄·7H₂O عند تبخير المحلول؟', 'What volume of H₂ (standard in (1), normal in (2)), w/w% of salt, and mass of CaCl₂·6H₂O and MgSO₄·7H₂O crystals on evaporation?'),
  [f'(1) {g(ca*VS)} dm³ · {pc(nC*111/mass)} · {gm(nC*219)}', f'(2) {g(mg*VN)} dm³ · {pc(nM*120.3/mass2)} · {gm(nM*246.4)}'],
  [(0, f'(1) {g(nC*VS)} dm³ · {pc(nC*111/mass)} · {gm(nC*219)}', 'عُدّ CaO مُطلِقًا للهيدروجين أيضًا، وهو لا يُطلقه.'),
   (1, f'(2) {g(nM*VN)} dm³ · {pc(nM*120.3/mass2)} · {gm(nM*246.4)}', 'عُدّ MgO مُطلِقًا للهيدروجين أيضًا.'),
   (1, f'(2) {g(mg*VN)} dm³ · {pc(nM*120.3/mass2)} · {gm(nM*120.3)}', 'أُعطيت كتلة MgSO₄ اللامائي لا البلورات.')],
  [f'(1) Ca {g(ca)} mol وCaO {g(cao)} mol؛ H₂ من Ca فقط ⇒ $\\times 24.5 = {g(ca*VS)}$ dm³.',
   f'HCl $= 2 \\times {g(nC)}$ mol ⇒ محلول ${g(acid, 4)}$ g؛ المحلول النهائي ${g(mass, 4)}$ g فيه CaCl₂ ${g(nC*111, 4)}$ g ⇒ {pc(nC*111/mass)}، والبلورات $\\times 219 = {g(nC*219)}$ g.',
   f'(2) Mg {g(mg)} mol وMgO {g(mgo)} mol ⇒ H₂ $\\times 22.41 = {g(mg*VN)}$ dm³؛ الحمض ${g(acid2, 4)}$ g، المحلول ${g(mass2, 4)}$ g ⇒ {pc(nM*120.3/mass2)}، والبلورات {gm(nM*246.4)}.'],
  kind='حساب'))
# 483–484
v483 = 0.2*56.1/0.30/1.29; v483b = 0.25*40/0.40/1.43
y4 = (11.6 - 0.25*40)/16; x4 = 0.25 - y4; v484 = 0.5*36.5/0.10/1.05
n4b = 6.10/203; y4b = (0.75 - 24*n4b)/16; x4b = n4b - y4b; v484b = 2*n4b*36.5/0.20/1.10
L.append(MQ('483–484',
  ('(1) أُذيب 14.20 g من P₂O₅ في KOH تركيزه 30% (الكثافة 1.29 g/cm³) فتكوّن KH₂PO₄ فقط. (2) أُذيب 20.0 g من SO₃ في NaOH تركيزه 40% (الكثافة 1.43 g/cm³) فتكوّن ملح حمضي. (3) 11.60 g من كالسيوم مؤكسد جزئيًا أُذيبت في كمية مكافئة من HCl تركيزه 10.0% (الكثافة 1.05 g/cm³)، وبالتبخير تكوّن 54.75 g من CaCl₂·6H₂O.',
   '(1) 14.20 g P₂O₅ is dissolved in 30% KOH (density 1.29 g/cm³) forming only KH₂PO₄. (2) 20.0 g SO₃ is dissolved in 40% NaOH (density 1.43 g/cm³) forming an acidic salt. (3) 11.60 g partly oxidised calcium is dissolved in a stoichiometric amount of 10.0% HCl (density 1.05 g/cm³); on evaporation 54.75 g CaCl₂·6H₂O forms.'),
  ('ما حجما المحلولين القلويين في (1) و(2)، وحجم الحمض ونسبة الكالسيوم المؤكسد في (3)؟', 'What volumes of alkali in (1) and (2), and what volume of acid and percentage of calcium oxidised in (3)?'),
  [f'(1) {cm(v483)}', f'(2) {cm(v483b)}', f'(3) {cm(v484)} · {pc(y4/0.25)}'],
  [(0, f'(1) {cm(0.1*56.1/0.30/1.29)}', 'عُدّ مول P₂O₅ مكافئًا لمول KOH، وهو يعطي مولين من H₃PO₄.'),
   (1, f'(2) {cm(0.5*40/0.40/1.43)}', 'كُوّن Na₂SO₄ لا الملح الحمضي NaHSO₄.'),
   (2, f'(3) {cm(v484)} · {pc(y4*56/11.6)}', 'أُعطيت النسبة الكتلية لـ CaO في العينة لا نسبة الكالسيوم المؤكسد.')],
  [f'(1) 0.100 mol P₂O₅ ⇒ 0.200 mol H₃PO₄ ⇒ 0.200 mol KOH = 11.22 g ⇒ $/0.30/1.29 = {g(v483)}$ cm³.',
   f'(2) 0.250 mol SO₃ ⇒ NaHSO₄ يحتاج 0.250 mol NaOH = 10.0 g ⇒ {cm(v483b)}.',
   f'(3) CaCl₂·6H₂O $54.75/219 = 0.250$ mol: $40x + 56y = 11.60$، $x + y = 0.250$ ⇒ $y = {g(y4)}$ ⇒ مؤكسد {pc(y4/0.25)}، وCaO {pc(y4*56/11.6)} من العينة؛ HCl 0.500 mol ⇒ {cm(v484)} (ومثله Mg: {cm(v484b)}، مؤكسد {pc(y4b/n4b)}).'],
  kind='حساب'))
# 485
kno3 = 1.0*101; wat = 140 + 100 - kno3; cr485 = kno3 - 0.316*wat
hc = 50*1.185*0.37/36.5; nh4 = hc*53.5; wat2 = 50*1.185 + hc*17/0.30 - nh4; cr485b = nh4 - 0.294*wat2
na = 547.3*0.2719/40; acid_c = na*60/300; tri = 126.48/136; rem = 847.3 - 126.48; sol = (na - tri)*82/(rem - (na - tri)*82)*100
L.append(MQ('485',
  ('(1) خُلط 100 cm³ من KOH تركيزه 40.0% (الكثافة 1.40 g/cm³) مع كمية مكافئة من HNO₃ تركيزه 63.0% ثم بُرّد إلى 20 °C (100 g ماء تذيب 31.6 g KNO₃). (2) خُلط 50.0 cm³ من HCl تركيزه 37.0% (الكثافة 1.185 g/cm³) مع كمية مكافئة من محلول الأمونيا 30.0% ثم بُرّد إلى 0 °C (100 g ماء تذيب 29.4 g NH₄Cl). (3) عودل 547.3 g من NaOH تركيزه 27.19% بـ 300.0 g من محلول حمض الأسيتيك، وتبلور عند 20 °C 126.48 g من CH₃COONa·3H₂O.',
   '(1) 100 cm³ 40.0% KOH (density 1.40 g/cm³) is mixed with a stoichiometric amount of 63.0% HNO₃ and cooled to 20 °C (100 g water dissolves 31.6 g KNO₃). (2) 50.0 cm³ 37.0% HCl (density 1.185 g/cm³) is mixed with a stoichiometric amount of 30.0% ammonia and cooled to 0 °C (100 g water dissolves 29.4 g NH₄Cl). (3) 547.3 g 27.19% NaOH is neutralised by 300.0 g acetic acid solution; at 20 °C 126.48 g CH₃COONa·3H₂O crystallises.'),
  ('ما كتلتا الملح المتبلور في (1) و(2)، وتركيز حمض الأسيتيك وذوبانية أسيتات الصوديوم في (3)؟', 'What masses of salt crystallise in (1) and (2), and what are the acetic acid concentration and the solubility of sodium acetate in (3)?'),
  [f'(1) {gm(cr485)}', f'(2) {gm(cr485b)}', f'(3) {pc(acid_c)} · {g(sol)} g/100 g'],
  [(0, f'(1) {gm(kno3 - 0.316*140*0.6)}', 'حُسب الماء من محلول KOH وحده ونُسي ماء الحمض وماء التعادل.'),
   (1, f'(2) {gm(nh4 - 0.294*50*1.185*0.63)}', 'حُسب ماء محلول HCl وحده ونُسي ماء محلول الأمونيا.'),
   (2, f'(3) {pc(acid_c)} · {g((na - tri)*82/(rem)*100)} g/100 g', 'قُسمت كتلة الملح الذائب على كتلة المحلول لا على كتلة الماء.')],
  [f'(1) KOH 56.0 g = 1.00 mol ⇒ HNO₃ 63.0 g ⇒ محلوله 100 g؛ الكلي 240 g فيه KNO₃ 101 g وماء {g(wat, 3)} g يذيب {g(0.316*wat, 3)} g ⇒ يتبلور {gm(cr485)}.',
   f'(2) HCl ${g(hc)}$ mol ⇒ NH₃ ${g(hc*17, 3)}$ g ⇒ محلولها ${g(hc*17/0.3, 3)}$ g؛ NH₄Cl ${g(nh4, 3)}$ g، والماء ${g(wat2, 3)}$ g يذيب ${g(0.294*wat2, 3)}$ g ⇒ {gm(cr485b)}.',
   f'(3) NaOH ${g(na)}$ mol ⇒ الحمض ${g(na*60, 4)}$ g في 300 g = {pc(acid_c)}؛ تبلور ${g(tri)}$ mol، ويبقى ${g(na - tri)}$ mol (${g((na - tri)*82, 4)}$ g) في ${g(rem, 4)}$ g محلول ⇒ {g(sol)} g لكل 100 g ماء.'],
  kind='حساب'))
# 486–487
nal = 30/342; k2 = nal*174.3/0.12; tot = 100 + k2; salt = 2*nal*258.2; alum = (salt - 0.055*tot)/(258.2/474.4 - 0.055)
ba = 103.45*0.29/60/2; tot2 = 103.45 + ba*153.3; bac = ba*255.4; fb = 255.4/309.4; wb = 59/159; crb = (bac - wb*tot2)/(fb - wb)
zn = 600*0.12/60/2; zac = zn*183.4; m87 = 600 + zn*65.4 - 2*zn; fz = 183.4/219.4; crz = zac/2/fz; solz = zac/2/(31/131); evap = m87 - crz - solz
L.append(MQ('486–487',
  ('(1) تُحضَّر الشبّة KAl(SO₄)₂·12H₂O من 100.0 g من Al₂(SO₄)₃ تركيزه 30.0% وكمية مكافئة من K₂SO₄ تركيزه 12.0%، والمحلول المشبع عند 20 °C 5.50%. (2) أُذيبت كمية مكافئة من BaO في 100.0 cm³ من حمض الأسيتيك 29.00% (الكثافة 1.0345 g/cm³) ثم بُرّد إلى 0 °C (100 g ماء تذيب 59.0 g أسيتات الباريوم، وتتبلور بثلاثة جزيئات ماء). (3) أُذيبت كمية مكافئة من الخارصين في 600 g من حمض الأسيتيك 12%، ويراد تبخير ماء حتى يتبلور نصف أسيتات الخارصين بجزيئي ماء (100 g ماء تذيب 31.0 g عند 20 °C).',
   '(1) Alum KAl(SO₄)₂·12H₂O is made from 100.0 g 30.0% Al₂(SO₄)₃ and a stoichiometric amount of 12.0% K₂SO₄; the saturated solution at 20 °C is 5.50%. (2) A stoichiometric amount of BaO is dissolved in 100.0 cm³ 29.00% acetic acid (density 1.0345 g/cm³) and cooled to 0 °C (100 g water dissolves 59.0 g barium acetate, which crystallises with 3 H₂O). (3) A stoichiometric amount of zinc is dissolved in 600 g 12% acetic acid; water is to be evaporated until half the zinc acetate crystallises with 2 H₂O (100 g water dissolves 31.0 g at 20 °C).'),
  ('ما كتلتا البلورات في (1) و(2)، وكتلة الماء الواجب تبخيره في (3)؟', 'What masses of crystals form in (1) and (2), and what mass of water must be evaporated in (3)?'),
  [f'(1) {gm(alum)}', f'(2) {gm(crb)}', f'(3) {gm(evap)}'],
  [(0, f'(1) {gm(2*nal*474.4)}', 'افتُرض أن الشبّة كلها تتبلور، مع أن المحلول المشبع يحتفظ بجزء منها.'),
   (1, f'(2) {gm((bac - wb*tot2)/(1 - wb))}', 'عُدّ الملح المتبلور لامائيًا.'),
   (2, f'(3) {gm(m87 - zac/2 - solz)}', 'عُدّ نصف الملح متبلورًا لامائيًا، فأُهمل ماء التبلور.')],
  [f'(1) Al₂(SO₄)₃ ${g(nal)}$ mol ⇒ K₂SO₄ مثله ⇒ محلوله ${g(k2, 4)}$ g؛ الكلي ${g(tot, 4)}$ g فيه KAl(SO₄)₂ ${g(salt, 4)}$ g ⇒ $x = \\dfrac{{{g(salt, 4)} - 0.055 \\times {g(tot, 4)}}}{{0.5443 - 0.055}} = {g(alum)}$ g.',
   f'(2) الحمض 0.500 mol ⇒ BaO ${g(ba*153.3, 4)}$ g؛ الكلي ${g(tot2, 4)}$ g فيه ${g(bac, 4)}$ g ملح، $w = 59/159$، $f = 255.4/309.4$ ⇒ {gm(crb)}.',
   f'(3) Zn {g(zn)} mol ⇒ Zn(CH₃COO)₂ {g(zac, 4)} g، والمحلول {g(m87, 4)} g؛ تتبلور $\\dfrac{{{g(zac/2, 4)}}}{{{g(fz)}}} = {g(crz)}$ g ويبقى محلول مشبع ${g(solz, 4)}$ g ⇒ يُبخَّر {gm(evap)}.'],
  kind='حساب'))
# 487B + 488
bc = 20/197.3; bcl = bc*208.2; t87 = 20 + 2*bc*36.5/0.20 - bc*44; wbc = 30.7/130.7; fbc = 208.2/244.2; cr87 = (bcl - wbc*t87)/(fbc - wbc)
M88 = (0.2264*506 - 96)/(1 - 0.2264)
ma = (0.0567*100 - 2.2)/(0.1 - 0.0567*0.1/0.126)
mh = (2.38*(99.8 + 0.1) /100 - 1.7)/(0.1 - 0.0238*0.1)
assert abs(M88 - 24) < 0.5 and abs(ma - 63) < 1 and abs(mh - 6.9) < 0.2, (M88, ma, mh)
L.append(MQ('487–488',
  ('(1) أُذيب 20.0 g من BaCO₃ في كمية مكافئة من HCl تركيزه 20.0%، ثم بُرّد المحلول إلى 0 °C (100 g ماء تذيب 30.7 g BaCl₂، والطور الصلب BaCl₂·2H₂O). (2) أُذيب أكسيد فلز ثنائي في كمية مكافئة من H₂SO₄ تركيزه 20.0% فنتج محلول ملح تركيزه 22.64%. (3) عودل 100 g من NaOH تركيزه 4.00% بحمض أحادي البروتون تركيزه 12.60%، فكانت نسبة الملح 5.67%. (4) يتفاعل هيدريد فلز أحادي مع 100 g ماء فينتج محلول تركيزه 2.38%، وكتلته أقل بـ 0.20 g من مجموع كتلتي الهيدريد والماء.',
   '(1) 20.0 g BaCO₃ is dissolved in a stoichiometric amount of 20.0% HCl and cooled to 0 °C (100 g water dissolves 30.7 g BaCl₂; solid phase BaCl₂·2H₂O). (2) The oxide of a divalent metal is dissolved in a stoichiometric amount of 20.0% H₂SO₄ giving a 22.64% salt solution. (3) 100 g 4.00% NaOH is neutralised by 12.60% monoprotic acid; the salt content is 5.67%. (4) A monovalent metal hydride reacts with 100 g water giving a 2.38% solution whose mass is 0.20 g less than that of hydride plus water.'),
  ('ما كتلة البلورات في (1)، وما الفلز في (2)، والحمض في (3)، والعنصر في (4)؟', 'What mass of crystals in (1), and which metal in (2), acid in (3) and element in (4)?'),
  [f'(1) {gm(cr87)}', '(2) Mg', '(3) HNO₃', '(4) Li'],
  [(0, f'(1) {gm((bcl - wbc*(t87 + bc*44))/(fbc - wbc))}', 'لم تُطرح كتلة CO₂ المتصاعد من كتلة المحلول.'),
   (1, '(2) Ca', f'مع Ca (M = 40) يكون التركيز {pc(136/546)} لا 22.64%.'),
   (3, '(4) Na', f'مع Na يكون التركيز {pc(4.0/(100 + 2.4 - 0.2))} لا 2.38%.')],
  [f'(1) BaCO₃ ${g(bc)}$ mol ⇒ BaCl₂ ${g(bcl, 4)}$ g؛ المحلول $20.0 + {g(2*bc*36.5/0.2, 4)} - {g(bc*44, 3)} = {g(t87, 4)}$ g ⇒ $\\dfrac{{{g(bcl, 4)} - {g(wbc)} \\times {g(t87, 4)}}}{{{g(fbc)} - {g(wbc)}}} = {g(cr87)}$ g.',
   f'(2) لكل مول: الحمض 490 g ⇒ $\\dfrac{{M + 96}}{{M + 16 + 490}} = 0.2264$ ⇒ $M = {g(M88)}$ ⇒ Mg؛ (3) NaOH 0.100 mol ⇒ $\\dfrac{{0.1(M + 22)}}{{100 + 0.1M/0.126}} = 0.0567$ ⇒ $M = {g(ma)}$ ⇒ HNO₃.',
   f'(4) H₂ 0.20 g = 0.100 mol ⇒ الهيدريد 0.100 mol و$M$OH 0.100 mol: $\\dfrac{{0.1(M + 17)}}{{100 + 0.1(M + 1) - 0.2}} = 0.0238$ ⇒ $M = {g(mh)}$ ⇒ Li.'],
  kind='استنتاج'))
write('../questions/6-3.json', 'تطبيقات النسبة المئوية بالكتلة', L)
