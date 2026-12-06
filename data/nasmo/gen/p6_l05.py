# الجزء 6، الدرس 5: التحليل الحجمي — المعايرة (495–514) بأسلوب السؤال المطوَّر
from qlib import *
g = sig
M = lambda x, n=3: f'{g(x, n)} mol/dm³'

def pc(x):
    assert 0 < x < 1, x
    return f'{g(x*100)}%'

L = []
# 495–496
a, b, c = 11.50*0.100/10, 12.53*0.0987/10, 9.85*0.0988/10
d, e = 12.50*0.100/2/10, 9.85*0.105/2/10
L.append(MQ('495–496',
  ('عويرت عيّنات حجم كلٍّ منها 10.00 cm³: (1) HCl بـ 11.50 cm³ من NaOH تركيزه 0.100 mol/dm³؛ (2) حمض أسيتيك بـ 12.53 cm³ من NaOH تركيزه 0.0987 mol/dm³؛ (3) NaCl بـ 9.85 cm³ من AgNO₃ تركيزه 0.0988 mol/dm³؛ (4) H₂SO₄ بـ 12.50 cm³ من NaOH تركيزه 0.100 mol/dm³؛ (5) حمض أكساليك بـ 9.85 cm³ من NaOH تركيزه 0.105 mol/dm³.',
   'Samples of 10.00 cm³ each are titrated: (1) HCl with 11.50 cm³ 0.100 mol/dm³ NaOH; (2) acetic acid with 12.53 cm³ 0.0987 mol/dm³ NaOH; (3) NaCl with 9.85 cm³ 0.0988 mol/dm³ AgNO₃; (4) H₂SO₄ with 12.50 cm³ 0.100 mol/dm³ NaOH; (5) oxalic acid with 9.85 cm³ 0.105 mol/dm³ NaOH.'),
  ('ما تراكيز المحاليل الخمسة؟', 'What are the concentrations of the five solutions?'),
  [f'(1) {M(a)}', f'(2) {M(b, 4)}', f'(3) {M(c)}', f'(4) {M(d)}', f'(5) {M(e)}'],
  [(3, f'(4) {M(2*d)}', 'عُدّ H₂SO₄ أحادي البروتون؛ لكل مول منه مولان من NaOH.'),
   (4, f'(5) {M(2*e)}', 'عُدّ حمض الأكساليك أحادي البروتون، وهو ثنائي.'),
   (0, f'(1) {M(10*0.100/11.50)}', 'عُكست النسبة بين الحجمين: $c = c_{قياسي}V_{قياسي}/V_{عينة}$.')],
  ['في المعايرة: $n_{قياسي} = cV$، ثم تُطبَّق نسبة المعادلة، ثم $c_{عينة} = n/V_{عينة}$.',
   f'(1) $11.50 \\times 0.100 = 1.150$ mmol ⇒ {M(a)}؛ (2) {g(12.53*0.0987, 4)} mmol ⇒ {M(b, 4)}؛ (3) Ag⁺ : Cl⁻ = 1:1 ⇒ {M(c)}.',
   f'(4) $H_2SO_4 + 2NaOH$ ⇒ 0.625 mmol ⇒ {M(d)}؛ (5) $(COOH)_2 + 2NaOH$ ⇒ {g(9.85*0.105/2, 4)} mmol ⇒ {M(e)}.'],
  kind='حساب', diff='سهل'))
# 497–498
ox = 12.00*0.020*5/2/10; fe = 8.50*0.020*5/10; cl = 15.60*0.0988/2/10
v8a = 8.71*0.1/2*2/5/0.020; v8b = 9.88*0.0989*2/3/0.020
L.append(MQ('497–498',
  ('معايرات أكسدة واختزال (تُوازن المعادلات أولًا): (1) 10.00 cm³ من حمض الأكساليك تتأكسد بـ 12.00 cm³ من KMnO₄ تركيزه 0.020 mol/dm³ في وسط حمضي؛ (2) 10.00 cm³ من محلول Fe²⁺ تتأكسد بـ 8.50 cm³ من KMnO₄ 0.020 mol/dm³؛ (3) أُضيف KI بزيادة إلى 10.00 cm³ من ماء الكلور، وعويرت I₂ الناتج بـ 15.60 cm³ من Na₂S₂O₃ تركيزه 0.0988 mol/dm³؛ (4) محلول حمض أكساليك احتاج 8.71 cm³ من NaOH 0.100 mol/dm³؛ (5) محلول حمض فورميك احتاج 9.88 cm³ من NaOH 0.0989 mol/dm³، ويُؤكسد بـ KMnO₄ 0.020 mol/dm³ في وسط قلوي ضعيف إلى MnO₂.',
   'Redox titrations (balance the equations first): (1) 10.00 cm³ oxalic acid is oxidised by 12.00 cm³ 0.020 mol/dm³ KMnO₄ in acid; (2) 10.00 cm³ Fe²⁺ solution by 8.50 cm³ 0.020 mol/dm³ KMnO₄; (3) excess KI is added to 10.00 cm³ chlorine water and the I₂ formed is titrated with 15.60 cm³ 0.0988 mol/dm³ Na₂S₂O₃; (4) an oxalic acid solution required 8.71 cm³ 0.100 mol/dm³ NaOH; (5) a formic acid solution required 9.88 cm³ 0.0989 mol/dm³ NaOH and is oxidised by 0.020 mol/dm³ KMnO₄ in slightly alkaline medium to MnO₂.'),
  ('ما تراكيز (1)–(3) (والكلور بـ g/dm³)، وحجما KMnO₄ اللازمان في (4) و(5)؟', 'What are the concentrations in (1)–(3) (chlorine also in g/dm³), and the KMnO₄ volumes in (4) and (5)?'),
  [f'(1) {M(ox, 2)}', f'(2) {M(fe, 3)}', f'(3) {M(cl, 3)} = {g(cl*70.9, 3)} g/dm³', f'(4) {g(v8a, 3)} cm³', f'(5) {g(v8b, 4)} cm³'],
  [(0, f'(1) {M(12.00*0.020*2/5/10, 2)}', 'عُكست نسبة المعادلة: 2 MnO₄⁻ تؤكسد 5 جزيئات أكساليك.'),
   (2, f'(3) {M(cl*2, 3)} = {g(cl*2*70.9, 3)} g/dm³', 'لكل مول Cl₂ يتكوّن مول I₂ يستهلك مولين من الثيوكبريتات.'),
   (4, f'(5) {g(9.88*0.0989*2/5/0.020, 4)} cm³', 'استُعملت نسبة الوسط الحمضي (2:5) بدل نسبة الاختزال إلى MnO₂ (2:3).')],
  ['$2MnO_4^- + 5(COOH)_2 + 6H^+ → 2Mn^{2+} + 10CO_2 + 8H_2O$؛ $MnO_4^- + 5Fe^{2+} + 8H^+ → Mn^{2+} + 5Fe^{3+} + 4H_2O$؛ $Cl_2 + 2I^- → 2Cl^- + I_2$، $I_2 + 2S_2O_3^{2-} → 2I^- + S_4O_6^{2-}$.',
   f'(1) MnO₄⁻ 0.240 mmol ⇒ أكساليك 0.600 mmol ⇒ {M(ox, 2)}؛ (2) 0.170 mmol ⇒ Fe²⁺ 0.850 mmol ⇒ {M(fe)}؛ (3) S₂O₃²⁻ {g(15.6*0.0988, 4)} mmol ⇒ Cl₂ النصف ⇒ {M(cl)}، $\\times 70.9 = {g(cl*70.9, 3)}$ g/dm³.',
   f'(4) أكساليك 0.4355 mmol ⇒ MnO₄⁻ $\\times 2/5$ ⇒ {g(v8a, 3)} cm³؛ (5) $2MnO_4^- + 3HCOOH → 2MnO_2 + 3CO_2 + 2H_2O + 2OH^-$: HCOOH {g(9.88*0.0989, 4)} mmol ⇒ MnO₄⁻ $\\times 2/3$ ⇒ {g(v8b, 4)} cm³.'],
  kind='حساب'))
# 499
n9 = 11.06*0.0987; s9 = n9/10; m9 = n9*10*60.05/1000; o9 = n9*10/10
n9b = 10.08*0.0988/2; s9b = n9b/10; m9b = n9b*10*98.08/1000; o9b = s9b*20
L.append(MQ('499',
  ('(1) خُفّف 10.00 cm³ من حمض الأسيتيك إلى 100.0 cm³ (المحلول الأصلي للتحليل)، وعويرت 10.00 cm³ منه بـ NaOH تركيزه 0.0987 mol/dm³ فكان متوسط الحجم 11.06 cm³. (2) خُفّف 5.00 cm³ من H₂SO₄ إلى 100.0 cm³، وعويرت 10.00 cm³ منه بـ NaOH تركيزه 0.0988 mol/dm³ فكان المتوسط 10.08 cm³.',
   '(1) 10.00 cm³ acetic acid is diluted to 100.0 cm³ (stock solution); 10.00 cm³ portions are titrated with 0.0987 mol/dm³ NaOH, average 11.06 cm³. (2) 5.00 cm³ H₂SO₄ is diluted to 100.0 cm³; 10.00 cm³ portions are titrated with 0.0988 mol/dm³ NaOH, average 10.08 cm³.'),
  ('ما تركيز المحلول المخفف، وكتلة الحمض في العينة، وتركيز العينة الأصلية في كلٍّ منهما؟', 'What are the stock concentration, the mass of acid in the sample and the concentration of the original sample in each?'),
  [f'(1) {M(s9, 4)} · {g(m9, 4)} g · {M(o9, 4)}', f'(2) {M(s9b, 4)} · {g(m9b, 4)} g · {M(o9b, 4)}'],
  [(0, f'(1) {M(s9, 4)} · {g(m9/10, 4)} g · {M(s9, 4)}', 'لم يُضرب في معامل التخفيف (10×)، فعُدّ المحلول المخفف هو العينة.'),
   (1, f'(2) {M(2*s9b, 4)} · {g(2*m9b, 4)} g · {M(2*o9b, 4)}', 'عُدّ H₂SO₄ أحادي البروتون.'),
   (1, f'(2) {M(s9b, 4)} · {g(m9b, 4)} g · {M(s9b*10, 4)}', 'استُعمل معامل تخفيف 10 بدل 20 (5.00 → 100.0 cm³).')],
  [f'(1) NaOH ${g(n9, 4)}$ mmol = الحمض في 10.00 cm³ ⇒ {M(s9, 4)}؛ في 100 cm³ ${g(n9*10, 4)}$ mmol $\\times 60.05 = {g(m9, 4)}$ g.',
   f'العينة 10.00 cm³ فيها الكمية كلها ⇒ {M(o9, 4)} (تخفيف 10×).',
   f'(2) H₂SO₄ $= {g(10.08*0.0988, 4)}/2 = {g(n9b, 4)}$ mmol ⇒ {M(s9b, 4)}؛ في 100 cm³ {g(n9b*10, 4)} mmol = {g(m9b, 4)} g في 5.00 cm³ ⇒ {M(o9b, 4)} (تخفيف 20×).'],
  kind='حساب'))
# 500
pb = 16.25*0.500/3; pbt = pb*40; w0 = pbt*331.2/1000/100; sol0 = w0/(1 - w0)*100
cr1 = 8.70*0.100/3*10; w1 = cr1*162/1000; cr2 = 7.50*0.100/3*4; w2 = cr2*162/1000
Mh = 162/((w1*100 - w2*1)/99); nh = (Mh - 162)/18
assert abs(nh - 10) < 0.2, nh
L.append(MQ('500',
  ('(1) من 100.0 g من محلول Pb(NO₃)₂ المشبع عند 20 °C حُضّر 1000.0 cm³ محلولًا؛ في كل 25.0 cm³ رُسّب الرصاص كرومات، ثم حُرّر من الراسب I₂ بـ KI في وسط حمضي وعويرت بـ 16.25 cm³ من Na₂S₂O₃ تركيزه 0.500 mol/dm³. (2) من 1.000 g من محلول Na₂CrO₄ المشبع عند 20 °C حُضّر 100.0 cm³، وعويرت 10.00 cm³ منه (بعد KI في وسط حمضي) بـ 8.70 cm³ من Na₂S₂O₃ تركيزه 0.100 mol/dm³. بتبريد 100 g من المحلول المشبع إلى 0 °C ترسّب 99 g بلورات، ومن المحلول المتبقي حُضّر 100 cm³ واحتاجت 25.00 cm³ منه 7.50 cm³ من المحلول القياسي.',
   '(1) From 100.0 g saturated Pb(NO₃)₂ solution at 20 °C, 1000.0 cm³ stock is made; in each 25.0 cm³ lead is precipitated as chromate, I₂ is liberated from the precipitate with KI in acid and titrated with 16.25 cm³ 0.500 mol/dm³ Na₂S₂O₃. (2) From 1.000 g saturated Na₂CrO₄ solution at 20 °C, 100.0 cm³ is made; 10.00 cm³ (after KI in acid) needs 8.70 cm³ 0.100 mol/dm³ Na₂S₂O₃. Cooling 100 g saturated solution to 0 °C deposits 99 g crystals; from the remaining solution 100 cm³ is made, and 25.00 cm³ needs 7.50 cm³ titrant.'),
  ('ما تركيز Pb(NO₃)₂ المشبع وذوبانيته في (1)، وعدد جزيئات ماء التبلور في كرومات الصوديوم في (2)؟', 'What are the composition and solubility of saturated Pb(NO₃)₂ in (1), and the number of water molecules in the sodium chromate crystals in (2)?'),
  [f'(1) {pc(w0)} · {g(sol0)} g/100 g ماء', '(2) Na₂CrO₄·10H₂O'],
  [(0, f'(1) {pc(w0*3/1.5)} · {g(w0*2/(1 - w0*2)*100)} g/100 g ماء', 'عُدّ كل Pb مقابل 1.5 مول S₂O₃²⁻ (نصف I₂) بدل 3.'),
   (0, f'(1) {pc(w0)} · {g(w0*100)} g/100 g ماء', 'عُدّت النسبة الكتلية ذوبانية لكل 100 g ماء.'),
   (1, '(2) Na₂CrO₄·4H₂O', f'بأربعة جزيئات تكون نسبة الملح في البلورات {pc(162/234)} لا {pc((w1*100 - w2*1)/99)}.')],
  ['كل كرومات تُطلق 1.5 I₂ ⇒ 3 S₂O₃²⁻: $2CrO_4^{2-} + 6I^- + 16H^+ → 2Cr^{3+} + 3I_2 + 8H_2O$.',
   f'(1) S₂O₃²⁻ 8.125 mmol ⇒ Pb ${g(pb, 4)}$ mmol في 25.0 cm³ ⇒ ${g(pbt, 4)}$ mmol في 1000 cm³ $\\times 331.2$ = {g(pbt*0.3312, 4)} g في 100 g ⇒ {pc(w0)}، أي {g(sol0)} g/100 g ماء.',
   f'(2) CrO₄²⁻ $0.290 \\times 10 = 2.90$ mmol في 1 g ⇒ {pc(w1)}؛ بعد التبريد {pc(w2)}. من 100 g: الملح في 99 g بلورات $= {g(w1*100, 4)} - {g(w2, 3)} = {g(w1*100 - w2, 4)}$ g ⇒ $M = 162/{g((w1*100 - w2)/99, 4)} = {g(Mh, 4)}$ ⇒ {g(nh)} ≈ 10 H₂O.'],
  kind='استنتاج'))
# 501
h1 = 12.46*0.500/2*40; m1 = h1*98.08/1000; w1a = m1/16.55; rw = (w1a/0.20 - 1)*1.655
h2 = 20.15*0.1085/2/5*10; mw = h2*98.08/1126; nf = h2/(h2 + (1126 - h2*98.08)/18.02); va = 500/h2; ma = va*1.126; wat = 1030 - ma
L.append(MQ('501',
  ('(1) كتلة 10.00 cm³ من حمض كبريتيك 16.55 g؛ خُفّفت إلى 200.0 cm³ وعويرت 5.00 cm³ منها بـ NaOH تركيزه 0.500 mol/dm³ (المتوسط 12.46 cm³). (2) حمض كبريتيك كثافته 1.126 g/cm³ خُفّف عشر مرات، وعويرت 5.00 cm³ منه بـ NaOH تركيزه 0.1085 mol/dm³ (المتوسط 20.15 cm³)؛ ويراد منه 1.000 dm³ من محلول 0.500 mol/dm³ كثافته 1.030 g/cm³.',
   '(1) 10.00 cm³ sulfuric acid weighs 16.55 g; it is diluted to 200.0 cm³ and 5.00 cm³ portions are titrated with 0.500 mol/dm³ NaOH (average 12.46 cm³). (2) Sulfuric acid of density 1.126 g/cm³ is diluted tenfold; 5.00 cm³ is titrated with 0.1085 mol/dm³ NaOH (average 20.15 cm³); 1.000 dm³ of 0.500 mol/dm³ solution of density 1.030 g/cm³ is to be made from it.'),
  ('ما النسبة الكتلية للحمض في (1) ونسبة حجم الماء إلى الحمض لتخفيفه إلى 20.00%، وما التركيز في (2) وحجما الحمض والماء اللازمان؟', 'What is the w/w% in (1) and the water : acid volume ratio to dilute it to 20.00%, and what is the concentration in (2) and the volumes of acid and water needed?'),
  [f'(1) {pc(w1a)} · ماء : حمض = {g(rw)} : 1', f'(2) {M(h2, 4)} ({pc(mw)}) · {g(va, 4)} cm³ حمض + {g(wat, 4)} cm³ ماء'],
  [(0, f'(1) {pc(w1a)} · ماء : حمض = {g(w1a/0.20 - 1)} : 1', 'أُعطيت نسبة الكتل لا الحجوم (كثافة الحمض 1.655 g/cm³).'),
   (1, f'(2) {M(h2, 4)} ({pc(mw)}) · {g(va, 4)} cm³ حمض + {g(1000 - va, 4)} cm³ ماء', 'جُمعت الحجوم بدل حساب الماء من الكتل والكثافة.'),
   (1, f'(2) {M(h2, 4)} ({pc(nf)}) · {g(va, 4)} cm³ حمض + {g(wat, 4)} cm³ ماء', 'أُعطيت النسبة المولية مكان النسبة الكتلية.')],
  [f'(1) NaOH 6.230 mmol ⇒ H₂SO₄ 3.115 mmol في 5 cm³ ⇒ {g(h1, 4)} mmol في 200 cm³ = {g(m1, 4)} g من 16.55 g ⇒ {pc(w1a)}.',
   f'لكل 1 cm³ حمض (1.655 g): الماء $1.655 \\times ({g(w1a)}/0.200 - 1) = {g(rw)}$ g ⇒ النسبة {g(rw)} : 1.',
   f'(2) H₂SO₄ في المخفف $1.093/5$ mmol/cm³ ⇒ الأصلي {M(h2, 4)}، $= {g(h2*98.08, 4)}/1126$ = {pc(mw)} (النسبة المولية {pc(nf)}). يلزم 0.500 mol ⇒ {g(va, 4)} cm³ = {g(ma, 4)} g، والماء $1030 - {g(ma, 4)} = {g(wat, 4)}$ g.'],
  kind='حساب'))
# 502–503
cu = 11.50*0.0985*25; imp = 1 - cu*249.7/1000/8.000
nc = 9.95*0.101/2*20; nacl = (1.25 - nc*106/1000)/1.25
ws = 23.50*0.1/2*10; Ms = 2.000/(ws/1000); ws_n = (Ms - 134)/18
wb = 16.14*0.0979/2*25; Mb = 2.5/(wb/1000); wb_n = (Mb - 90.04)/18
wc = 12.00*0.100/2*25; Mc = 2.805/(wc/1000); wc_n = (Mc - 106)/18
L.append(MQ('502–503',
  ('(1) من 8.000 g من كبريتات النحاس المتهدرتة غير النقية حُضّر 250.0 cm³؛ أُضيف KI بزيادة إلى 10.00 cm³ (في وسط حمضي)، وعويرت I₂ بـ 11.50 cm³ من Na₂S₂O₃ تركيزه 0.0985 mol/dm³ (2Cu²⁺ + 4I⁻ → 2CuI + I₂). (2) من 1.2500 g من Na₂CO₃ يحتوي NaCl حُضّر 200 cm³، وعويرت 10.00 cm³ بـ 9.95 cm³ من HCl تركيزه 0.101 mol/dm³. (3) من 2.000 g من أكسالات صوديوم متهدرتة حُضّر 100.0 cm³، وعويرت 10.00 cm³ بـ 23.50 cm³ من Ce(SO₄)₂ تركيزه 0.1000 mol/dm³. (4) من 2.500 g من حمض الأكساليك حُضّر 250.0 cm³، وعادل 10.00 cm³ منه 16.14 cm³ من NaOH 0.0979 mol/dm³. (5) من 2.805 g من صودا فقدت جزءًا من ماء تبلورها حُضّر 250.0 cm³، وعويرت 10.00 cm³ بـ 12.00 cm³ من HCl 0.100 mol/dm³.',
   '(1) From 8.000 g impure blue vitriol 250.0 cm³ stock is made; excess KI is added to 10.00 cm³ (acidic) and the I₂ is titrated with 11.50 cm³ 0.0985 mol/dm³ Na₂S₂O₃ (2Cu²⁺ + 4I⁻ → 2CuI + I₂). (2) From 1.2500 g Na₂CO₃ containing NaCl 200 cm³ is made; 10.00 cm³ is titrated with 9.95 cm³ 0.101 mol/dm³ HCl. (3) From 2.000 g hydrated sodium oxalate 100.0 cm³ is made; 10.00 cm³ is titrated with 23.50 cm³ 0.1000 mol/dm³ Ce(SO₄)₂. (4) From 2.500 g oxalic acid 250.0 cm³ is made; 10.00 cm³ is neutralised by 16.14 cm³ 0.0979 mol/dm³ NaOH. (5) From 2.805 g soda that lost part of its crystal water 250.0 cm³ is made; 10.00 cm³ is titrated with 12.00 cm³ 0.100 mol/dm³ HCl.'),
  ('ما نسبة الشوائب في (1)، ونسبة NaCl في (2)، وعدد جزيئات ماء التبلور في (3)–(5)؟', 'What is the % impurity in (1), the % NaCl in (2), and the number of crystal-water molecules in (3)–(5)?'),
  [f'(1) {pc(imp)}', f'(2) {pc(nacl)}', f'(3) {g(ws_n, 2)}', f'(4) {g(wb_n, 2)}', f'(5) {g(wc_n, 2)}'],
  [(0, f'(1) {pc(1 - cu/2*249.7/1000/8.000)}', 'عُدّ كل مول I₂ مقابل مول Cu²⁺، والصحيح مولان (S₂O₃²⁻ : Cu²⁺ = 1:1).'),
   (1, f'(2) {pc(1 - nacl)}', 'أُعطيت نسبة Na₂CO₃ لا نسبة الشائبة NaCl.'),
   (4, '(5) 10', 'افتُرضت الصودا Na₂CO₃·10H₂O مع أنها فقدت جزءًا من مائها؛ الحساب يعطي متوسطًا أقل.')],
  [f'(1) S₂O₃²⁻ = Cu²⁺ = {g(11.50*0.0985, 4)} mmol في 10 cm³ ⇒ {g(cu, 4)} mmol $\\times 249.7$ = {g(cu*0.2497, 4)} g ⇒ الشوائب {pc(imp)}؛ (2) Na₂CO₃ $= {g(9.95*0.101, 4)}/2 \\times 20 = {g(nc, 4)}$ mmol = {g(nc*0.106, 4)} g ⇒ NaCl {pc(nacl)}.',
   f'(3) $2Ce^{{4+}} + C_2O_4^{{2-}} → 2Ce^{{3+}} + 2CO_2$: أكسالات {g(ws, 4)} mmol ⇒ $M = {g(Ms, 4)}$ ⇒ $({g(Ms, 4)} - 134)/18 = {g(ws_n, 2)}$؛ (4) $M = {g(Mb, 4)}$ ⇒ {g(wb_n, 2)} (أي (COOH)₂·2H₂O).',
   f'(5) Na₂CO₃ {g(wc, 3)} mmol ⇒ $M = {g(Mc, 4)}$ ⇒ $x = {g(wc_n, 2)}$ (متوسط، لأن البلورات فقدت جزءًا من مائها).'],
  kind='استنتاج'))
# 504–505
iod = 18.80*0.5000/6*4; MI = 1000/(iod/2); Mm = MI - 2*126.9
ac = 12.00*0.100/2*10; Ma = 696.0/ac
car = 9.87*0.100/2*20; yK = (1250 - 106*car)/(138.2 - 106); yN = car - yK
ox5 = 15.00*0.0200*5/2*10; bN = (750 - 90.04*ox5)/(134.0 - 90.04); aH = ox5 - bN
assert abs(Mm - 65.4) < 1 and abs(Ma - 116) < 1
L.append(MQ('504–505',
  ('(1) من 1.000 g من يوديد فلز ثنائي حُضّر 100.0 cm³؛ مُرّر Cl₂ في 25.00 cm³ منه فأكسد اليوديد إلى IO₃⁻، وبعد طرد الكلور الزائد أُضيف KI بزيادة، وعويرت I₂ الناتج بـ 18.80 cm³ من Na₂S₂O₃ تركيزه 0.5000 mol/dm³. (2) من 696.0 mg من حمض كربوكسيلي ثنائي البروتون حُضّر 100.0 cm³، وعادل 10.00 cm³ منه 12.00 cm³ من NaOH تركيزه 0.100 mol/dm³. (3) من 1.2500 g من خليط K₂CO₃ وNa₂CO₃ حُضّر 200 cm³، وعويرت 10.00 cm³ بـ 9.87 cm³ من HCl تركيزه 0.100 mol/dm³. (4) من 750.0 mg من خليط حمض الأكساليك وأكسالات الصوديوم حُضّر 100.0 cm³، وعويرت 10.00 cm³ (بعد التحميض) بـ 15.00 cm³ من KMnO₄ تركيزه 0.0200 mol/dm³.',
   '(1) From 1.000 g iodide of a divalent metal 100.0 cm³ is made; Cl₂ is led into 25.00 cm³, oxidising iodide to IO₃⁻; after removing excess chlorine, excess KI is added and the I₂ formed is titrated with 18.80 cm³ 0.5000 mol/dm³ Na₂S₂O₃. (2) From 696.0 mg of a diprotic carboxylic acid 100.0 cm³ is made; 10.00 cm³ is neutralised by 12.00 cm³ 0.100 mol/dm³ NaOH. (3) From 1.2500 g K₂CO₃–Na₂CO₃ mixture 200 cm³ is made; 10.00 cm³ is titrated with 9.87 cm³ 0.100 mol/dm³ HCl. (4) From 750.0 mg oxalic acid–sodium oxalate mixture 100.0 cm³ is made; 10.00 cm³ (acidified) is titrated with 15.00 cm³ 0.0200 mol/dm³ KMnO₄.'),
  ('ما الفلز في (1)، والصيغة الأولية للحمض في (2)، والنسبة الكتلية لـ Na₂CO₃ في (3)، والنسبة الكتلية لحمض الأكساليك في (4)؟', 'Which metal in (1), what empirical formula in (2), what w/w% Na₂CO₃ in (3), and what w/w% oxalic acid in (4)?'),
  ['(1) Zn', '(2) CHO (C₄H₄O₄)', f'(3) {pc(yN*0.106/1.25)}', f'(4) {pc(aH*90.04/750)}'],
  [(0, '(1) Sr', f'مع Sr يكون SrI₂ = 341.4، فتحتاج 25.00 cm³ إلى {g(1000/341.4*2*6/4/0.5, 4)} cm³ من الثيوكبريتات لا 18.80 cm³.'),
   (2, f'(3) {pc(yK*0.1382/1.25)}', 'أُعطيت نسبة K₂CO₃ لا Na₂CO₃.'),
   (3, f'(4) {pc(bN*134/750)}', 'أُعطيت نسبة أكسالات الصوديوم.')],
  [f'(1) $I^- + 3Cl_2 + 3H_2O → IO_3^- + 6Cl^- + 6H^+$، $IO_3^- + 5I^- + 6H^+ → 3I_2 + 3H_2O$ ⇒ لكل I⁻ ستة S₂O₃²⁻: I⁻ ${g(18.80*0.5/6, 4)}$ mmol في 25 cm³ ⇒ MI₂ {g(iod/2, 4)} mmol ⇒ $M = {g(MI, 4)}$ ⇒ الفلز {g(Mm, 3)} ⇒ Zn.',
   f'(2) الحمض 0.600 mmol في 10 cm³ ⇒ 6.00 mmol ⇒ $M = {g(Ma, 3)}$ ⇒ C₄H₄O₄ (حمض المالئيك/الفوماريك)، والصيغة الأولية CHO؛ (3) الكربونات {g(car, 4)} mmol: $138.2x + 106.0y = 1250$ mg ⇒ Na₂CO₃ {g(yN, 4)} mmol.',
   f'(4) MnO₄⁻ 0.300 mmol ⇒ أكسالات 0.750 mmol ⇒ 7.50 mmol كليًّا: $90.04a + 134.0b = 750$ ⇒ $a = {g(aH, 4)}$ mmol حمض (النسبة المولية {pc(aH/ox5)}).'],
  kind='استنتاج'))
# 506–508
ph = 11.54*0.400*94.11/1000; wph = ph/(5*1.05); sph = wph/(1 - wph)*100
cu7 = 12.74*0.200/20.0; w7 = cu7*159.6/1019; mt = 500*1.073; xh = (0.07*mt - w7*mt)/(159.6/249.7 - w7)
br = 20.80*0.100*100; vb = br*78.11/1000/0.874
L.append(MQ('506–508',
  ('(1) كثافة محلول الفينول المشبع عند 20 °C 1.05 g/cm³، وعادل 5.00 cm³ منه 11.54 cm³ من NaOH تركيزه 0.400 mol/dm³. (2) أُضيف KI إلى 20.0 cm³ من محلول CuSO₄ (الكثافة 1.019 g/cm³)، وعويرت I₂ بـ 12.74 cm³ من Na₂S₂O₃ تركيزه 0.200 mol/dm³؛ ويراد تحضير 500 cm³ من محلول 7.00% (الكثافة 1.073 g/cm³) بإذابة CuSO₄·5H₂O فيه. (3) تفاعل البنزين مع البروم (مشتق أحادي فقط)، وامتُصّ HBr في الماء وحُضّر 1000 cm³، وعادل 10.00 cm³ منه 20.80 cm³ من NaOH 0.100 mol/dm³.',
   '(1) Saturated phenol solution at 20 °C has density 1.05 g/cm³; 5.00 cm³ is neutralised by 11.54 cm³ 0.400 mol/dm³ NaOH. (2) KI is added to 20.0 cm³ CuSO₄ solution (density 1.019 g/cm³) and the I₂ is titrated with 12.74 cm³ 0.200 mol/dm³ Na₂S₂O₃; 500 cm³ of 7.00% solution (density 1.073 g/cm³) is to be made by dissolving CuSO₄·5H₂O in it. (3) Benzene reacts with bromine (monobromo derivative only); the HBr is absorbed in water to 1000 cm³ and 10.00 cm³ is neutralised by 20.80 cm³ 0.100 mol/dm³ NaOH.'),
  ('ما ذوبانية الفينول (g/100 g ماء)، وكتلة البلورات في (2)، وحجم البنزين المتفاعل (الكثافة 0.874 g/cm³)؟', 'What is the solubility of phenol (g/100 g water), the mass of crystals in (2), and the volume of benzene reacted (density 0.874 g/cm³)?'),
  [f'(1) {g(sph)} g', f'(2) {g(xh)} g', f'(3) {g(vb, 4)} cm³'],
  [(0, f'(1) {g(wph*100)} g', 'أُعطيت النسبة الكتلية لا الذوبانية لكل 100 g ماء.'),
   (1, f'(2) {g(0.07*mt/(159.6/249.7))} g', 'حُسبت البلورات كأنها تُذاب في الماء النقي، مع أن المحلول يحتوي CuSO₄.'),
   (2, f'(3) {g(vb/100, 3)} cm³', 'نُسي أن المعايَر 10.00 cm³ من 1000 cm³.')],
  [f'(1) الفينول ${g(11.54*0.4, 4)}$ mmol = {g(ph, 4)} g في $5.00 \\times 1.05 = 5.25$ g ⇒ {pc(wph)} ⇒ {g(sph)} g/100 g ماء.',
   f'(2) Cu²⁺ = S₂O₃²⁻ ⇒ {M(cu7)} ⇒ {pc(w7)}. المطلوب {g(mt, 4)} g فيها {g(0.07*mt, 4)} g CuSO₄: $\\dfrac{{{g(w7)}(m - x) + 0.639x}}{{m}} = 0.0700$ ⇒ $x = {g(xh)}$ g.',
   f'(3) HBr {g(br, 4)} mmol = البنزين ⇒ {g(br*78.11/1000, 4)} g ⇒ /0.874 = {g(vb, 4)} cm³.'],
  kind='حساب'))
# 510–511
oxa = 15.71*0.0960/2*10; mo = 12.40*0.0218*5/2*20; kox = mo - oxa
mA = oxa*126.07/1000; mK = kox*184.2/1000; mS = 2.5 - mA - mK
h2 = 20.3*0.0500*5/2; ch = h2/10*10; gh = ch*34.01; kc = h2/3/17.1
nO2 = 101000*0.000500/(8.314*298.15); vh = 2*nO2/ch*1000
L.append(MQ('510–511',
  ('(1) 2.5000 g من خليط (COOH)₂·2H₂O وK₂C₂O₄·H₂O وK₂SO₄ اللامائي حُضّر منه 100.0 cm³؛ عادل 10.00 cm³ منه 15.71 cm³ من NaOH تركيزه 0.0960 mol/dm³، وعويرت 5.00 cm³ (محمّض) بـ 12.40 cm³ من KMnO₄ تركيزه 0.0218 mol/dm³. (2) من 25 cm³ من محلول H₂O₂ حُضّر 250 cm³؛ عويرت 10.0 cm³ منه بـ 20.3 cm³ من KMnO₄ تركيزه 0.0500 mol/dm³، و10.0 cm³ آخر بـ 17.1 cm³ من K₂Cr₂O₇.',
   '(1) 2.5000 g of a (COOH)₂·2H₂O / K₂C₂O₄·H₂O / anhydrous K₂SO₄ mixture is made into 100.0 cm³; 10.00 cm³ is neutralised by 15.71 cm³ 0.0960 mol/dm³ NaOH, and 5.00 cm³ (acidified) is titrated with 12.40 cm³ 0.0218 mol/dm³ KMnO₄. (2) From 25 cm³ H₂O₂ solution 250 cm³ is made; 10.0 cm³ is titrated with 20.3 cm³ 0.0500 mol/dm³ KMnO₄ and another 10.0 cm³ with 17.1 cm³ K₂Cr₂O₇.'),
  ('ما النسب الكتلية في (1)، وتركيز H₂O₂ (g/dm³) ومولارية K₂Cr₂O₇ وحجم H₂O₂ الأصلي اللازم لملء دورق 500 cm³ بـ O₂ عند 25 °C و0.101 MPa في (2)؟', 'What is the composition in (1), and in (2) the H₂O₂ concentration (g/dm³), the K₂Cr₂O₇ molarity, and the volume of original H₂O₂ needed to fill a 500 cm³ flask with O₂ at 25 °C, 0.101 MPa?'),
  [f'(1) الحمض {pc(mA/2.5)}، أكسالات K {pc(mK/2.5)}، K₂SO₄ {pc(mS/2.5)}', f'(2) {g(gh)} g/dm³ · {M(kc)} · {g(vh)} cm³'],
  [(0, f'(1) الحمض {pc(oxa*90.04/1000/2.5)}، أكسالات K {pc(kox*166.2/1000/2.5)}، K₂SO₄ {pc(1 - (oxa*90.04 + kox*166.2)/2500)}', 'استُعملت الكتل المولية اللامائية فأُهمل ماء التبلور.'),
   (1, f'(2) {g(gh)} g/dm³ · {M(h2/17.1)} · {g(vh)} cm³', 'عُدّت نسبة Cr₂O₇²⁻ : H₂O₂ = 1:1 بدل 1:3.'),
   (1, f'(2) {g(gh)} g/dm³ · {M(kc)} · {g(nO2/ch*1000)} cm³', 'نُسي أن جزيئين من H₂O₂ يعطيان جزيء O₂ واحدًا.')],
  [f'(1) NaOH ⇒ الحمض {g(oxa/10, 4)} mmol في 10 cm³ ({g(oxa, 4)} mmol كليًّا = {g(mA, 4)} g)؛ KMnO₄ ⇒ الأكسالات الكلية {g(mo, 4)} mmol ⇒ أكسالات K {g(kox, 4)} mmol = {g(mK, 4)} g.',
   f'K₂SO₄ $= 2.5000 - {g(mA, 4)} - {g(mK, 4)} = {g(mS, 3)}$ g.',
   f'(2) $2MnO_4^- + 5H_2O_2 + 6H^+$: H₂O₂ {g(h2, 4)} mmol في 10 cm³ ⇒ الأصلي {M(ch, 4)} = {g(gh)} g/dm³؛ $Cr_2O_7^{{2-}} + 3H_2O_2 + 8H^+$ ⇒ {M(kc)}؛ O₂ $= pV/RT = {g(nO2)}$ mol ⇒ H₂O₂ ضعفه ⇒ {g(vh)} cm³.'],
  kind='حساب'))
# 512–514
b2 = (100 - 86.94*1.25)/(214.0 - 3*86.94); a2 = 1.25 - 3*b2
pb3 = 11.22*0.100/3; per = 100/pb3
cr4 = 30.00*0.0500/3*100; mC = 3.00 - cr4*52.0/1000; nC = mC/12.01*1000
assert abs(per - 1337/5) < 2 and abs(cr4/nC - 1.5) < 0.02, (per, cr4/nC)
L.append(MQ('512–514',
  ('(1) أُذيب 100.0 mg من خليط MnO₂ وKIO₃ في حمض، وبعد إضافة KI عويرت I₂ بـ 25.0 cm³ من Na₂S₂O₃ تركيزه 0.100 mol/dm³. (2) أُذيب 100.0 mg من فوسفات الرصاص القاعدية Pbₓ(PO₄)ᵧ(OH)₂، ورُسّب الرصاص كرومات، فحرّر الراسب يودًا من KI استهلك 11.22 cm³ من Na₂S₂O₃ 0.100 mol/dm³ (Pb = 207). (3) أُكسد الكروم في 3.00 g من كربيد CrₓCᵧ إلى كرومات وحُضّر 1.000 dm³، وحرّرت 10.00 cm³ منه يودًا استهلك 30.00 cm³ من Na₂S₂O₃ 0.0500 mol/dm³.',
   '(1) 100.0 mg MnO₂–KIO₃ mixture is dissolved in acid; after adding KI the I₂ is titrated with 25.0 cm³ 0.100 mol/dm³ Na₂S₂O₃. (2) 100.0 mg basic lead phosphate Pbₓ(PO₄)ᵧ(OH)₂ is dissolved and lead precipitated as chromate, which liberates iodine from KI consuming 11.22 cm³ 0.100 mol/dm³ Na₂S₂O₃ (Pb = 207). (3) The chromium in 3.00 g chromium carbide CrₓCᵧ is oxidised to chromate and made up to 1.000 dm³; 10.00 cm³ liberates iodine consuming 30.00 cm³ 0.0500 mol/dm³ Na₂S₂O₃.'),
  ('ما النسبة الكتلية لـ MnO₂ في (1)، وصيغة المركب في (2)، وصيغة الكربيد في (3)؟', 'What is the w/w% MnO₂ in (1), the formula in (2) and the carbide formula in (3)?'),
  [f'(1) {pc(a2*86.94/100)}', '(2) Pb₅(PO₄)₃OH', '(3) Cr₃C₂'],
  [(0, f'(1) {pc(1 - a2*86.94/100)}', 'أُعطيت نسبة KIO₃.'),
   (1, '(2) Pb₃(PO₄)₂', f'كتلة Pb₃(PO₄)₂ لكل ذرة رصاص {g(811/3, 4)} لا {g(per, 4)} المحسوبة.'),
   (2, '(3) Cr₂₃C₆', f'بهذه الصيغة يكون Cr في 3.00 g {g(3*23*52/(23*52 + 72)/52*1000, 3)} mmol لا {g(cr4, 3)} mmol.')],
  [f'(1) MnO₂ → I₂ (2 S₂O₃²⁻)، IO₃⁻ → 3I₂ (6 S₂O₃²⁻): $2a + 6b = 2.50$ mmol و$86.94a + 214.0b = 100.0$ mg ⇒ $a = {g(a2)}$ mmol ⇒ {pc(a2*86.94/100)} (النسبة المولية {pc(a2/(a2 + b2))}).',
   f'(2) كل Pb ⇒ PbCrO₄ ⇒ 1.5 I₂ ⇒ 3 S₂O₃²⁻: Pb {g(pb3, 4)} mmol ⇒ كتلة لكل ذرة رصاص {g(per, 4)}؛ Pb₅(PO₄)₃OH: $1337/5 = 267.4$ ✓.',
   f'(3) CrO₄²⁻ = S₂O₃²⁻/3 = 0.500 mmol في 10 cm³ ⇒ Cr {g(cr4, 3)} mmol = {g(cr4*0.052, 3)} g ⇒ C {g(mC, 3)} g = {g(nC, 3)} mmol ⇒ Cr : C = 3 : 2.'],
  kind='استنتاج'))
write('../questions/6-5.json', 'التحليل الحجمي: المعايرة', L)
