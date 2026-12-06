# الجزء 6، الدرس 4: تطبيقات المولارية (489–494) بأسلوب السؤال المطوَّر
from qlib import *
g = sig
M = lambda x: f'{g(x)} mol/dm³'

L = []
# 489
L.append(MQ('489',
  ('(1) خُلط 100.0 cm³ من H₂SO₄ تركيزه 1.00 mol/dm³ مع 100.0 cm³ من NaOH تركيزه 1.00 mol/dm³. (2) خُلط 150.0 cm³ من NaOH تركيزه 1.00 mol/dm³ مع 50.0 cm³ من H₃PO₄ تركيزه 0.500 mol/dm³. (3) خُلط 100.0 cm³ من CaCl₂ تركيزه 0.500 mol/dm³ مع 500.0 cm³ من Na₃PO₄ تركيزه 0.300 mol/dm³.',
   '(1) 100.0 cm³ 1.00 mol/dm³ H₂SO₄ and 100.0 cm³ 1.00 mol/dm³ NaOH are mixed. (2) 150.0 cm³ 1.00 mol/dm³ NaOH and 50.0 cm³ 0.500 mol/dm³ H₃PO₄ are mixed. (3) 100.0 cm³ 0.500 mol/dm³ CaCl₂ and 500.0 cm³ 0.300 mol/dm³ Na₃PO₄ are mixed.'),
  ('ما المادة الجديدة وكميتها، وما المتبقي من المتفاعلات في كل حالة؟', 'What new substance forms and how much, and what remains of the reactants in each case?'),
  ['(1) NaHSO₄ 0.100 mol، لا يتبقى شيء', '(2) Na₃PO₄ 0.0250 mol، يتبقى NaOH 0.0750 mol', '(3) Ca₃(PO₄)₂ 0.0167 mol، يتبقى Na₃PO₄ 0.117 mol'],
  [(0, '(1) Na₂SO₄ 0.0500 mol، يتبقى H₂SO₄ 0.0500 mol', 'افتُرض تكوّن الملح المتعادل، وبنسبة 1:1 لا يتكوّن إلا الملح الحمضي.'),
   (1, '(2) NaH₂PO₄ 0.0250 mol، يتبقى NaOH 0.125 mol', 'لم يُنتبه إلى أن NaOH بزيادة كبيرة (6:1) فيتكوّن الفوسفات الثلاثي.'),
   (2, '(3) Ca₃(PO₄)₂ 0.0500 mol، يتبقى Na₃PO₄ 0.100 mol', 'أُهملت المعاملات: $3CaCl_2 + 2Na_3PO_4$ ⇒ مول الراسب ثلث مول CaCl₂.')],
  ['(1) H₂SO₄ وNaOH 0.100 mol لكلٍّ ⇒ $H_2SO_4 + NaOH → NaHSO_4 + H_2O$.',
   '(2) NaOH 0.150 mol وH₃PO₄ 0.0250 mol ⇒ $H_3PO_4 + 3NaOH → Na_3PO_4 + 3H_2O$ يستهلك 0.0750 mol فيبقى 0.0750 mol.',
   '(3) CaCl₂ 0.0500 mol وNa₃PO₄ 0.150 mol ⇒ $3CaCl_2 + 2Na_3PO_4 → Ca_3(PO_4)_2 + 6NaCl$: الراسب $0.0500/3 = 0.0167$ mol وNaCl 0.100 mol، ويبقى Na₃PO₄ $0.150 - 0.0333 = 0.117$ mol.'],
  kind='تحليل', diff='متوسط'))
# 490
m1 = 108 + 118.5; V1 = m1/1.09; c1 = 0.5/V1*1000; e1 = (2.5 - c1)/c1
m2 = 108 + 121 - 0.1*143.3; V2 = m2/1.025; ch = 0.4/V2*1000; cn = 0.1/V2*1000; e2 = (2.0 - ch)/ch
L.append(MQ('490',
  ('(1) خُلط 100.0 cm³ من HCl تركيزه 5.00 mol/dm³ (الكثافة 1.08 g/cm³) مع 100.0 cm³ من NaOH تركيزه 5.00 mol/dm³ (الكثافة 1.185 g/cm³)، وكثافة الناتج 1.09 g/cm³. (2) خُلط 100.0 cm³ من HCl نفسه مع 100.0 cm³ من AgNO₃ تركيزه 1.00 mol/dm³ (الكثافة 1.21 g/cm³)، وكثافة المحلول بعد ترشيح الراسب 1.025 g/cm³.',
   '(1) 100.0 cm³ 5.00 mol/dm³ HCl (density 1.08 g/cm³) is mixed with 100.0 cm³ 5.00 mol/dm³ NaOH (density 1.185 g/cm³); the density of the product is 1.09 g/cm³. (2) 100.0 cm³ of the same HCl is mixed with 100.0 cm³ 1.00 mol/dm³ AgNO₃ (density 1.21 g/cm³); after filtering off the precipitate the density is 1.025 g/cm³.'),
  ('ما الحجم والمولارية في كل حالة، وما الخطأ النسبي لو جُمع الحجمان؟', 'What are the volume and molarity in each case, and the percentage error if the volumes were added?'),
  [f'(1) {g(V1, 4)} cm³ · NaCl {M(c1)} · خطأ {g(e1*100, 2)}%', f'(2) {g(V2, 4)} cm³ · HCl {M(ch)} · HNO₃ {M(cn)} · خطأ {g(e2*100, 2)}%'],
  [(0, f'(1) {g(226.5, 4)} cm³ · NaCl {M(0.5/0.2265)} · خطأ {g((2.5 - 0.5/0.2265)/(0.5/0.2265)*100, 2)}%', 'استُعملت الكتلة (g) على أنها الحجم (cm³) دون القسمة على الكثافة.'),
   (1, f'(2) {g((108 + 121)/1.025, 4)} cm³ · HCl {M(0.4/((108 + 121)/1.025)*1000)} · HNO₃ {M(0.1/((108 + 121)/1.025)*1000)} · خطأ {g((2.0 - 0.4/((108 + 121)/1.025)*1000)/(0.4/((108 + 121)/1.025)*1000)*100, 2)}%', 'لم تُطرح كتلة AgCl المترسب قبل حساب الحجم.'),
   (1, f'(2) {g(V2, 4)} cm³ · HCl {M(0.5/V2*1000)} · HNO₃ {M(cn)} · خطأ {g(e2*100, 2)}%', 'لم يُطرح HCl المستهلك في ترسيب AgCl.')],
  [f'(1) الكتلة $108 + 118.5 = 226.5$ g ⇒ الحجم $226.5/1.09 = {g(V1, 4)}$ cm³؛ NaCl 0.500 mol ⇒ {M(c1)}؛ بجمع الحجوم 2.50 mol/dm³ ⇒ خطأ {g(e1*100, 2)}%.',
   f'(2) AgCl 0.100 mol = 14.33 g؛ الكتلة $108 + 121 - 14.33 = {g(m2, 5)}$ g ⇒ {g(V2, 4)} cm³.',
   f'يبقى HCl 0.400 mol ويتكوّن HNO₃ 0.100 mol ⇒ {M(ch)} و{M(cn)}؛ بجمع الحجوم 2.00 mol/dm³ ⇒ خطأ {g(e2*100, 2)}%.'],
  kind='حساب'))
# 491
m3 = 100 + 101 - 0.01*143.3; V3 = m3/1.015; c3 = 0.01/V3*1000; e3 = (0.05 - c3)/c3
V4 = 201/1.005; c4 = 0.02/V4*1000; e4 = (0.1 - c4)/c4
L.append(MQ('491',
  ('(1) خُلط 100.0 cm³ من HCl تركيزه 0.100 mol/dm³ (الكثافة 1.000) مع 100.0 cm³ من AgNO₃ تركيزه 0.100 mol/dm³ (الكثافة 1.010)، وكثافة المحلول بعد الترشيح 1.015 g/cm³. (2) خُلط 100.0 cm³ من HNO₃ تركيزه 0.200 mol/dm³ (الكثافة 1.00) مع كمية مكافئة من KOH تركيزه 0.200 mol/dm³ (الكثافة 1.01)، وكثافة الناتج 1.005 g/cm³.',
   '(1) 100.0 cm³ 0.100 mol/dm³ HCl (density 1.000) is mixed with 100.0 cm³ 0.100 mol/dm³ AgNO₃ (density 1.010); after filtering, the density is 1.015 g/cm³. (2) 100.0 cm³ 0.200 mol/dm³ HNO₃ (density 1.00) is mixed with a stoichiometric amount of 0.200 mol/dm³ KOH (density 1.01); the product density is 1.005 g/cm³.'),
  ('ما المولارية في كلٍّ منهما، وما الخطأ لو جُمعت الحجوم؟ وما الاستنتاج للمحاليل المخففة؟', 'What is the molarity in each, the error if volumes were added, and the conclusion for dilute solutions?'),
  [f'(1) HNO₃ {M(c3)} (خطأ {g(e3*100, 2)}%)', f'(2) KNO₃ {M(c4)} (خطأ ≈ 0%)', 'حجوم المحاليل المخففة (≤ 0.1 mol/dm³) تُجمع تقريبًا'],
  [(0, f'(1) AgCl {M(c3)} (خطأ {g(e3*100, 2)}%)', 'AgCl يترسب ويُرشَّح، والمذاب الباقي HNO₃.'),
   (1, f'(2) KNO₃ {M(0.02/0.1*1000/1000)} (خطأ {g((0.2 - c4)/c4*100, 3)}%)', 'نُسبت كمية KNO₃ إلى حجم الحمض وحده (100 cm³).'),
   (2, 'حجوم المحاليل لا تُجمع أبدًا حتى المخففة', 'الخطأ هنا لا يتجاوز نحو 2%، فالحجوم تجمع تقريبًا في المحاليل المخففة.')],
  [f'(1) AgCl 0.0100 mol = 1.433 g؛ الكتلة $201 - 1.433 = {g(m3, 5)}$ g ⇒ {g(V3, 4)} cm³ ⇒ HNO₃ {M(c3)}.',
   f'(2) الكتلة $100 + 101 = 201$ g ⇒ {g(V4, 4)} cm³ ⇒ KNO₃ 0.0200 mol ⇒ {M(c4)}.',
   'الخطأ صغير جدًّا في المحاليل المخففة (نحو $10^{-1}$ mol/dm³ أو أقل)، فيمكن عدّ حجومها جمعية.'],
  kind='تحليل'))
# 492–493
L.append(MQ('492–493',
  ('تُعدّ الحجوم جمعية في المحاليل المخففة. (1) 100 cm³ من K₂CO₃ تركيزه 0.010 mol/dm³ + 50.0 cm³ من BaCl₂ تركيزه 0.010 mol/dm³؛ (2) 50.0 cm³ من CaCl₂ تركيزه 0.010 mol/dm³ + 50.0 cm³ من AgNO₃ تركيزه 0.010 mol/dm³؛ (3) 50.0 cm³ من H₂SO₄ تركيزه 0.200 mol/dm³ + 150.0 cm³ من NaOH تركيزه 0.0200 mol/dm³؛ (4) 150.0 cm³ من HCl تركيزه 0.10 mol/dm³ + 50.0 cm³ من KOH تركيزه 0.200 mol/dm³.',
   'Volumes of dilute solutions are additive. (1) 100 cm³ 0.010 mol/dm³ K₂CO₃ + 50.0 cm³ 0.010 mol/dm³ BaCl₂; (2) 50.0 cm³ 0.010 mol/dm³ CaCl₂ + 50.0 cm³ 0.010 mol/dm³ AgNO₃; (3) 50.0 cm³ 0.200 mol/dm³ H₂SO₄ + 150.0 cm³ 0.0200 mol/dm³ NaOH; (4) 150.0 cm³ 0.10 mol/dm³ HCl + 50.0 cm³ 0.200 mol/dm³ KOH.'),
  ('ما مولارية المذابات في المحلول الناتج في كل حالة؟', 'What are the molarities of the solutes in each resulting solution?'),
  [f'(1) K₂CO₃ {M(0.0005/0.15)}، KCl {M(0.001/0.15)}', f'(2) CaCl₂ {M(0.0025)}، Ca(NO₃)₂ {M(0.0025)}', f'(3) H₂SO₄ {M(0.035)}، NaHSO₄ {M(0.015)}', f'(4) KCl {M(0.05)}، HCl {M(0.025)}'],
  [(0, f'(1) K₂CO₃ {M(0.0005/0.15)}، KCl {M(0.0005/0.15)}', 'كل مول BaCl₂ يعطي مولين من KCl.'),
   (2, f'(3) Na₂SO₄ {M(0.0015/0.2)}، H₂SO₄ {M(0.0085/0.2)}', 'افتُرض تكوّن Na₂SO₄ مع أن الحمض بزيادة كبيرة فيتكوّن NaHSO₄.'),
   (3, f'(4) KCl {M(0.01/0.15)}، HCl {M(0.005/0.15)}', 'نُسبت الكميات إلى حجم الحمض وحده (150 cm³).')],
  ['(1) BaCO₃ يترسب (0.000500 mol)، فيبقى K₂CO₃ 0.000500 mol ويتكوّن KCl 0.00100 mol في 150 cm³.',
   '(2) $CaCl_2 + 2AgNO_3 → 2AgCl + Ca(NO_3)_2$: AgNO₃ 0.000500 mol يستهلك 0.000250 mol CaCl₂ ⇒ يبقى 0.000250 mol ويتكوّن Ca(NO₃)₂ 0.000250 mol في 100 cm³.',
   '(3) H₂SO₄ 0.0100 mol وNaOH 0.00300 mol ⇒ NaHSO₄ 0.00300 mol ويبقى H₂SO₄ 0.00700 mol في 200 cm³؛ (4) KOH 0.0100 mol ⇒ KCl 0.0100 mol ويبقى HCl 0.00500 mol في 200 cm³.'],
  kind='حساب', diff='متوسط'))
# 494
L.append(MQ('494',
  ('(1) خُلط 150.0 cm³ من KOH تركيزه 2.00 mol/dm³ مع 75.0 cm³ من H₂SO₄ تركيزه 0.500 mol/dm³، ثم خُفّف إلى 1.000 dm³ في دورق حجمي. (2) خُلط 10.00 cm³ من HNO₃ تركيزه 5.00 mol/dm³ مع 20.00 cm³ من KOH تركيزه 1.00 mol/dm³، ثم خُفّف إلى 500.0 cm³.',
   '(1) 150.0 cm³ 2.00 mol/dm³ KOH and 75.0 cm³ 0.500 mol/dm³ H₂SO₄ are mixed and diluted to 1.000 dm³ in a volumetric flask. (2) 10.00 cm³ 5.00 mol/dm³ HNO₃ and 20.00 cm³ 1.00 mol/dm³ KOH are mixed and diluted to 500.0 cm³.'),
  ('ما مولارية المذابات في المحلولين النهائيين؟', 'What are the molarities of the solutes in the final solutions?'),
  [f'(1) K₂SO₄ {M(0.0375)}، KOH {M(0.225)}', f'(2) KNO₃ {M(0.04)}، HNO₃ {M(0.06)}'],
  [(0, f'(1) K₂SO₄ {M(0.0375)}، KOH {M(0.2625)}', 'طُرح مول واحد من KOH لكل مول H₂SO₄ بدل مولين.'),
   (0, f'(1) K₂SO₄ {M(0.0375/0.225)}، KOH {M(0.225/0.225)}', 'نُسبت الكميات إلى حجم الخليط (225 cm³) لا إلى 1.000 dm³.'),
   (1, f'(2) KNO₃ {M(0.02/0.03)}، HNO₃ {M(0.03/0.03)}', 'نُسبت الكميات إلى حجم الخليط (30 cm³) قبل التخفيف.')],
  ['(1) KOH 0.300 mol وH₂SO₄ 0.0375 mol: $2KOH + H_2SO_4 → K_2SO_4 + 2H_2O$ يستهلك 0.0750 mol KOH.',
   'يبقى KOH 0.225 mol ويتكوّن K₂SO₄ 0.0375 mol في 1.000 dm³.',
   '(2) HNO₃ 0.0500 mol وKOH 0.0200 mol ⇒ KNO₃ 0.0200 mol وHNO₃ 0.0300 mol في 0.5000 dm³ ⇒ 0.0400 و0.0600 mol/dm³.'],
  kind='حساب', diff='متوسط'))
write('../questions/6-4.json', 'تطبيقات المولارية', L)
