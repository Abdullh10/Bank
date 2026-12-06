# الجزء 6، الدروس 6–8: المعايرة الخلفية (515–523) واختبر نفسك XII وXIII بأسلوب السؤال المطوَّر
from qlib import *
g = sig
VS = 24.5
M = lambda x, n=3: f'{g(x, n)} mol/dm³'

def pc(x):
    assert 0 < x < 1, x
    return f'{g(x*100)}%'

# ================= 6-6 =================
L = []
# 515
nh = (20.00*0.1120 - 9.46*0.0988)/10
amm = (2*100*0.2500 - 33.60*0.988)*53.49/1000
L.append(MQ('515',
  ('في المعايرة الخلفية يُضاف محلول قياسي بزيادة، ثم يُعاير ما زاد منه بمحلول قياسي آخر. (1) أُضيف 10.00 cm³ من محلول أمونيا إلى 20.00 cm³ من HCl تركيزه 0.1120 mol/dm³، وعويرت الزيادة بـ 9.46 cm³ من NaOH تركيزه 0.0988 mol/dm³. (2) سُخّن 1.00 g من خليط NaCl وNH₄Cl مع NaOH مركّز، وامتُصّ الغاز في 100 cm³ من H₂SO₄ تركيزه 0.2500 mol/dm³، وعادل الناتجَ 33.60 cm³ من NaOH تركيزه 0.988 mol/dm³.',
   'In a back-titration a standard solution is added in excess and the excess is titrated with another standard. (1) 10.00 cm³ ammonia solution is added to 20.00 cm³ 0.1120 mol/dm³ HCl; the excess is titrated with 9.46 cm³ 0.0988 mol/dm³ NaOH. (2) 1.00 g NaCl–NH₄Cl mixture is heated with concentrated NaOH; the gas is absorbed in 100 cm³ 0.2500 mol/dm³ H₂SO₄, and the result is neutralised by 33.60 cm³ 0.988 mol/dm³ NaOH.'),
  ('ما تركيز الأمونيا في (1)، ونسبة NH₄Cl في (2)؟', 'What is the ammonia concentration in (1), and the w/w% NH₄Cl in (2)?'),
  [f'(1) {M(nh, 4)}', f'(2) {pc(amm)}'],
  [(0, f'(1) {M(9.46*0.0988/10, 4)}', 'أُعطيت كمية الحمض الزائد لا المتفاعل مع الأمونيا.'),
   (0, f'(1) {M((20.00*0.1120 + 9.46*0.0988)/10, 4)}', 'جُمعت كميتا الحمض والقاعدة بدل طرحهما.'),
   (1, f'(2) {pc((100*0.25 - 33.60*0.988/2)*53.49/1000)}', 'عُدّ H₂SO₄ أحادي البروتون عند حساب الحمض الكلي.')],
  [f'(1) HCl الكلي 2.240 mmol، والزائد = NaOH = {g(9.46*0.0988, 4)} mmol ⇒ NH₃ $= {g(nh*10, 4)}$ mmol ⇒ {M(nh, 4)}.',
   f'(2) H⁺ الكلي $2 \\times 25.00 = 50.00$ mmol، والزائد {g(33.60*0.988, 4)} mmol ⇒ NH₃ {g(50 - 33.60*0.988, 4)} mmol.',
   f'NH₄Cl $\\times 53.49 = {g(amm, 4)}$ g ⇒ {pc(amm)}.'],
  kind='حساب', diff='متوسط'))
# 516
mn0 = 20.0*0.0198; oxl = 20.0*0.0500; back = 9.55*0.0198
mn_left = (oxl - back*2.5)/2.5; nit = (mn0 - mn_left)*2.5/10
br2 = 30.00*0.100*3; ex = 25.82*0.100/2; h2s = (br2 - ex)/4; Ms = 212.0/h2s; Mm = (Ms - 32.06)/2
assert abs(Mm - 39.1) < 1, Mm
L.append(MQ('516',
  ('(1) أُضيف 10.00 cm³ من محلول نتريت الصوديوم إلى 20.0 cm³ من KMnO₄ تركيزه 0.0198 mol/dm³ ثم حُمّض (2MnO₄⁻ + 5NO₂⁻ + 6H⁺ → 2Mn²⁺ + 5NO₃⁻ + 3H₂O)، ثم أُضيف 20.0 cm³ من حمض أكساليك 0.0500 mol/dm³، وعويرت زيادته بـ 9.55 cm³ من KMnO₄ 0.0198 mol/dm³. (2) حُمّض 212.0 mg من كبريتيد فلز قلوي فتصاعد H₂S، وأُكسد بالبروم الناتج من 30.00 cm³ من KBrO₃ تركيزه 0.100 mol/dm³ وKBr بزيادة (BrO₃⁻ + 5Br⁻ + 6H⁺ → 3Br₂)؛ أكسد البروم الزائد KI، وعويرت اليود بـ 25.82 cm³ من Na₂S₂O₃ 0.100 mol/dm³.',
   '(1) 10.00 cm³ sodium nitrite solution is added to 20.0 cm³ 0.0198 mol/dm³ KMnO₄ and acidified (2MnO₄⁻ + 5NO₂⁻ + 6H⁺ → 2Mn²⁺ + 5NO₃⁻ + 3H₂O); then 20.0 cm³ 0.0500 mol/dm³ oxalic acid is added and its excess titrated with 9.55 cm³ 0.0198 mol/dm³ KMnO₄. (2) 212.0 mg of an alkali-metal sulfide is acidified; the H₂S is oxidised by bromine from 30.00 cm³ 0.100 mol/dm³ KBrO₃ and excess KBr (BrO₃⁻ + 5Br⁻ + 6H⁺ → 3Br₂); the excess bromine oxidises KI and the iodine needs 25.82 cm³ 0.100 mol/dm³ Na₂S₂O₃.'),
  ('ما تركيز النتريت في (1)، وما الفلز القلوي في (2) (H₂S + 4Br₂ + 4H₂O → 8HBr + H₂SO₄)؟', 'What is the nitrite concentration in (1), and which alkali metal in (2) (H₂S + 4Br₂ + 4H₂O → 8HBr + H₂SO₄)?'),
  [f'(1) {M(nit)}', '(2) K (K₂S)'],
  [(0, f'(1) {M((mn0 - back)*2.5/10)}', 'طُرح KMnO₄ المعايِر الأخير مباشرة، متجاهلًا أن الأكساليك المضاف استهلك جزءًا من البرمنغنات المتبقية.'),
   (0, f'(1) {M((mn0 - mn_left)/2.5/10)}', 'عُكست النسبة: كل 2 MnO₄⁻ تؤكسد 5 NO₂⁻.'),
   (1, '(2) Na (Na₂S)', f'مع Na₂S (78.0) تكون الكمية {g(212/78.05, 3)} mmol لا {g(h2s, 3)} mmol.')],
  [f'(1) MnO₄⁻ المضاف {g(mn0, 4)} mmol؛ الأكساليك 1.000 mmol زاد منه $2.5 \\times {g(back, 4)} = {g(2.5*back, 4)}$ mmol ⇒ تفاعل {g(oxl - 2.5*back, 4)} mmol مع ${g(mn_left, 4)}$ mmol MnO₄⁻ متبقية.',
   f'النتريت $= 2.5 \\times ({g(mn0, 4)} - {g(mn_left, 4)}) = {g(nit*10, 4)}$ mmol ⇒ {M(nit)}.',
   f'(2) Br₂ الكلي 9.000 mmol والزائد $= {g(25.82*0.1, 4)}/2 = {g(ex, 4)}$ mmol ⇒ H₂S $= {g(br2 - ex, 4)}/4 = {g(h2s, 4)}$ mmol ⇒ $M(M_2S) = {g(Ms, 4)}$ ⇒ $M = {g(Mm, 3)}$ ⇒ K.'],
  kind='استنتاج'))
# 517
ex7 = 12.25*0.0978/2; ac = (25.00*0.0500 - ex7)/3; mac = ac*10*58.08
ex7b = 12.00*0.0999/2; hc = 50.00*0.0500 - ex7b; mhc = hc*10*30.03
L.append(MQ('517',
  ('(1) من 10.00 cm³ من خليط أسيتون وماء حُضّر 100 cm³؛ جُعلت 10.00 cm³ منه قلوية وأُضيف 25.00 cm³ من اليود 0.0500 mol/dm³ (تفاعل اليودوفورم: كل أسيتون يستهلك 3 I₂)، ثم حُمّض وعويرت اليود الزائد بـ 12.25 cm³ من Na₂S₂O₃ 0.0978 mol/dm³. (2) من 10.00 cm³ فورمالين حُضّر 100 cm³؛ عُومل 10.00 cm³ منه بـ 50.00 cm³ من اليود 0.0500 mol/dm³ في وسط قلوي (HCHO يستهلك I₂ واحدًا)، وعويرت الزائد بـ 12.00 cm³ من Na₂S₂O₃ 0.0999 mol/dm³.',
   '(1) From 10.00 cm³ acetone–water mixture 100 cm³ is made; 10.00 cm³ is made alkaline and 25.00 cm³ 0.0500 mol/dm³ iodine is added (iodoform reaction: each acetone uses 3 I₂); after acidifying, excess iodine needs 12.25 cm³ 0.0978 mol/dm³ Na₂S₂O₃. (2) From 10.00 cm³ formalin 100 cm³ is made; 10.00 cm³ is treated with 50.00 cm³ 0.0500 mol/dm³ iodine in alkali (HCHO uses one I₂) and the excess needs 12.00 cm³ 0.0999 mol/dm³ Na₂S₂O₃.'),
  ('ما كتلة الأسيتون في العينة (1)، وتركيز الفورمالين الأصلي وكتلة HCHO في العينة (2)؟', 'What mass of acetone is in sample (1), and what is the original formalin concentration and mass of HCHO in sample (2)?'),
  [f'(1) {g(mac)} mg', f'(2) {M(hc, 4)} · {g(mhc, 4)} mg'],
  [(0, f'(1) {g(ac*3*10*58.08)} mg', 'عُدّ كل أسيتون مستهلِكًا I₂ واحدًا.'),
   (0, f'(1) {g((25.00*0.0500 - 12.25*0.0978)/3*10*58.08)} mg', 'عُدّ كل S₂O₃²⁻ مقابل I₂ واحد، والصحيح مولان لكل I₂.'),
   (1, f'(2) {M(hc/10, 4)} · {g(mhc/10, 4)} mg', 'نُسي معامل التخفيف (10 cm³ من 100 cm³).')],
  [f'(1) I₂ المضاف 1.250 mmol والزائد $= {g(12.25*0.0978, 4)}/2 = {g(ex7, 4)}$ mmol ⇒ استُهلك {g(1.25 - ex7, 4)} mmol ⇒ أسيتون {g(ac, 4)} mmol في 10 cm³.',
   f'في 100 cm³ {g(ac*10, 4)} mmol $\\times 58.08 = {g(mac)}$ mg.',
   f'(2) I₂ 2.500 mmol والزائد {g(ex7b, 4)} mmol ⇒ HCHO {g(hc, 4)} mmol في 10 cm³ ⇒ المخفف {M(hc/10, 4)} والأصلي {M(hc, 4)}؛ الكتلة $\\times 10 \\times 30.03 = {g(mhc, 4)}$ mg.'],
  kind='حساب'))
# 518
e_tot = 25.00*0.0200*5; ox_used = 25.00*0.0500 - 6.50*0.0200*2.5; fa = (e_tot - 2*ox_used)/2; mfa = fa*10*46.03/1000
tot8 = (37.5*0.05 - 20*0.1/2)*200; b8 = (30.03*tot8 - 3450)/(3*30.03 - 58.08); a8 = tot8 - 3*b8
assert b8 > 0 and a8 > 0, (a8, b8)
L.append(MQ('518',
  ('(1) من 10.0380 g من محلول حمض الفورميك حُضّر 100.0 cm³؛ جُعل 10.00 cm³ منه قلويًا وأُضيف 25.00 cm³ من KMnO₄ 0.0200 mol/dm³ (يتكوّن MnO₂)، ثم حُمّض وأُضيف 25.00 cm³ من حمض أكساليك 0.0500 mol/dm³ يختزل MnO₂ والبرمنغنات الزائدة إلى Mn²⁺، وعويرت الأكساليك الزائد بـ 6.50 cm³ من KMnO₄ 0.0200 mol/dm³. (2) من 3.45 g من خليط أسيتون وفورمالدهيد حُضّر 200 cm³، وخُفّف 10.0 cm³ منه إلى 100.0 cm³؛ أُضيف إلى 10.00 cm³ من المخفف 37.50 cm³ من اليود 0.0500 mol/dm³ في وسط قلوي، وعويرت الزائد بـ 20.00 cm³ من Na₂S₂O₃ 0.100 mol/dm³.',
   '(1) From 10.0380 g formic acid solution 100.0 cm³ is made; 10.00 cm³ is made alkaline and 25.00 cm³ 0.0200 mol/dm³ KMnO₄ is added (MnO₂ forms); after acidifying, 25.00 cm³ 0.0500 mol/dm³ oxalic acid reduces MnO₂ and excess permanganate to Mn²⁺, and the excess oxalic acid needs 6.50 cm³ 0.0200 mol/dm³ KMnO₄. (2) From 3.45 g acetone–formaldehyde mixture 200 cm³ is made and 10.0 cm³ diluted to 100.0 cm³; 10.00 cm³ of this receives 37.50 cm³ 0.0500 mol/dm³ iodine in alkali, and the excess needs 20.00 cm³ 0.100 mol/dm³ Na₂S₂O₃.'),
  ('ما النسبة الكتلية لحمض الفورميك في (1)، والنسبة المولية للفورمالدهيد في (2)؟', 'What is the w/w% formic acid in (1), and the mole % formaldehyde in (2)?'),
  [f'(1) {pc(mfa/10.038)}', f'(2) {pc(a8/(a8 + b8))}'],
  [(0, f'(1) {pc(mfa/10.038*2)}', 'عُدّ HCOOH مانحًا لإلكترون واحد بدل إلكترونين.'),
   (1, f'(2) {pc(1 - a8/(a8 + b8))}', 'أُعطيت النسبة المولية للأسيتون.'),
   (1, f'(2) {pc(a8*30.03/3450)}', 'أُعطيت النسبة الكتلية للفورمالدهيد لا المولية.')],
  [f'(1) حساب الإلكترونات: KMnO₄ الكلي 0.500 mmol ينتهي Mn²⁺ ⇒ $5 \\times 0.500 = 2.50$ mmol e؛ الأكساليك المستهلك $1.250 - 2.5 \\times 0.130 = {g(ox_used, 4)}$ mmol ⇒ {g(2*ox_used, 4)} mmol e.',
   f'HCOOH (2 e) $= (2.50 - {g(2*ox_used, 4)})/2 = {g(fa, 4)}$ mmol في 10 cm³ ⇒ {g(mfa, 4)} g ⇒ {pc(mfa/10.038)}.',
   f'(2) I₂ المستهلك $1.875 - 1.000 = 0.875$ mmol في 1/200 من العينة ⇒ $a + 3b = {g(tot8, 4)}$ mmol و$30.03a + 58.08b = 3450$ mg ⇒ $a = {g(a8, 3)}$، $b = {g(b8, 3)}$ mmol.'],
  kind='حساب'))
# 519–520
h9 = 20.00*1.000 - 15.20*0.0987*5; c9 = h9/2; y9 = (799.0 - 100.09*c9)/(147.63 - 100.09); x9 = c9 - y9
h0 = 2*10.00*1.0075 - 18.50*0.1012*5; x0 = (922.5 - 100.12*h0)/(138.21 - 2*100.12); y0 = h0 - 2*x0
h0b = 20.00*2.00 - 10.89*0.101*25; x0b = (1640 - 84.01*h0b)/(286.14 - 2*84.01); y0b = h0b - 2*x0b
assert min(x9, y9, x0, y0, x0b, y0b) > 0
L.append(MQ('519–520',
  ('(1) أُذيب 0.7990 g من خليط كربونات فلزين قلويين ترابيين متجاورين في 20.00 cm³ من HCl تركيزه 1.000 mol/dm³، وحُضّر 100.0 cm³، وعادل 20.00 cm³ منه 15.20 cm³ من NaOH 0.0987 mol/dm³. (2) أُذيب 0.9225 g من خليط K₂CO₃ وKHCO₃ في 10.00 cm³ من H₂SO₄ تركيزه 1.0075 mol/dm³، وحُضّر 100.0 cm³، وعادل 20.00 cm³ منه 18.50 cm³ من NaOH 0.1012 mol/dm³. (3) أُذيب 1.64 g من خليط Na₂CO₃·10H₂O وNaHCO₃ في 20.00 cm³ من HCl 2.00 mol/dm³، وخُفّف إلى 250.0 cm³، وعادل 10.00 cm³ منه 10.89 cm³ من NaOH 0.101 mol/dm³.',
   '(1) 0.7990 g of a mixture of carbonates of two adjacent alkaline-earth metals is dissolved in 20.00 cm³ 1.000 mol/dm³ HCl, made up to 100.0 cm³, and 20.00 cm³ is neutralised by 15.20 cm³ 0.0987 mol/dm³ NaOH. (2) 0.9225 g K₂CO₃–KHCO₃ mixture is dissolved in 10.00 cm³ 1.0075 mol/dm³ H₂SO₄, made up to 100.0 cm³, and 20.00 cm³ needs 18.50 cm³ 0.1012 mol/dm³ NaOH. (3) 1.64 g Na₂CO₃·10H₂O–NaHCO₃ mixture is dissolved in 20.00 cm³ 2.00 mol/dm³ HCl, diluted to 250.0 cm³, and 10.00 cm³ needs 10.89 cm³ 0.101 mol/dm³ NaOH.'),
  ('ما الكربونتان والنسبة المولية لأولاهما في (1)، والنسبة الكتلية لـ K₂CO₃ في (2)، ولـ Na₂CO₃·10H₂O في (3)؟', 'Which two carbonates and the mole % of the first in (1), the w/w% K₂CO₃ in (2), and Na₂CO₃·10H₂O in (3)?'),
  [f'(1) CaCO₃ {pc(x9/c9)} + SrCO₃', f'(2) {pc(x0*138.21/922.5)}', f'(3) {pc(x0b*286.14/1640)}'],
  [(0, f'(1) MgCO₃ {pc(x9/c9)} + CaCO₃', f'الكتلة المولية المتوسطة {g(799/c9, 4)} تقع بين CaCO₃ وSrCO₃ لا بين MgCO₃ وCaCO₃.'),
   (1, f'(2) {pc(1 - x0*138.21/922.5)}', 'أُعطيت نسبة KHCO₃.'),
   (2, f'(3) {pc(x0b/(x0b + y0b))}', 'أُعطيت النسبة المولية لا الكتلية.')],
  [f'(1) HCl المتفاعل $20.00 - 5 \\times {g(15.20*0.0987, 4)} = {g(h9, 4)}$ mmol ⇒ كربونات {g(c9, 4)} mmol ⇒ متوسط $M = {g(799/c9, 4)}$ ⇒ CaCO₃ (100.1) وSrCO₃ (147.6): CaCO₃ {g(x9, 4)} mmol.',
   f'(2) H⁺ المتفاعل {g(h0, 4)} mmol: $2x + y = {g(h0, 4)}$، $138.21x + 100.12y = 922.5$ ⇒ $x = {g(x0, 4)}$ mmol K₂CO₃.',
   f'(3) H⁺ المتفاعل {g(h0b, 4)} mmol: $2x + y$، $286.14x + 84.01y = 1640$ ⇒ $x = {g(x0b, 4)}$ mmol = {g(x0b*0.28614, 4)} g.'],
  kind='استنتاج'))
# 521
mg1 = 35.3/VS; t1 = (40.00 - 19.40*0.1150*10)/2; cb = t1 - mg1; m1 = 1200 - mg1*84.31
ba1 = (m1 - 100.09*cb)/(197.34 - 100.09); ca1 = cb - ba1
mg3 = (1433.0 - 1345.0)/44.01; t3 = (20.00*2.024 - 10.40*0.0995*20)/2; cb3 = t3 - mg3; m3 = 1433.0 - mg3*84.31
ba3 = (m3 - 100.09*cb3)/(197.34 - 100.09); ca3 = cb3 - ba3
assert min(ba1, ca1, ba3, ca3) > 0
L.append(MQ('521',
  ('خليط من MgCO₃ وCaCO₃ وBaCO₃ يُسخَّن إلى 520 °C فيتفكك MgCO₃ وحده. (1) من 1.200 g تصاعد 35.3 cm³ من CO₂ (قياسية)، ثم عُومل الباقي بـ 20.00 cm³ من HCl تركيزه 2.000 mol/dm³ وخُفّف إلى 100 cm³، وعادل 10.00 cm³ منه 19.40 cm³ من NaOH 0.1150 mol/dm³. (2) نقصت كتلة 1.4330 g إلى 1.3450 g، ثم عُومل الباقي بـ 20.00 cm³ من HCl 2.024 mol/dm³ وخُفّف إلى 200.0 cm³، وعادل 10.00 cm³ منه 10.40 cm³ من NaOH 0.0995 mol/dm³.',
   'A MgCO₃–CaCO₃–BaCO₃ mixture is heated to 520 °C, where only MgCO₃ decomposes. (1) From 1.200 g, 35.3 cm³ CO₂ (standard) evolves; the residue is treated with 20.00 cm³ 2.000 mol/dm³ HCl and diluted to 100 cm³; 10.00 cm³ needs 19.40 cm³ 0.1150 mol/dm³ NaOH. (2) 1.4330 g loses mass to 1.3450 g; the residue is treated with 20.00 cm³ 2.024 mol/dm³ HCl and diluted to 200.0 cm³; 10.00 cm³ needs 10.40 cm³ 0.0995 mol/dm³ NaOH.'),
  ('ما النسبة الكتلية لـ BaCO₃ في كلٍّ من الخليطين؟', 'What is the w/w% BaCO₃ in each mixture?'),
  [f'(1) {pc(ba1*197.34/1200)}', f'(2) {pc(ba3*197.34/1433)}'],
  [(0, f'(1) {pc(ba1/(mg1 + cb))}', 'أُعطيت النسبة المولية لا الكتلية.'),
   (0, f'(1) {pc(ca1*100.09/1200)}', 'أُعطيت نسبة CaCO₃.'),
   (1, f'(2) {pc(((1433 - 100.09*t3)/(197.34 - 100.09))*197.34/1433)}', 'أُهمل MgO: عُدّت كل المولات المتفاعلة مع الحمض كربونات كالسيوم وباريوم.')],
  [f'(1) MgCO₃ $= 35.3/24.5 = {g(mg1, 4)}$ mmol؛ H⁺ المتفاعل $40.00 - 10 \\times {g(19.40*0.115, 4)} = {g(2*t1, 4)}$ mmol ⇒ المولات الكلية {g(t1, 4)} ⇒ Ca + Ba = {g(cb, 4)} mmol.',
   f'كتلتهما $1200 - {g(mg1*84.31, 4)} = {g(m1, 4)}$ mg ⇒ BaCO₃ {g(ba1, 4)} mmol.',
   f'(2) CO₂ $= 88.0/44.01 = {g(mg3, 4)}$ mmol MgCO₃؛ المولات الكلية {g(t3, 4)} ⇒ Ca + Ba = {g(cb3, 4)} mmol بكتلة {g(m3, 4)} mg ⇒ BaCO₃ {g(ba3, 4)} mmol.'],
  kind='حساب'))
# 522–523
cr2 = 25.00*0.100 - 6.81*0.0962/6*10; me = cr2*20*32.04; wme = me/1365.0; nme = (me/32.04)/((me/32.04) + (1365.0 - me)/18.02)
br5 = 20.00*0.0948*3 - 17.25*0.1000/2; phn = br5/3*5*94.11; imp = 1 - phn/800
naoh = (10.00*3.0025/25)/12.12; hex = 10.50*naoh*25; na2 = (25.00*3.0025 - hex)/2; mna = na2*106/1000; wna = mna/14.69; sna = wna/(1 - wna)*100
L.append(MQ('522–523',
  ('(1) من 1.3650 g من خليط ماء وميثانول حُضّر 200.0 cm³؛ سُخّن 10.00 cm³ منه مع 25.00 cm³ من K₂Cr₂O₇ تركيزه 0.100 mol/dm³ (CH₃OH + Cr₂O₇²⁻ + 8H⁺ → CO₂ + 2Cr³⁺ + 6H₂O)، وخُفّف إلى 100.0 cm³، وحرّر 10.0 cm³ منه يودًا استهلك 6.81 cm³ من Na₂S₂O₃ 0.0962 mol/dm³. (2) من 0.8000 g فينول تقني حُضّر 100.0 cm³، وعُومل 20.00 cm³ منه بالبروم من 20.00 cm³ KBrO₃ تركيزه 0.0948 mol/dm³ (وKBr بزيادة)، وحرّر البروم الزائد يودًا استهلك 17.25 cm³ من Na₂S₂O₃ 0.1000 mol/dm³ (يتكوّن 2,4,6-ثلاثي بروموفينول). (3) خُلط 14.69 g من محلول Na₂CO₃ مشبع عند 20 °C مع 25.00 cm³ من HCl تركيزه 3.0025 mol/dm³، وحُضّر 250.0 cm³، وعويرت 10.00 cm³ بـ 10.50 cm³ من NaOH تقريبي 0.1 mol/dm³؛ ولمعايرة NaOH خُفّف 10.00 cm³ من HCl نفسه إلى 250.0 cm³ واحتاج 10.00 cm³ منه 12.12 cm³.',
   '(1) From 1.3650 g water–methanol mixture 200.0 cm³ is made; 10.00 cm³ is heated with 25.00 cm³ 0.100 mol/dm³ K₂Cr₂O₇ (CH₃OH + Cr₂O₇²⁻ + 8H⁺ → CO₂ + 2Cr³⁺ + 6H₂O), diluted to 100.0 cm³, and 10.0 cm³ liberates iodine needing 6.81 cm³ 0.0962 mol/dm³ Na₂S₂O₃. (2) From 0.8000 g technical phenol 100.0 cm³ is made; 20.00 cm³ is treated with bromine from 20.00 cm³ 0.0948 mol/dm³ KBrO₃ (excess KBr) and the remaining bromine liberates iodine needing 17.25 cm³ 0.1000 mol/dm³ Na₂S₂O₃ (2,4,6-tribromophenol forms). (3) 14.69 g saturated Na₂CO₃ solution at 20 °C is mixed with 25.00 cm³ 3.0025 mol/dm³ HCl, made up to 250.0 cm³, and 10.00 cm³ needs 10.50 cm³ of ~0.1 mol/dm³ NaOH; to standardise the NaOH, 10.00 cm³ of the same HCl is diluted to 250.0 cm³ and 10.00 cm³ of it needs 12.12 cm³.'),
  ('ما النسبة الكتلية للميثانول في (1)، ونسبة الشوائب في (2)، وذوبانية Na₂CO₃ (g/100 g ماء) في (3)؟', 'What is the w/w% methanol in (1), the % impurity in (2), and the solubility of Na₂CO₃ (g/100 g water) in (3)?'),
  [f'(1) {pc(wme)}', f'(2) {pc(imp)}', f'(3) {g(sna)} g'],
  [(0, f'(1) {pc(nme)}', 'أُعطيت النسبة المولية لا الكتلية.'),
   (1, f'(2) {pc(1 - (20.00*0.0948*3 - 17.25*0.1)/3*5*94.11/800)}', 'عُدّ كل S₂O₃²⁻ مقابل Br₂ واحد، والصحيح نصف مول Br₂.'),
   (2, f'(3) {g(wna*100)} g', 'أُعطيت النسبة الكتلية للمحلول المشبع لا الذوبانية.')],
  [f'(1) Cr₂O₇²⁻ الزائد $= {g(6.81*0.0962, 4)}/6 \\times 10 = {g(6.81*0.0962/6*10, 4)}$ mmol ⇒ الميثانول {g(cr2, 4)} mmol في 10 cm³ ⇒ $\\times 20 \\times 32.04 = {g(me, 4)}$ mg ⇒ {pc(wme)}.',
   f'(2) Br₂ $= 3 \\times 1.896 = 5.688$ mmol، والزائد $1.725/2 = 0.8625$ ⇒ الفينول $= {g(br5, 4)}/3$ mmol في 20 cm³ ⇒ {g(phn, 4)} mg ⇒ الشوائب {pc(imp)}.',
   f'(3) NaOH $= 1.201/12.12 = {g(naoh, 4)}$ mol/dm³؛ HCl الزائد $25 \\times 10.50 \\times {g(naoh, 4)} = {g(hex, 4)}$ mmol ⇒ Na₂CO₃ {g(na2, 4)} mmol = {g(mna, 4)} g ⇒ {pc(wna)} ⇒ {g(sna)} g/100 g ماء.'],
  kind='حساب'))
# 523B
naoh2 = 1.0/10.14; hp = 30.00 - 18.26*naoh2*10; co3 = 98.0/VS; oh = hp - 2*co3; pb = (1550 - co3*60.01 - oh*17.01)/207
assert abs(pb - 6) < 0.15 and abs(oh - 4) < 0.15, (pb, oh)
L.append(MQ('523',
  ('لتعيين صيغة كربونات الرصاص القاعدية Pbₓ(CO₃)ᵧ(OH)₂، عُومل 1.55 g منها بـ 15.00 cm³ من H₂SO₄ تركيزه 1.000 mol/dm³ فتصاعد 98.0 cm³ من CO₂ (قياسية). بعد فصل الراسب خُفّف المحلول إلى 100.0 cm³، وعويرت 10.00 cm³ منه بـ 18.26 cm³ من NaOH تقريبي 0.1 mol/dm³. ولمعايرة NaOH حُضّر 100.0 cm³ من 5.00 cm³ H₂SO₄ تركيزه 1.0000 mol/dm³، واحتاج 10.00 cm³ منه 10.14 cm³ (Pb = 207).',
   'To find the formula of basic lead carbonate Pbₓ(CO₃)ᵧ(OH)₂, 1.55 g is treated with 15.00 cm³ 1.000 mol/dm³ H₂SO₄ and 98.0 cm³ CO₂ (standard) evolves. After removing the precipitate the solution is diluted to 100.0 cm³ and 10.00 cm³ is titrated with 18.26 cm³ of ~0.1 mol/dm³ NaOH. To standardise the NaOH, 100.0 cm³ is made from 5.00 cm³ 1.0000 mol/dm³ H₂SO₄, and 10.00 cm³ needs 10.14 cm³ (Pb = 207).'),
  ('ما صيغة كربونات الرصاص القاعدية؟', 'What is the formula of the basic lead(II) carbonate?'),
  ['Pb₃(CO₃)₂(OH)₂'],
  [(0, 'Pb₂CO₃(OH)₂', f'تعطي هذه الصيغة نسبة CO₃ : OH = 1 : 2، والحساب يعطي {g(co3, 3)} : {g(oh, 3)} = 1 : 1.'),
   (0, 'PbCO₃', 'تصاعد CO₂ وحده لا يفسر استهلاك الحمض الإضافي (أيونات OH⁻).'),
   (0, 'Pb₅(CO₃)₃(OH)₄', f'تعطي هذه الصيغة Pb : CO₃ = 5 : 3، والحساب يعطي {g(pb, 3)} : {g(co3, 3)} = 3 : 2.')],
  [f'NaOH: 10.00 cm³ فيها 0.500 mmol H₂SO₄ = 1.000 mmol H⁺ ⇒ $c = 1.000/10.14 = {g(naoh2, 4)}$ mol/dm³.',
   f'H⁺ الكلي 30.00 mmol، والزائد $10 \\times 18.26 \\times {g(naoh2, 4)} = {g(30 - hp, 4)}$ ⇒ المستهلك {g(hp, 4)} mmol؛ CO₃²⁻ $= 98.0/24.5 = {g(co3, 3)}$ mmol يستهلك {g(2*co3, 3)} ⇒ OH⁻ {g(oh, 3)} mmol.',
   f'Pb $= (1550 - {g(co3*60.01, 4)} - {g(oh*17.01, 3)})/207 = {g(pb, 3)}$ mmol ⇒ Pb : CO₃ : OH = 3 : 2 : 2 (والشحنة: $6 = 4 + 2$ ✓).'],
  kind='استنتاج'))
write('../questions/6-6.json', 'المعايرة الخلفية', L)

# ================= 6-7: اختبر نفسك XII =================
L = []
w50 = 33.3/133.3; ba = (w50 - 0.10)/(1 - w50); w0 = 14.3/114.3; fc = 159.6/249.7
crx = (w50*100 - w0*100)/(fc - w0); rq = (100 - crx)/crx
L.append(MQ('CY XII-2',
  ('يُخلط محلول CuSO₄ تركيزه 10% مع CuSO₄ اللامائي لتكوين محلول مشبع عند 50 °C (100 g ماء تذيب 33.3 g)، ثم يُبرَّد إلى 0 °C (14.3 g/100 g ماء) فتتكوّن بلورات CuSO₄·5H₂O.',
   '10% CuSO₄ solution is mixed with anhydrous CuSO₄ to give a saturated solution at 50 °C (100 g water dissolves 33.3 g), then cooled to 0 °C (14.3 g/100 g water), forming CuSO₄·5H₂O crystals.'),
  ('ما نسبة كتلة المحلول 10% إلى الملح اللامائي، ونسبة كتلة السائل إلى الصلب بعد التبريد؟', 'What is the mass ratio of 10% solution to anhydrous salt, and the liquid : solid mass ratio after cooling?'),
  [f'{g(1/ba)} : 1', f'سائل : صلب = {g(rq)} : 1'],
  [(0, f'{g((1 - 0.333)/(0.333 - 0.10))} : 1', 'عُدّت الذوبانية 33.3 g/100 g ماء نسبة كتلية 33.3%.'),
   (1, f'سائل : صلب = {g((100 - (w50*100 - w0*100))/(w50*100 - w0*100))} : 1', 'عُدّ الراسب CuSO₄ لامائيًا.'),
   (1, f'سائل : صلب = {g(crx/(100 - crx))} : 1', 'عُكست النسبة (صلب : سائل).')],
  [f'$w_{{50}} = 33.3/133.3 = {g(w50)}$: $\\dfrac{{0.10a + b}}{{a + b}} = {g(w50)}$ ⇒ $a/b = {g(1/ba)}$.',
   f'من 100 g محلول ({g(w50*100, 4)} g ملح)، و$w_0 = {g(w0)}$ ⇒ البلورات $\\dfrac{{{g(w50*100, 4)} - {g(w0*100, 4)}}}{{{g(fc)} - {g(w0)}}} = {g(crx)}$ g.',
   f'السائل {g(100 - crx, 4)} g ⇒ النسبة {g(rq)} : 1.'],
  kind='حساب'))
s4 = 8.79*0.095/2*50; b4 = (2000 - 98.08*s4)/(80.06 - 98.08); a4 = s4 - b4
co2 = 857.5/VS; tot5 = (200.0 - 24.00*0.100*50)/2; cao = tot5 - co2; rest = 3446.0 - cao*56.08
mgc = (100.09*co2 - rest)/(100.09 - 84.31); cac = co2 - mgc
assert min(b4, a4, mgc, cac, cao) > 0
L.append(MQ('CY XII-4–5',
  ('(1) من 2.00 g أوليوم حُضّر 500 cm³، وعادل 10.00 cm³ منه 8.79 cm³ من NaOH 0.095 mol/dm³. (2) أُذيب 3.4460 g من خليط CaO وCaCO₃ وMgCO₃ في 100 cm³ من HCl تركيزه 2.0000 mol/dm³ فتصاعد 857.5 cm³ من CO₂ (قياسية)، وخُفّف المحلول (بعد طرد CO₂) إلى 500 cm³، وعادل 10.00 cm³ منه 24.00 cm³ من NaOH 0.100 mol/dm³ (Mg = 24.3، Ca = 40.0).',
   '(1) From 2.00 g oleum 500 cm³ is made; 10.00 cm³ is neutralised by 8.79 cm³ 0.095 mol/dm³ NaOH. (2) 3.4460 g CaO–CaCO₃–MgCO₃ mixture is dissolved in 100 cm³ 2.0000 mol/dm³ HCl; 857.5 cm³ CO₂ (standard) evolves; the solution (after removing CO₂) is diluted to 500 cm³ and 10.00 cm³ is neutralised by 24.00 cm³ 0.100 mol/dm³ NaOH (Mg = 24.3, Ca = 40.0).'),
  ('ما نسبة SO₃ في الأوليوم، والنسبة الكتلية لـ MgCO₃ في الخليط؟', 'What is the w/w% SO₃ in the oleum, and the w/w% MgCO₃ in the mixture?'),
  [f'(1) {pc(b4*80.06/2000)}', f'(2) {pc(mgc*84.31/3446)}'],
  [(0, f'(1) {pc(1 - b4*80.06/2000)}', 'أُعطيت نسبة H₂SO₄.'),
   (1, f'(2) {pc(cac*100.09/3446)}', 'أُعطيت نسبة CaCO₃.'),
   (1, f'(2) {pc(mgc/(tot5))}', 'أُعطيت النسبة المولية لا الكتلية.')],
  [f'(1) H₂SO₄ المكافئ $= {g(8.79*0.095, 4)}/2 \\times 50 = {g(s4, 4)}$ mmol: $a + b = {g(s4, 4)}$، $98.08a + 80.06b = 2000$ ⇒ SO₃ {g(b4, 4)} mmol = {g(b4*80.06, 4)} mg.',
   f'(2) CO₂ = 35.00 mmol = CaCO₃ + MgCO₃؛ HCl المتفاعل $200.0 - 50 \\times 2.400 = 80.00$ mmol ⇒ الفلزات 40.00 mmol ⇒ CaO 5.00 mmol.',
   f'$100.09y + 84.31z = {g(rest, 5)}$ mg، $y + z = 35.00$ ⇒ MgCO₃ {g(mgc, 4)} mmol.'],
  kind='حساب'))
write('../questions/6-7.json', 'اختبر نفسك XII', L)

# ================= 6-8: اختبر نفسك XIII =================
L = []
vh = 1/VS*10/0.103
nna = 52/(40 - 22*0.52); mna = nna*23
cr = (45.4 - (100 - 47.9)*0.317); fa = cr/47.9; Mh = 82.03/fa; nh = (Mh - 82.03)/18.02
assert abs(nh - 3) < 0.1, nh
L.append(MQ('CY XIII-1–3',
  ('(1) امتُصّ 1 dm³ من غاز HCl (قياسية) في 1 dm³ من الماء المقطّر (يُهمل تغيّر الحجم). (2) تركيز محلول NaOH المشبع عند 20 °C 52.0%. (3) محلول أسيتات الصوديوم المشبع 45.4% عند 50 °C و31.7% عند 20 °C؛ بتبريد كمية منه من 50 إلى 20 °C تترسب بلورات متهدرتة وتنقص كتلة المحلول بنسبة 47.9%.',
   '(1) 1 dm³ HCl gas (standard) is absorbed in 1 dm³ distilled water (volume change neglected). (2) Saturated NaOH solution at 20 °C is 52.0%. (3) Saturated sodium acetate solution is 45.4% at 50 °C and 31.7% at 20 °C; on cooling from 50 to 20 °C a hydrate precipitates and the solution mass decreases by 47.9%.'),
  ('ما حجم NaOH تركيزه 0.103 mol/dm³ الذي يعادل 10.00 cm³ من حمض (1)، وكتلة الصوديوم التي تذوب في 100 g ماء دون ترسب NaOH، وصيغة البلورة في (3)؟', 'What volume of 0.103 mol/dm³ NaOH neutralises 10.00 cm³ of acid (1), what mass of sodium dissolves in 100 g water without NaOH precipitating, and what is the hydrate formula in (3)?'),
  [f'(1) {g(vh)} cm³', f'(2) {g(mna)} g', '(3) CH₃COONa·3H₂O'],
  [(1, f'(2) {g(52/(40 - 23*0.52)*23)} g', 'لم تُطرح كتلة H₂ المتصاعد من كتلة المحلول.'),
   (1, f'(2) {g(52/48*100/40*23)} g', 'عُدّ الماء 100 g ثابتًا، ونُسي الماء المستهلك في التفاعل والهيدروجين المتصاعد.'),
   (2, '(3) CH₃COONa·2H₂O', f'بجزيئي ماء تكون نسبة الملح في البلورة {pc(82.03/118.07)} لا {pc(fa)} المحسوبة.')],
  [f'(1) HCl $1/24.5 = {g(1/VS, 4)}$ mol في 1 dm³ ⇒ 10 cm³ فيها {g(10/VS, 4)} mmol ⇒ {g(vh)} cm³.',
   f'(2) $2Na + 2H_2O → 2NaOH + H_2$: من $n$ mol Na: NaOH $40n$، والمحلول $100 + 23n - n$ ⇒ $\\dfrac{{40n}}{{100 + 22n}} = 0.520$ ⇒ $n = {g(nna)}$ ⇒ {g(mna)} g.',
   f'(3) من 100 g: تترسب 47.9 g، والباقي 52.1 g فيه {g(52.1*0.317, 4)} g ⇒ الملح في البلورات {g(cr, 4)} g ⇒ $f = {g(fa)}$ ⇒ $M = {g(Mh, 4)}$ ⇒ {g(nh)} ≈ 3 H₂O.'],
  kind='حساب'))
ox = 9.63*0.020*2.5*25; Mo = 2000/ox; Mm = (Mo - 88.02)/2
hcl = 118.5*0.37/36.5; nac = hcl/2; mt = 118.5 + nac*105.99 - nac*44.01; ms = 115.8; ppt = mt - ms; nacl = hcl*58.5 - ppt; solub = nacl/(ms - nacl)*100
assert abs(Mm - 39.1) < 1, Mm
L.append(MQ('CY XIII-4–5',
  ('(1) من 2.00 g من أكسالات لامائية لفلز قلوي حُضّر 250 cm³، وعويرت 10.0 cm³ منه (محمّض) بـ 9.63 cm³ من KMnO₄ 0.020 mol/dm³. (2) أُذيبت كمية مكافئة من Na₂CO₃ اللامائي في 100 cm³ من HCl تركيزه 37% (الكثافة 1.185 g/cm³)؛ خرج CO₂ كله وترسب جزء من NaCl، وبقي 100 cm³ من المحلول كثافته 1.158 g/cm³ (Cl = 35.5).',
   '(1) From 2.00 g anhydrous oxalate of an alkali metal 250 cm³ is made; 10.0 cm³ (acidified) needs 9.63 cm³ 0.020 mol/dm³ KMnO₄. (2) A stoichiometric amount of anhydrous Na₂CO₃ is dissolved in 100 cm³ 37% HCl (density 1.185 g/cm³); all the CO₂ leaves and part of the NaCl precipitates, leaving 100 cm³ solution of density 1.158 g/cm³ (Cl = 35.5).'),
  ('ما الفلز في (1)، وكتلة NaCl المترسب وذوبانيته (g/100 g ماء) في (2)؟', 'Which metal in (1), and what mass of NaCl precipitates and what is its solubility (g/100 g water) in (2)?'),
  ['(1) K', f'(2) {g(ppt)} g · {g(solub)} g'],
  [(0, '(1) Na', f'مع Na₂C₂O₄ (134) تكون الكمية في 2.00 g {g(2000/134, 3)} mmol لا {g(ox, 3)} mmol.'),
   (1, f'(2) {g(ppt + nac*44.01)} g · {g((hcl*58.5 - ppt - nac*44.01)/(ms - hcl*58.5 + ppt + nac*44.01)*100)} g', 'لم تُطرح كتلة CO₂ المتصاعد.'),
   (1, f'(2) {g(ppt)} g · {g(nacl/ms*100)} g', 'أُعطيت النسبة الكتلية بدل الذوبانية.')],
  [f'(1) $2MnO_4^- + 5C_2O_4^{{2-}} + 16H^+$: الأكسالات $= 2.5 \\times {g(9.63*0.02, 4)} \\times 25 = {g(ox, 4)}$ mmol ⇒ $M = {g(Mo, 4)}$ ⇒ $2M = {g(Mo - 88.02, 4)}$ ⇒ K.',
   f'(2) HCl $= 118.5 \\times 0.37/36.5 = {g(hcl, 4)}$ mol ⇒ Na₂CO₃ {g(nac, 4)} mol، وCO₂ {g(nac*44.01, 4)} g ⇒ الكتلة $118.5 + {g(nac*105.99, 4)} - {g(nac*44.01, 4)} = {g(mt, 4)}$ g.',
   f'المحلول المتبقي 115.8 g ⇒ ترسب {g(ppt)} g؛ NaCl الكلي {g(hcl*58.5, 4)} g ويبقى ذائبًا {g(nacl, 4)} g في {g(ms - nacl, 4)} g ماء ⇒ {g(solub)} g/100 g ماء.'],
  kind='حساب', note='(تكييف: في المرجع «أكسيد فلز قلوي»، والمعادلة المعطاة للأكسالات؛ فاعتُمدت الأكسالات.)'))
write('../questions/6-8.json', 'اختبر نفسك XIII', L)
