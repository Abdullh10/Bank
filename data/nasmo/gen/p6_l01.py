# الجزء 6، الدرسان 1 و2: مراجعة المحاليل (451–455) والأملاح المتهدرتة (456–471) بأسلوب السؤال المطوَّر
from qlib import *
g = sig
P = lambda *xs: ' · '.join(xs)
VS = 24.5

def pc(x):
    assert 0 < x < 1, x
    return f'{g(x*100)}%'

def gm(x, n=3):
    assert x > 0, x
    return f'{g(x, n)} g'

# الكتل المولية: (اللامائي، المتهدرت)
H = {'CuSO4': (159.5, 249.5), 'ZnSO4': (161.4, 287.5), 'Na2CO3': (106.0, 286.0), 'FeSO4': (152.0, 278.0), 'CaCl2': (111.0, 219.0),
     'Na2S2O3': (158.0, 248.0), 'alum': (258.2, 474.4), 'MgSO4': (120.3, 246.4), 'NiSO4': (154.7, 280.8), 'MgCl2': (95.3, 203.3),
     'Na2CO3.H2O': (106.0, 124.0), 'ZnSO4.H2O': (161.4, 179.4)}
f = lambda k: H[k][0]/H[k][1]  # نسبة الملح اللامائي في البلورة
sat = lambda s: s/(100 + s)     # من الذوبانية (g/100 g ماء) إلى النسبة الكتلية

def crystals(salt, mass, k, w):
    """كتلة البلورات المتهدرتة التي تترسب حتى يصبح المحلول بنسبة w."""
    return (salt - w*mass)/(f(k) - w)

# ================= 6-1 =================
L = []
na = 105/60; nw = 100/18; mol = na/(205/1.06/1000)
mh = 0.2425*100/(1 - 0.2425)
L.append(XQ('451–452',
  ('(1) خُلط 100 cm³ من الماء المقطّر مع 100 cm³ من حمض الأسيتيك الثلجي (الكثافة 1.05 g/cm³)، وكثافة المخلوط 1.06 g/cm³. (2) مُرّر غاز HCl في 100 cm³ من الماء المقطّر حتى صارت كثافة المحلول 1.12 g/cm³، وهي تقابل محلولًا تركيزه 24.25% بالكتلة.',
   '(1) 100 cm³ distilled water and 100 cm³ glacial acetic acid (density 1.05 g/cm³) are mixed; the density of the mixture is 1.06 g/cm³. (2) HCl gas is led into 100 cm³ distilled water until the solution density is 1.12 g/cm³, corresponding to a 24.25 w/w% solution.'),
  ('ما النسبة الكتلية والمولارية لحمض الأسيتيك في (1)، وحجم HCl المذاب (قياسية) وحجم المحلول في (2)؟', 'What are the w/w% and molarity of acetic acid in (1), and the volume of HCl dissolved (standard) and the solution volume in (2)?'),
  P(f'(1) {pc(105/205)} · {g(mol)} mol/dm³', f'(2) {g(mh/36.5*VS)} dm³ · {g((100 + mh)/1.12)} cm³'),
  [(P(f'(1) {pc(105/205)} · {g(na/0.2)} mol/dm³', f'(2) {g(mh/36.5*VS)} dm³ · {g((100 + mh)/1.12)} cm³'), 'في (1) جُمع الحجمان (200 cm³)، والحجوم لا تُجمع؛ يُحسب الحجم من الكتلة والكثافة.'),
   (P(f'(1) {pc(105/205)} · {g(mol)} mol/dm³', f'(2) {g(24.25/36.5*VS)} dm³ · {g(124.25/1.12)} cm³'), 'في (2) أُخذ 24.25 g من HCl لكل 100 g ماء، والنسبة من كتلة المحلول.'),
   (P(f'(1) {pc(na/(na + nw))} · {g(mol)} mol/dm³', f'(2) {g(mh/36.5*VS)} dm³ · {g((100 + mh)/1.12)} cm³'), 'في (1) أُعطيت النسبة المولية بدل الكتلية.')],
  [f'(1) الحمض $1.05 \\times 100 = 105$ g، والكلي 205 g ⇒ {pc(105/205)}؛ الكمية $105/60 = 1.75$ mol، والحجم $205/1.06 = {g(205/1.06, 4)}$ cm³ ⇒ {g(mol)} mol/dm³ (النسبة المولية {pc(na/(na + nw))}).',
   f'(2) $\\dfrac{{m}}{{100 + m}} = 0.2425$ ⇒ $m = {g(mh, 4)}$ g HCl ⇒ {g(mh/36.5, 3)} mol ⇒ {g(mh/36.5*VS)} dm³.',
   f'المحلول $(100 + {g(mh, 4)})/1.12 = {g((100 + mh)/1.12)}$ cm³.'],
  kind='حساب', diff='متوسط'))

c453 = 10*63/0.65/1.40
s10 = 100/9  # الذوبانية عند 10 °C: 10% بالكتلة ⇒ 11.1 g/100 g ماء
x454 = 100/(1 - s10/100)
salt5 = 0.18*223.6; wat5 = 223.6 - salt5 - 70.0; cr5 = salt5 - 0.316*wat5
L.append(XQ('453–455',
  ('(1) تحضير 5.00 dm³ من حمض النيتريك 2.00 mol/dm³ من محلول مركّز 65.0% بالكتلة (الكثافة 1.40 g/cm³). (2) 100.0 g من الماء تذيب 100.0 g من مركّب عند 100 °C، والمحلول المشبع عند 10 °C تركيزه 10.0% بالكتلة؛ المطلوب 100.0 g من الملح المعاد تبلوره بالتبريد من 100 °C إلى 10 °C. (3) 200 cm³ من محلول نترات البوتاسيوم 18.0% (الكثافة 1.118 g/cm³) في كأس مفتوحة عند 20 °C، فنقصت كتلته 70.0 g بالتبخر (100.0 g ماء تذيب 31.6 g ملح عند 20 °C).',
   '(1) Preparing 5.00 dm³ of 2.00 mol/dm³ nitric acid from a 65.0 w/w% concentrated solution (density 1.40 g/cm³). (2) 100.0 g water dissolves 100.0 g of a compound at 100 °C; the saturated solution at 10 °C is 10.0 w/w%; 100.0 g recrystallised salt is wanted by cooling from 100 °C to 10 °C. (3) 200 cm³ 18.0% potassium nitrate solution (density 1.118 g/cm³) stands in an open beaker at 20 °C and its mass decreases by 70.0 g by evaporation (100.0 g water dissolves 31.6 g salt at 20 °C).'),
  ('ما حجم المحلول المركّز في (1)، وكتلة الملح اللازمة في (2)، وكتلة البلورات في الكأس في (3)؟', 'What volume of concentrated solution is needed in (1), what mass of salt in (2), and what mass of crystals is in the beaker in (3)?'),
  P(f'(1) {g(c453)} cm³', f'(2) {gm(x454, 4)}', f'(3) {gm(cr5)}'),
  [(P(f'(1) {g(c453*1.40)} cm³', f'(2) {gm(x454, 4)}', f'(3) {gm(cr5)}'), 'في (1) أُعطيت كتلة المحلول المركّز لا حجمه.'),
   (P(f'(1) {g(c453)} cm³', f'(2) {gm(100/0.9, 4)}', f'(3) {gm(cr5)}'), 'في (2) عُدّت 10% ذوبانية لكل 100 g ماء (أي 10 g) والصحيح 11.1 g.'),
   (P(f'(1) {g(c453)} cm³', f'(2) {gm(x454, 4)}', f'(3) {gm(salt5 - sat(31.6)*(223.6 - 70.0))}'), 'في (3) طُبّقت النسبة الكتلية للمحلول المشبع على الكتلة الكلية بعد التبخر دون فصل البلورات.')],
  [f'(1) HNO₃ $= 10.0$ mol = 630 g ⇒ المحلول $630/0.650 = {g(630/0.65, 4)}$ g ⇒ $/1.40 = {g(c453)}$ cm³، ثم يُخفّف إلى 5.00 dm³.',
   f'(2) نبدأ بـ $x$ g ملح و$x$ g ماء؛ عند 10 °C يبقى ذائبًا $0.111x$ ⇒ $x - 0.111x = 100.0$ ⇒ $x = {g(x454, 4)}$ g.',
   f'(3) KNO₃ ${g(salt5, 4)}$ g، والماء بعد التبخر ${g(wat5, 4)}$ g يذيب ${g(0.316*wat5, 4)}$ g ⇒ تتبلور {gm(cr5)}، والمحلول المتبقي مشبع.'],
  kind='حساب', note='(تكييف: في المرجع «نقصت كتلته 70.0 mg»؛ بهذا القدر لا يتبلور شيء، واستُعمل 70.0 g ليكون للمسألة معنى.)'))
write('../questions/6-1.json', 'مراجعة', L)

# ================= 6-2 =================
TAB = {'headers': ['البلورة', 'M (g/mol)', 'المركّب اللامائي', 'M (g/mol)'],
       'rows': [['CuSO₄·5H₂O', '249.5', 'CuSO₄', '159.5'], ['ZnSO₄·7H₂O', '287.5', 'ZnSO₄', '161.4'], ['Na₂CO₃·10H₂O', '286.0', 'Na₂CO₃', '106.0'],
                ['FeSO₄·7H₂O', '278.0', 'FeSO₄', '152.0'], ['CaCl₂·6H₂O', '219.0', 'CaCl₂', '111.0']]}
L = []
# 456–457
a1 = 7.5/f('CuSO4'); b1 = 12.5/f('ZnSO4'); c1 = 20/f('CuSO4'); d1 = 100/f('Na2CO3')
L.append(MQ('456–457',
  ('يحضّر فنيّ مختبر محاليل من بلورات متهدرتة: (1) 150 g من محلول CuSO₄ تركيزه 5.00% من CuSO₄·5H₂O؛ (2) 250 g من محلول ZnSO₄ تركيزه 5.00% من ZnSO₄·7H₂O؛ (3) 500 g من محلول Na₂CO₃ تركيزه 20.0% من Na₂CO₃·10H₂O والماء.',
   'A lab technician prepares solutions from crystal hydrates: (1) 150 g of 5.00% CuSO₄ solution from CuSO₄·5H₂O; (2) 250 g of 5.00% ZnSO₄ solution from ZnSO₄·7H₂O; (3) 500 g of 20.0% Na₂CO₃ solution from Na₂CO₃·10H₂O and water.'),
  ('ما كتلة البلورات اللازمة في كلٍّ منها، وكتلة الماء في (3)؟', 'What mass of crystals is needed in each, and what mass of water in (3)?'),
  [f'(1) {gm(a1)}', f'(2) {gm(b1)}', f'(3) {gm(d1)} + {gm(500 - d1)} H₂O'],
  [(0, f'(1) {gm(7.5)}', 'أُعطيت كتلة الملح اللامائي، والبلورة أثقل لاحتوائها ماء التبلور.'),
   (1, f'(2) {gm(12.5*f("ZnSO4"))}', 'ضُربت كتلة الملح في نسبة اللامائي في البلورة بدل القسمة عليها.'),
   (2, f'(3) {gm(d1)} + {gm(400)} H₂O', 'طُرحت كتلة Na₂CO₃ اللامائي (100 g) من 500 g بدل كتلة البلورات.')],
  [f'نسبة الملح اللامائي في البلورة $= M_{{لامائي}}/M_{{بلورة}}$: CuSO₄ {g(f("CuSO4"))}، ZnSO₄ {g(f("ZnSO4"))}، Na₂CO₃ {g(f("Na2CO3"))}.',
   f'(1) $150 \\times 0.0500 = 7.50$ g CuSO₄ ⇒ $7.50 \\times 249.5/159.5 = {g(a1)}$ g؛ (2) $12.5 \\times 287.5/161.4 = {g(b1)}$ g.',
   f'(3) 100 g Na₂CO₃ ⇒ $100 \\times 286.0/106.0 = {g(d1, 4)}$ g بلورات، والماء $500 - {g(d1, 4)} = {g(500 - d1, 4)}$ g (وبالمثل 200 g محلول 10% يحتاج {gm(c1)} CuSO₄·5H₂O).'],
  kind='حساب', diff='متوسط', stimulus=TAB))
# 458–459
a2 = 30.6*f('FeSO4')/0.112; b2 = 340*f('CuSO4')/0.05
c2 = 10*f('CaCl2')/70; d2 = 5*f('Na2CO3')/55
L.append(MQ('458–459',
  ('(1) ما كتلة محلول FeSO₄ تركيزه 11.2% يمكن تحضيره من 30.6 g من FeSO₄·7H₂O؟ (2) ومن 340.0 g من CuSO₄·5H₂O بتركيز 5.0%؟ (3) أُذيب 10.0 g من CaCl₂·6H₂O في 60.0 cm³ من الماء، و(4) 5.0 g من Na₂CO₃·10H₂O في 50 cm³ من الماء.',
   '(1) What mass of 11.2% FeSO₄ solution can be made from 30.6 g FeSO₄·7H₂O? (2) And from 340.0 g CuSO₄·5H₂O at 5.0%? (3) 10.0 g CaCl₂·6H₂O is dissolved in 60.0 cm³ water, and (4) 5.0 g Na₂CO₃·10H₂O in 50 cm³ water.'),
  ('ما كتلتا المحلولين في (1) و(2)، والنسبتان الكتليتان في (3) و(4)؟', 'What are the solution masses in (1) and (2), and the w/w% in (3) and (4)?'),
  [f'(1) {gm(a2)}', f'(2) {gm(b2)}', f'(3) {pc(c2)}', f'(4) {pc(d2)}'],
  [(0, f'(1) {gm(30.6/0.112)}', 'عُدّت البلورة كلها FeSO₄ متناسيًا ماء التبلور.'),
   (2, f'(3) {pc(10*f("CaCl2")/60)}', 'قُسمت كتلة الملح على كتلة الماء وحده لا على كتلة المحلول.'),
   (3, f'(4) {pc(5/55)}', 'عُدّت كتلة البلورة كلها مذابًا.')],
  [f'(1) FeSO₄ $= 30.6 \\times 152/278 = {g(30.6*f("FeSO4"), 4)}$ g ⇒ $/0.112 = {g(a2)}$ g.',
   f'(2) CuSO₄ $= 340.0 \\times 0.6393 = {g(340*f("CuSO4"), 4)}$ g ⇒ $/0.050 = {g(b2)}$ g.',
   f'(3) CaCl₂ {g(10*f("CaCl2"))} g في $10.0 + 60.0 = 70.0$ g ⇒ {pc(c2)}؛ (4) Na₂CO₃ {g(5*f("Na2CO3"))} g في 55 g ⇒ {pc(d2)}.'],
  kind='حساب', diff='متوسط', stimulus=TAB))
# 460–461
a3 = 21.55*f('ZnSO4')/(150*1.078); b3 = 0.1*159.5/(250*1.06)
c3 = 250*sat(70)/f('Na2S2O3'); d3 = 43.4/f('ZnSO4')
L.append(MQ('460–461',
  ('(1) أُذيب 21.55 g من ZnSO₄·7H₂O وأكمل الحجم إلى 150.0 cm³ (الكثافة 1.078 g/cm³)؛ (2) 0.10 mol من CuSO₄·5H₂O أكمل إلى 250 cm³ (الكثافة 1.06 g/cm³). (3) يراد تحضير 250 g من محلول ثيوكبريتات الصوديوم المشبع عند 20 °C من Na₂S₂O₃·5H₂O (100 g ماء تذيب 70.0 g ملحًا لامائيًا)، و(4) 100 g من محلول ZnSO₄ المشبع عند 50 °C (43.4%) من ZnSO₄·7H₂O.',
   '(1) 21.55 g ZnSO₄·7H₂O is dissolved and made up to 150.0 cm³ (density 1.078 g/cm³); (2) 0.10 mol CuSO₄·5H₂O is made up to 250 cm³ (density 1.06 g/cm³). (3) 250 g of saturated sodium thiosulfate solution at 20 °C is to be made from Na₂S₂O₃·5H₂O (100 g water dissolves 70.0 g anhydrous salt), and (4) 100 g saturated ZnSO₄ solution at 50 °C (43.4%) from ZnSO₄·7H₂O.'),
  ('ما النسبتان الكتليتان في (1) و(2)، وكتلتا البلورات في (3) و(4)؟', 'What are the w/w% in (1) and (2), and the masses of crystals in (3) and (4)?'),
  [f'(1) {pc(a3)}', f'(2) {pc(b3)}', f'(3) {gm(c3)}', f'(4) {gm(d3)}'],
  [(1, f'(2) {pc(0.1*249.5/(250*1.06))}', 'استُعملت كتلة البلورة لا كتلة CuSO₄ المذاب.'),
   (2, f'(3) {gm(250*0.70/f("Na2S2O3"))}', 'عُدّت الذوبانية (70 g/100 g ماء) نسبة كتلية 70%.'),
   (3, f'(4) {gm(43.4)}', 'أُعطيت كتلة الملح اللامائي لا البلورة.')],
  [f'(1) ZnSO₄ $= 21.55 \\times 161.4/287.5 = {g(21.55*f("ZnSO4"), 4)}$ g، والمحلول $150.0 \\times 1.078 = {g(150*1.078, 4)}$ g ⇒ {pc(a3)}.',
   f'(2) CuSO₄ 15.95 g في $250 \\times 1.06 = 265$ g ⇒ {pc(b3)}.',
   f'(3) المشبع $70.0/170.0 = {pc(sat(70))}$ ⇒ Na₂S₂O₃ {g(250*sat(70), 4)} g ⇒ $\\times 248/158 = {g(c3)}$ g؛ (4) $43.4 \\times 287.5/161.4 = {g(d3)}$ g.'],
  kind='حساب', diff='متوسط'))
# 462
fc = f('CuSO4')
a4 = (8 - 4)/(fc - 0.08); b4 = (100*fc - 10)/(0.10 - 0.05)
L.append(MQ('462',
  ('(1) لدينا 100 g من محلول CuSO₄ تركيزه 4.0%، ونريد رفع تركيزه إلى 8.0% بإذابة CuSO₄·5H₂O فيه. (2) نريد إذابة 100 g من CuSO₄·5H₂O في محلول CuSO₄ تركيزه 5.00% للحصول على محلول 10.0%.',
   '(1) We have 100 g of 4.0% CuSO₄ solution and want to raise it to 8.0% by dissolving CuSO₄·5H₂O in it. (2) We want to dissolve 100 g CuSO₄·5H₂O in 5.00% CuSO₄ solution to obtain a 10.0% solution.'),
  ('ما كتلة البلورات في (1)، وكتلة المحلول 5.00% في (2)؟', 'What mass of crystals in (1), and what mass of the 5.00% solution in (2)?'),
  [f'(1) {gm(a4)}', f'(2) {gm(b4, 4)}'],
  [(0, f'(1) {gm(4/fc)}', 'أُضيف ما يكفي لـ 4.0 g إضافية من CuSO₄ متجاهلًا أن كتلة المحلول تزداد أيضًا.'),
   (0, f'(1) {gm(4/(1 - 0.08))}', 'عُدّت البلورة CuSO₄ لامائيًا (نسبة 1 بدل 0.639).'),
   (1, f'(2) {gm((100 - 10)/0.05, 4)}', 'عُدّت البلورة كلها CuSO₄.')],
  [f'(1) $\\dfrac{{4.0 + {g(fc)}x}}{{100 + x}} = 0.080$ ⇒ $x({g(fc)} - 0.080) = 4.0$ ⇒ $x = {g(a4)}$ g.',
   f'(2) $\\dfrac{{{g(100*fc, 4)} + 0.050y}}{{100 + y}} = 0.100$ ⇒ $0.050y = {g(100*fc - 10, 4)}$ ⇒ $y = {g(b4, 4)}$ g.',
   'في المعادلتين: البسط كتلة الملح اللامائي الكلية، والمقام كتلة المحلول الكلية بعد الإذابة.'],
  kind='حساب'))
# 463
fa = f('alum'); fca = f('CaCl2')
a5 = 5.9/(fa - 0.059*(1 - fa)); b5 = 42.7/(fca - 0.427)
L.append(MQ('463',
  ('(1) تذيب 100 g من الماء 5.9 g من KAl(SO₄)₂ عند 20 °C. (2) المحلول المشبع من CaCl₂ عند 20 °C تركيزه 42.7%.',
   '(1) 100 g water dissolves 5.9 g KAl(SO₄)₂ at 20 °C. (2) The saturated CaCl₂ solution at 20 °C is 42.7%.'),
  ('كم غرامًا من الشبّة KAl(SO₄)₂·12H₂O (M = 474.4) تذيبها 100 g من الماء، وكم غرامًا من CaCl₂·6H₂O تذيبها 100 g من الماء؟', 'How many grams of alum KAl(SO₄)₂·12H₂O (M = 474.4) does 100 g water dissolve, and how many grams of CaCl₂·6H₂O does 100 g water dissolve?'),
  [f'(1) {gm(a5)}', f'(2) {gm(b5)}'],
  [(0, f'(1) {gm(5.9/fa)}', 'حُوّلت 5.9 g إلى بلورات دون احتساب ماء التبلور الذي ينضمّ إلى المذيب.'),
   (1, f'(2) {gm(74.5/fca)}', 'حُوّلت الذوبانية 74.5 g/100 g إلى بلورات دون احتساب ماء التبلور.'),
   (1, f'(2) {gm(42.7/fca)}', 'عُدّت 42.7% ذوبانية لكل 100 g ماء.')],
  [f'(1) البلورة $x$ g تحمل ${g(fa)}x$ ملحًا و${g(1 - fa)}x$ ماءً ⇒ $\\dfrac{{{g(fa)}x}}{{100 + {g(1 - fa)}x}} = 0.059$ ⇒ $x = {g(a5)}$ g.',
   f'(2) $\\dfrac{{{g(fca)}x}}{{100 + x}} = 0.427$ ⇒ $x({g(fca)} - 0.427) = 42.7$ ⇒ $x = {g(b5)}$ g.',
   'ماء التبلور يصبح جزءًا من المذيب بعد الذوبان، لذا تذيب 100 g ماء من البلورات أكثر مما يقابل ذوبانية الملح اللامائي.'],
  kind='حساب'))
# 464–465A
fm = f('MgSO4')
a6 = crystals(100*sat(71), 100, 'alum', sat(5.9)); b6 = crystals(250*0.386, 250, 'MgSO4', 0.29)
c6 = crystals(30, 100, 'MgSO4', sat(35)); liq6 = 100 - c6
L.append(MQ('464–465',
  ('(1) يُبرَّد 100 g من محلول الشبّة المشبع عند 80 °C (71 g/100 g ماء) إلى 20 °C (5.9 g/100 g)، فتتبلور KAl(SO₄)₂·12H₂O. (2) يُبرَّد 250 g من محلول MgSO₄ المشبع عند 80 °C (38.6%) إلى 0 °C (29.0%)، فتتبلور MgSO₄·7H₂O. (3) يُبخَّر 100 g من الماء من 200 g من محلول MgSO₄ تركيزه 15.0% عند 20 °C (35.0 g/100 g ماء، والطور الصلب MgSO₄·7H₂O).',
   '(1) 100 g saturated alum solution at 80 °C (71 g/100 g water) is cooled to 20 °C (5.9 g/100 g), crystallising KAl(SO₄)₂·12H₂O. (2) 250 g saturated MgSO₄ solution at 80 °C (38.6%) is cooled to 0 °C (29.0%), crystallising MgSO₄·7H₂O. (3) 100 g water is evaporated from 200 g 15.0% MgSO₄ solution at 20 °C (35.0 g/100 g water; solid phase MgSO₄·7H₂O).'),
  ('ما كتلتا البلورات في (1) و(2)، وكتلة السائل المتبقي في (3)؟', 'What masses of crystals form in (1) and (2), and what mass of liquid remains in (3)?'),
  [f'(1) {gm(a6)}', f'(2) {gm(b6, 4)}', f'(3) {gm(liq6)}'],
  [(0, f'(1) {gm(100*sat(71) - 100*sat(5.9))}', 'حُسب الفرق في الملح اللامائي فقط بافتراض أن كتلة المحلول ثابتة وأن الراسب لامائي.'),
   (1, f'(2) {gm(250*(0.386 - 0.29)/fm, 4)}', 'افتُرض أن كتلة المحلول تبقى 250 g بعد التبلور.'),
   (2, f'(3) {gm(100)}', 'افتُرض أنه لا يتبلور شيء بعد التبخير.')],
  [f'إذا كانت كتلة المحلول $m$ وملحه $s$ وتبلورت $x$ g بلورات نسبة الملح فيها $f$: $\\dfrac{{s - fx}}{{m - x}} = w$ ⇒ $x = \\dfrac{{s - wm}}{{f - w}}$.',
   f'(1) $s = 100 \\times 71/171 = {g(100*sat(71), 4)}$، $w = {g(sat(5.9))}$، $f = {g(fa)}$ ⇒ {gm(a6)}؛ (2) $s = 96.5$، $w = 0.290$، $f = {g(fm)}$ ⇒ {gm(b6, 4)}.',
   f'(3) يبقى 100 g فيها 30.0 g MgSO₄، و$w = 35/135 = {g(sat(35))}$ ⇒ تتبلور {gm(c6)} ويبقى سائل {gm(liq6)}.'],
  kind='حساب'))
# 465B–466A
c7 = crystals(10, 50, 'CuSO4', sat(20.7)); r7 = c7/(50 - c7)
fn = f('NiSO4'); x7 = crystals(43.4, 100, 'NiSO4', 0.214); conv = x7/(43.4/fn)
L.append(MQ('465–466',
  ('(1) تُبخَّر نصف كتلة محلول CuSO₄ تركيزه 10.0% (الكثافة 1.117 g/cm³) عند 20 °C (20.7 g/100 g ماء، والطور الصلب CuSO₄·5H₂O). (2) تُنقّى بلورات NiSO₄·7H₂O بإعادة التبلور: يُشبَع بها الماء عند 100 °C (43.4%) ثم يُبرَّد إلى 0 °C (21.4%).',
   '(1) A 10.0% CuSO₄ solution (density 1.117 g/cm³) is evaporated to half its mass at 20 °C (20.7 g/100 g water; solid phase CuSO₄·5H₂O). (2) NiSO₄·7H₂O crystals are purified by recrystallisation: water is saturated with them at 100 °C (43.4%) and cooled to 0 °C (21.4%).'),
  ('ما نسبة كتلة الصلب إلى السائل في (1)، وأقصى نسبة مئوية من البلورات تُسترجع في (2)؟', 'What is the solid : liquid mass ratio in (1), and the maximum percentage of crystals recovered in (2)?'),
  [f'(1) {g(r7)}', f'(2) {pc(conv)}'],
  [(0, f'(1) {g(c7/50)}', 'نُسبت كتلة الصلب إلى الكتلة الكلية (50 g) لا إلى كتلة السائل.'),
   (1, f'(2) {pc((43.4 - 21.4)/43.4)}', 'حُسب الفرق في النسبتين متجاهلًا ماء التبلور وتغيّر كتلة المحلول.'),
   (1, f'(2) {pc(x7/100)}', 'نُسبت كتلة البلورات الراسبة إلى كتلة المحلول لا إلى كتلة البلورات المذابة.')],
  [f'(1) من 100 g محلول: يبقى 50 g فيها 10.0 g CuSO₄، و$w = 20.7/120.7 = {g(sat(20.7))}$ ⇒ $x = \\dfrac{{10.0 - {g(50*sat(20.7))}}}{{{g(fc)} - {g(sat(20.7))}}} = {g(c7)}$ g ⇒ النسبة $= {g(c7)}/{g(50 - c7)} = {g(r7)}$ (الكثافة غير لازمة).',
   f'(2) 100 g محلول عند 100 °C فيها 43.4 g NiSO₄ من $43.4/{g(fn)} = {g(43.4/fn)}$ g بلورات مذابة.',
   f'تتبلور $\\dfrac{{43.4 - 21.4}}{{{g(fn)} - 0.214}} = {g(x7)}$ g ⇒ {pc(conv)}.'],
  kind='حساب'))
# 466B
w80 = sat(71); w20 = sat(5.0)
x8 = (200*w80 - 40)/(fa - w80); y8 = crystals(40 + fa*x8, 200 + x8, 'alum', w20)
L.append(MQ('466',
  ('لدينا 200 g من محلول الشبّة تركيزه 20.0% (بالنسبة إلى KAl(SO₄)₂) عند 80 °C. الذوبانية 71.0 g/100 g ماء عند 80 °C و5.0 g/100 g عند 20 °C، والطور الصلب KAl(SO₄)₂·12H₂O.',
   'We have 200 g of 20.0% alum solution (as KAl(SO₄)₂) at 80 °C. Solubility is 71.0 g/100 g water at 80 °C and 5.0 g/100 g at 20 °C; the solid phase is KAl(SO₄)₂·12H₂O.'),
  ('ما كتلة البلورات اللازمة لإشباعه عند 80 °C، وكتلة البلورات المسترجعة عند تبريده إلى 20 °C؟', 'What mass of crystals saturates it at 80 °C, and what mass of crystals is recovered on cooling to 20 °C?'),
  [f'تُضاف {gm(x8)}', f'تُسترجع {gm(y8)}'],
  [(0, f'تُضاف {gm(160*0.71 - 40)}', 'أُعطيت كتلة KAl(SO₄)₂ اللامائي اللازمة لا كتلة البلورات، وأُهمل ماء التبلور.'),
   (1, f'تُسترجع {gm(x8)}', 'افتُرض أن المسترجع يساوي المضاف تمامًا، مع أن المحلول الأصلي يفقد أيضًا من ملحه بالتبريد.'),
   (0, f'تُضاف {gm((160*0.71 - 40)/fa)}', 'أُهمل ماء التبلور الذي ينضم إلى المذيب.')],
  [f'$w_{{80}} = 71/171 = {g(w80)}$، و$f = {g(fa)}$ ⇒ $\\dfrac{{40.0 + {g(fa)}x}}{{200 + x}} = {g(w80)}$ ⇒ $x = {g(x8)}$ g.',
   f'الكلي ${g(200 + x8, 4)}$ g فيها ${g(40 + fa*x8, 4)}$ g ملحًا، و$w_{{20}} = 5/105 = {g(w20)}$.',
   f'تتبلور $\\dfrac{{{g(40 + fa*x8, 4)} - {g(w20*(200 + x8), 4)}}}{{{g(fa)} - {g(w20)}}} = {g(y8)}$ g، أي أكثر مما أُضيف.'],
  kind='حساب'))
# 467
fna = f('Na2CO3'); fz = f('ZnSO4')
k9 = (0.314 - 0.177)/(fna - 0.177); m9 = 100/k9
w1, w2 = sat(86.6), sat(41.9); k9b = (w1 - w2)/(fz - w2); n9 = 100/k9b
L.append(MQ('467',
  ('يراد الحصول على 100 g من بلورات Na₂CO₃·10H₂O بتبريد محلول Na₂CO₃ مشبع من 80 °C (31.4%) إلى 20 °C (17.7%)، وعلى 100 g من ZnSO₄·7H₂O بتبريد محلول ZnSO₄ مشبع من 80 °C (86.6 g/100 g ماء) إلى 0 °C (41.9 g/100 g ماء).',
   '100 g Na₂CO₃·10H₂O crystals are wanted by cooling a saturated Na₂CO₃ solution from 80 °C (31.4%) to 20 °C (17.7%), and 100 g ZnSO₄·7H₂O by cooling saturated ZnSO₄ solution from 80 °C (86.6 g/100 g water) to 0 °C (41.9 g/100 g water).'),
  ('ما كتلة المحلول المشبع اللازمة عند 80 °C في كلٍّ منهما؟', 'What mass of saturated solution at 80 °C is needed in each case?'),
  [f'Na₂CO₃: {gm(m9, 4)}', f'ZnSO₄: {gm(n9, 4)}'],
  [(0, f'Na₂CO₃: {gm(100*fna/(0.314 - 0.177), 4)}', 'افتُرض أن كتلة المحلول لا تتغير بالتبلور (قُسمت كتلة الملح في البلورات على فرق النسبتين).'),
   (1, f'ZnSO₄: {gm(100/((0.866 - 0.419)/(fz - 0.419)), 4)}', 'عُدّت الذوبانيتان (g/100 g ماء) نسبتين كتليتين.'),
   (0, f'Na₂CO₃: {gm(100/((0.314 - 0.177)/(1 - 0.177)), 4)}', 'عُدّت البلورات Na₂CO₃ لامائيًا.')],
  [f'من $m$ g محلول تتبلور $x = m\\,\\dfrac{{w_1 - w_2}}{{f - w_2}}$.',
   f'Na₂CO₃: $f = {g(fna)}$ ⇒ $x = {g(k9)}m = 100$ ⇒ $m = {g(m9, 4)}$ g.',
   f'ZnSO₄: $w_1 = {g(w1)}$، $w_2 = {g(w2)}$، $f = {g(fz)}$ ⇒ $x = {g(k9b)}m$ ⇒ $m = {g(n9, 4)}$ g.'],
  kind='حساب'))
# 468
fmg = f('MgCl2'); d10 = 35.3/(fmg - 0.353); u10 = 400 - d10
s10b = 150*1.17*0.15; t10 = s10b + 150*fc; m10 = 150*1.17 + 150
u10b = crystals(t10, m10, 'CuSO4', sat(20.7))
L.append(MQ('468',
  ('(1) أُضيف 400 g من MgCl₂·6H₂O إلى 100 cm³ من الماء عند 20 °C (المحلول المشبع 35.3%). (2) أُضيف 150 g من CuSO₄·5H₂O إلى 150 cm³ من محلول CuSO₄ تركيزه 15.0% (الكثافة 1.17 g/cm³) عند 20 °C (20.7 g/100 g ماء).',
   '(1) 400 g MgCl₂·6H₂O is added to 100 cm³ water at 20 °C (saturated solution 35.3%). (2) 150 g CuSO₄·5H₂O is added to 150 cm³ 15.0% CuSO₄ solution (density 1.17 g/cm³) at 20 °C (20.7 g/100 g water).'),
  ('ما كتلة البلورات التي لا تذوب في كلٍّ منهما؟', 'What mass of crystals remains undissolved in each case?'),
  [f'(1) {gm(u10)}', f'(2) {gm(u10b)}'],
  [(0, f'(1) {gm(400 - 35.3/(1 - 0.353)/fmg)}', 'أُهمل ماء التبلور: حُسبت ذوبانية 100 g ماء من الملح اللامائي ثم حُوّلت إلى بلورات.'),
   (1, f'(2) {gm(150 - u10b)}', 'أُعطيت كتلة البلورات التي ذابت لا التي بقيت.'),
   (0, f'(1) {gm(400 - 35.3/0.647)}', 'حُسبت كتلة الملح اللامائي الذائب وطُرحت من كتلة البلورات مباشرة.')],
  [f'(1) $\\dfrac{{{g(fmg)}x}}{{100 + x}} = 0.353$ ⇒ $x = \\dfrac{{35.3}}{{{g(fmg)} - 0.353}} = {g(d10)}$ g تذوب ⇒ يبقى {gm(u10)}.',
   f'(2) المحلول ${g(150*1.17, 4)}$ g فيه ${g(s10b, 4)}$ g CuSO₄؛ الكلي ${g(m10, 4)}$ g فيها ${g(t10, 4)}$ g CuSO₄.',
   f'$w = {g(sat(20.7))}$ ⇒ البلورات الباقية $\\dfrac{{{g(t10, 4)} - {g(sat(20.7)*m10, 4)}}}{{{g(fc)} - {g(sat(20.7))}}} = {g(u10b)}$ g (أي يذوب {gm(150 - u10b)} فقط).'],
  kind='حساب'))
# 469
Mn = 125.8; cMn = 53*0.5964; sol = (53 - cMn)/0.425; cr = 100 - sol; nw9 = (cr - cMn)/18/(cMn/Mn)
Ni = 182.7; sNi = 200*sat(122.4); rem = 200 - 115.7; sr = rem*sat(79.6); nNi = (sNi - sr)/Ni; nwNi = (115.7 - (sNi - sr))/18/nNi
assert abs(nw9 - 4) < 0.1 and abs(nwNi - 6) < 0.1, (nw9, nwNi)
L.append(MQ('469',
  ('(1) يُبرَّد محلول MnCl₂ المشبع من 80 °C (53.0%) إلى 20 °C (42.5%) فيتبلور 59.64% من MnCl₂ المذاب على هيئة بلورات متهدرتة. (2) يُبرَّد 200 g من محلول Ni(NO₃)₂ المشبع من 40 °C (122.4 g/100 g ماء) إلى 0 °C (79.6 g/100 g ماء) فيترسب 115.7 g من البلورات.',
   '(1) A saturated MnCl₂ solution is cooled from 80 °C (53.0%) to 20 °C (42.5%) and 59.64% of the dissolved MnCl₂ crystallises as a hydrate. (2) 200 g saturated Ni(NO₃)₂ solution is cooled from 40 °C (122.4 g/100 g water) to 0 °C (79.6 g/100 g water) and 115.7 g crystals are deposited.'),
  ('ما صيغتا البلورتين المتهدرتين؟', 'What are the formulae of the two crystal hydrates?'),
  ['(1) MnCl₂·4H₂O', '(2) Ni(NO₃)₂·6H₂O'],
  [(0, '(1) MnCl₂·2H₂O', f'بهذه الصيغة تكون البلورات {g(cMn*(Mn + 36)/Mn, 3)} g فيبقى محلول تركيزه {pc((53 - cMn)/(100 - cMn*(Mn + 36)/Mn))} لا 42.5%.'),
   (1, '(2) Ni(NO₃)₂·3H₂O', f'بثلاثة جزيئات ماء تكون كتلة البلورات {g((sNi - sr)*(Ni + 54)/Ni, 3)} g لا 115.7 g.'),
   (0, '(1) MnCl₂·6H₂O', f'بهذه الصيغة تكون البلورات {g(cMn*(Mn + 108)/Mn, 3)} g فيبقى محلول تركيزه {pc((53 - cMn)/(100 - cMn*(Mn + 108)/Mn))} لا 42.5%.')],
  [f'(1) من 100 g: MnCl₂ 53.0 g، يتبلور منه {g(cMn, 4)} g ويبقى {g(53 - cMn, 4)} g في محلول 42.5% كتلته {g(sol, 4)} g ⇒ البلورات {g(cr, 4)} g.',
   f'ماؤها {g(cr - cMn, 4)} g = {g((cr - cMn)/18)} mol، وMnCl₂ {g(cMn/Mn)} mol ⇒ النسبة {g(nw9)} ≈ 4.',
   f'(2) الملح {g(sNi, 4)} g؛ يبقى محلول {g(rem, 3)} g فيه {g(sr, 4)} g ⇒ في البلورات {g(sNi - sr, 4)} g ملح ({g(nNi)} mol) و{g(115.7 - sNi + sr, 4)} g ماء ⇒ النسبة {g(nwNi)} ≈ 6.'],
  kind='استنتاج'))
# 470
fmono = f('Na2CO3.H2O'); s11 = 600*fna; m11 = 700; w11 = sat(45.5); r11 = crystals(s11, m11, 'Na2CO3.H2O', w11)
H['ZnSO4.7'] = (161.0, 287.0); H['ZnSO4.1'] = (161.0, 179.0)
s11b = 600*f('ZnSO4.7'); r11b = crystals(s11b, 700, 'ZnSO4.1', 0.464)
L.append(MQ('470',
  ('(1) سُخّن 600 g من Na₂CO₃·10H₂O مع 100 cm³ من الماء إلى 100 °C، حيث الطور الصلب المتزن Na₂CO₃·H₂O والذوبانية 45.5 g/100 g ماء. (2) سُخّن 600 g من ZnSO₄·7H₂O مع 100 g من الماء إلى 80 °C، حيث الطور الصلب ZnSO₄·H₂O والمحلول المشبع 46.4% (Zn = 65).',
   '(1) 600 g Na₂CO₃·10H₂O with 100 cm³ water is heated to 100 °C, where the solid phase in equilibrium is Na₂CO₃·H₂O and the solubility is 45.5 g/100 g water. (2) 600 g ZnSO₄·7H₂O with 100 g water is heated to 80 °C, where the solid phase is ZnSO₄·H₂O and the saturated solution is 46.4% (Zn = 65).'),
  ('ما كتلة الصلب المتبقي في كلٍّ منهما؟', 'What mass of solid remains in each case?'),
  [f'(1) {gm(r11)}', f'(2) {gm(r11b)}'],
  [(0, f'(1) {gm(s11 - w11*m11)}', 'أُعطي الفائض من Na₂CO₃ اللامائي لا من البلورات أحادية الماء.'),
   (0, f'(1) {gm(s11 - 0.455*(600 - s11 + 100))}', 'طُبّقت الذوبانية على الماء الأصلي دون أن يُطرح منه الماء المرتبط بالبلورات المتبقية.'),
   (1, f'(2) {gm((s11b - 0.464*700)/(1 - 0.464))}', 'عُدّ الطور الصلب ZnSO₄ لامائيًا.')],
  [f'(1) Na₂CO₃ $= 600 \\times 106.0/286.0 = {g(s11, 4)}$ g في كتلة كلية 700 g؛ $w = 45.5/145.5 = {g(w11)}$، و$f = 106/124 = {g(fmono)}$.',
   f'الصلب $\\dfrac{{{g(s11, 4)} - {g(w11*m11, 4)}}}{{{g(fmono)} - {g(w11)}}} = {g(r11)}$ g من Na₂CO₃·H₂O.',
   f'(2) ZnSO₄ $= 600 \\times 161/287 = {g(s11b, 4)}$ g، و$f = 161/179 = {g(f("ZnSO4.1"))}$ ⇒ $\\dfrac{{{g(s11b, 4)} - {g(0.464*700, 4)}}}{{{g(f("ZnSO4.1"))} - 0.464}} = {g(r11b)}$ g من ZnSO₄·H₂O.'],
  kind='حساب'))
# 471
rem12 = 450 - 152.8; cu_s = rem12*sat(20.7); cu_c = 152.8*fc; cu = cu_s + cu_c; wat12 = 200 - cu
nr12 = (wat12/18)/(cu/159.5)
sol13 = 50; na_s = sol13*sat(7.0); na_c = 150*fna; na = na_s + na_c; nr13 = ((100 - na)/18)/(na/106)
L.append(MQ('471',
  ('(1) عينة من CuSO₄ أُعيد تميّؤها جزئيًا: أُذيب 200.0 g منها في 250.0 g من الماء الساخن، وعند التبريد إلى 20 °C ترسّب 152.8 g من CuSO₄·5H₂O (20.7 g/100 g ماء). (2) أُذيبت عينة من Na₂CO₃ متهدرت جزئيًا في كتلة مساوية من الماء، وبالتبريد إلى 0 °C بقي محلول كتلته ربع الكتلة الكلية (7.0 g/100 g ماء، والطور الصلب Na₂CO₃·10H₂O).',
   '(1) A sample of partly rehydrated CuSO₄: 200.0 g of it is dissolved in 250.0 g hot water, and on cooling to 20 °C 152.8 g CuSO₄·5H₂O precipitates (20.7 g/100 g water). (2) A partly hydrated Na₂CO₃ sample is dissolved in an equal mass of water; on cooling to 0 °C the remaining solution is one quarter of the total mass (7.0 g/100 g water; solid phase Na₂CO₃·10H₂O).'),
  ('ما متوسط عدد مولات الماء لكل مول ملح في كل عيّنة؟', 'What is the average number of moles of water per mole of salt in each sample?'),
  [f'(1) {g(nr12)}', f'(2) {g(nr13)}'],
  [(0, f'(1) {g(((200 - cu_c)/18)/(cu_c/159.5))}', 'أُهمل CuSO₄ الباقي ذائبًا في المحلول المشبع.'),
   (0, f'(1) {g((wat12/18)/(cu/249.5))}', 'استُعملت الكتلة المولية للبلورة (249.5) بدل CuSO₄ (159.5).'),
   (1, f'(2) {g(((100 - na_c)/18)/(na_c/106))}', 'أُهمل Na₂CO₃ الباقي ذائبًا في المحلول.')],
  [f'(1) يبقى محلول ${g(rem12, 4)}$ g فيه ${g(cu_s, 4)}$ g CuSO₄، وفي البلورات ${g(cu_c, 4)}$ g ⇒ الكلي ${g(cu, 4)}$ g، وماء العينة ${g(wat12, 4)}$ g (أي {pc(wat12/200)}).',
   f'المولات: $\\dfrac{{{g(wat12, 4)}/18}}{{{g(cu, 4)}/159.5}} = {g(nr12)}$.',
   f'(2) من 100 g عينة + 100 g ماء: محلول 50 g فيه {g(na_s, 3)} g، وبلورات 150 g فيها {g(na_c, 4)} g ⇒ Na₂CO₃ {g(na, 4)} g وماء العينة {g(100 - na, 4)} g ⇒ {g(nr13)}.'],
  kind='حساب'))
# 472
ra = (1 - fc)/sat(20.7)  # w/a
k14 = f('Na2CO3') + 2*0.177; rb = (3 - k14)/k14
L.append(MQ('472',
  ('(1) يُخلط CuSO₄ اللامائي بالماء عند 20 °C (20.7 g/100 g ماء، والطور الصلب CuSO₄·5H₂O) بنسبة تجعل كتلة الطور الصلب عند الاتزان مساوية لكتلة الملح اللامائي المأخوذ، وكتلة السائل مساوية لكتلة الماء المأخوذ. (2) يُخلط Na₂CO₃ اللامائي بالماء عند 20 °C (17.7%، والطور الصلب Na₂CO₃·10H₂O) بحيث تكون كتلة السائل عند الاتزان مِثلَي كتلة الصلب.',
   '(1) Anhydrous CuSO₄ is mixed with water at 20 °C (20.7 g/100 g water; solid phase CuSO₄·5H₂O) in a ratio such that at equilibrium the solid mass equals the mass of anhydrous salt taken and the liquid mass equals the mass of water taken. (2) Anhydrous Na₂CO₃ is mixed with water at 20 °C (17.7%; solid phase Na₂CO₃·10H₂O) so that at equilibrium the liquid mass is twice the solid mass.'),
  ('ما نسبة كتلة الماء إلى كتلة الملح المأخوذ في كلٍّ منهما؟', 'What is the mass ratio water : salt taken in each case?'),
  [f'(1) {g(ra)}', f'(2) {g(rb)}'],
  [(0, f'(1) {g(100/20.7)}', 'استُعملت الذوبانية مباشرة كأن الملح كله يذوب.'),
   (0, f'(1) {g((1 - fc)/0.207)}', 'عُدّت 20.7 g/100 g ماء نسبة كتلية 20.7%.'),
   (1, f'(2) {g(2/1)}', 'عُدّت كتلة الصلب مساوية لكتلة الملح وكتلة السائل مساوية لكتلة الماء.')],
  [f'(1) الملح $a$ يصير بلورات كتلتها $a$ فيها ${g(fc)}a$ CuSO₄، فيذوب ${g(1 - fc)}a$، والسائل كتلته $w$ ⇒ $\\dfrac{{{g(1 - fc)}a}}{{w}} = {g(sat(20.7))}$ ⇒ $w/a = {g(ra)}$.',
   f'(2) إذا كان الصلب $s$ والسائل $2s$: الملح $= {g(fna)}s + 0.177 \\times 2s = {g(k14)}s$، والكلي $3s$.',
   f'الماء $= (3 - {g(k14)})s$ ⇒ النسبة $= {g(rb)}$.'],
  kind='استنتاج'))
# 473A
f4 = 125.8/197.9; f2 = 125.8/161.9
salt15 = 0.425*100 + f4*200; x15 = (salt15 - 0.53*300)/(f2 - 0.53); r15 = x15/(300 - x15)
r15b = (0.53 - 0.425)/(f4 - 0.53)
L.append(MQ('473',
  ('عند 20 °C تركيز محلول MnCl₂ المشبع 42.5% والطور الصلب المتزن معه MnCl₂·4H₂O، وعند 80 °C تركيزه 53.0% والطور الصلب MnCl₂·2H₂O (Mn = 54.9). (1) في نظام متزن عند 20 °C كتلة الصلب مِثلا كتلة السائل، ثم سُخّن إلى 80 °C حتى الاتزان. (2) نظام متزن عند 20 °C إذا سُخّن إلى 80 °C ذاب الصلب كله تمامًا (نهمل التبخر).',
   'At 20 °C saturated MnCl₂ solution is 42.5% and the solid phase in equilibrium is MnCl₂·4H₂O; at 80 °C it is 53.0% and the solid phase MnCl₂·2H₂O (Mn = 54.9). (1) In an equilibrium system at 20 °C the solid mass is twice the liquid mass; it is heated to 80 °C until equilibrium. (2) An equilibrium system at 20 °C in which, on heating to 80 °C, the whole solid dissolves exactly (evaporation neglected).'),
  ('ما نسبة كتلة الصلب إلى السائل عند 80 °C في (1)، وعند 20 °C في (2)؟', 'What is the solid : liquid mass ratio at 80 °C in (1), and at 20 °C in (2)?'),
  [f'(1) {g(r15)}', f'(2) {g(r15b)}'],
  [(0, f'(1) {g((salt15 - 0.53*300)/(f4 - 0.53)/(300 - (salt15 - 0.53*300)/(f4 - 0.53)))}', 'عُدّ الطور الصلب عند 80 °C هو الرباعي الماء نفسه.'),
   (0, f'(1) {g(x15/300)}', 'نُسبت كتلة الصلب إلى الكتلة الكلية لا إلى السائل.'),
   (1, f'(2) {g((0.53 - 0.425)/(1 - 0.53))}', 'عُدّ الصلب MnCl₂ لامائيًا.')],
  [f'(1) من 100 g سائل و200 g صلب: MnCl₂ $= 42.5 + {g(f4)} \\times 200 = {g(salt15, 4)}$ g في 300 g.',
   f'عند 80 °C: $x = \\dfrac{{{g(salt15, 4)} - 0.530 \\times 300}}{{{g(f2)} - 0.530}} = {g(x15)}$ g من MnCl₂·2H₂O ⇒ النسبة $= {g(x15)}/{g(300 - x15)} = {g(r15)}$.',
   f'(2) السائل $L$ والصلب $S$: $0.425L + {g(f4)}S = 0.530(L + S)$ ⇒ $S/L = \\dfrac{{0.105}}{{{g(f4 - 0.53)}}} = {g(r15b)}$.'],
  kind='تحليل'))
write('../questions/6-2.json', 'الأملاح المتهدرتة', L)
