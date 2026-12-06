# الجزء 4، الدرس 7: مسائل المركّبات غير العضوية — تعيين الفلز المجهول (411–416) بأسلوب السؤال المطوَّر
from qlib import *
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
VS, VN = 24.5, 22.41

# ---- 411 + 413 ----
mA = 1.00/(0.6125/VS); mB = 2.50/(2*3.113/VN/3); mC = 1.00/(2*1.361/VS/3); mD = 1.00/(0.1424/VS)
L.append(XQ('411, 413',
  ('(1) 1.00 g من فلز ثنائي التكافؤ يطلق 612.5 cm³ من H₂ (قياسية) مع حمض الهيدروكلوريك. (2) 2.50 g من فلز ثلاثي التكافؤ يطلق 3.113 dm³ من H₂ (عادية) مع الأحماض. (3) 1.00 g من فلز يطلق 1.361 dm³ من الغاز (قياسية) مع الأحماض. (4) 1.00 g من كربونات فلز يتفاعل مع HCl فينطلق 142.4 cm³ من CO₂ (قياسية).',
   '(1) 1.00 g of a divalent metal evolves 612.5 cm³ H₂ (standard) from hydrochloric acid. (2) 2.50 g of a trivalent metal evolves 3.113 dm³ H₂ (normal) from acids. (3) 1.00 g of a metal evolves 1.361 dm³ gas (standard) from acids. (4) 1.00 g of a metal carbonate reacts with HCl and 142.4 cm³ CO₂ (standard) forms.'),
  ('ما الفلزات الأربعة؟', 'Which are the four metals?'),
  P('(1) Ca', '(2) Al', '(3) Al', '(4) Cd'),
  [(P('(1) Ca', '(2) Al', '(3) Be', '(4) Cd'), 'في (3) أُخذ $z = 1$ واختير Be (9.0)، لكن Be ثنائي التكافؤ فيقابله 18 لا 9.'),
   (P('(1) Ca', '(2) Mg', '(3) Al', '(4) Cd'), 'في (2) أُخذت كمية الفلز = كمية H₂ فخرجت 18.0، ولا فلز ثلاثي بها، فاختير Mg خطأً.'),
   (P('(1) Ca', '(2) Al', '(3) Al', '(4) Fe'), 'في (4) افتُرضت الصيغة M₂CO₃ فخرج $M = 56$؛ لكن فلزًا أحادي التكافؤ بهذه الكتلة غير موجود، والصيغة الصحيحة MCO₃.')],
  [f'(1) $n = 0.6125/24.5 = 0.0250$ ⇒ $M = 1.00/0.0250 = {g(mA)}$ ⇒ Ca. (2) H₂ $= 0.1389$ ⇒ الفلز $\\tfrac23 \\times 0.1389 = 0.0926$ ⇒ $M = {g(mB)}$ ⇒ Al.',
   f'(3) H₂ $= 0.05555$ mol؛ $M = z/(2 \\times 0.05555) = 9.0z$: $z = 1$ (9) و$z = 2$ (18) لا يوافقان فلزًا؛ $z = 3$ ⇒ {g(mC)} ⇒ Al.',
   f'(4) CO₂ $= 0.005812$ mol؛ MCO₃ ⇒ $M(\\text{{MCO}}_3) = {g(mD, 4)}$ ⇒ $M = {g(mD - 60, 4)}$ ⇒ Cd (112.4).'],
  kind='استنتاج'))

# ---- 412 + 414-B ----
Mo = 30.62/0.223; Mh = 24.18/0.62; Mx = 49.256/0.359
bc = 6.7/44*197.3; nb = 6.7/44; no_ = (100 - bc)/153.3
L.append(XQ('412, 414-B',
  ('(1) بتسخين كربونات فلز ثنائي التكافؤ تكون كتلة الأكسيد الناتج 77.7% من كتلة الكربونات. (2) بتسخين هيدروجين كربونات فلز أحادي التكافؤ تقل كتلة الكربونات الناتجة 31% عن الأصل. (3) مسحوق من كربونات فلز وأكسيده (ثنائي التكافؤ): بالتسخين تنقص كتلة الصلب 6.7%، وإذا أُذيبت النواتج في HCl ورُكّز المحلول تكون كتلة الكلوريد اللامائي أكبر بـ 35.9% من كتلة الأكسيد.',
   '(1) After heating a carbonate of a divalent metal the mass of the oxide is 77.7% of the carbonate. (2) After heating a hydrogen carbonate of a monovalent metal the carbonate formed weighs 31% less than originally. (3) A powder of a metal carbonate and oxide (divalent): heating decreases the mass by 6.7%; dissolving the products in HCl and condensing gives an anhydrous chloride 35.9% heavier than the oxide.'),
  ('ما الفلز في كل حالة، وما النسبة الكتلية للكربونات في (3)؟', 'Which metal is it in each case, and what is the w/w% of the carbonate in (3)?'),
  P('(1) Ba', '(2) K', f'(3) Ba · BaCO₃ {pc(bc/100)}'),
  [(P('(1) Ba', '(2) K', f'(3) Ba · BaCO₃ {pc(nb/(nb + no_))}'), 'في (3) أُعطيت النسبة المولية لا الكتلية.'),
   (P('(1) Sr', '(2) K', f'(3) Ba · BaCO₃ {pc(bc/100)}'), 'في (1) لم تُحل المعادلة؛ للسترونشيوم النسبة SrO/SrCO₃ = 0.702 لا 0.777.'),
   (P('(1) Ba', '(2) Na', f'(3) Ba · BaCO₃ {pc(bc/100)}'), 'في (2) لم تُحل المعادلة؛ للصوديوم Na₂CO₃/2NaHCO₃ = 0.631 أي نقص 36.9% لا 31%.')],
  [f'(1) $\\dfrac{{M + 16}}{{M + 60}} = 0.777$ ⇒ $0.223M = 30.62$ ⇒ $M = {g(Mo, 4)}$ ⇒ Ba. (2) $2\\text{{MHCO}}_3 \\to \\text{{M}}_2\\text{{CO}}_3$: $\\dfrac{{2M + 60}}{{2M + 122}} = 0.69$ ⇒ $M = {g(Mh)}$ ⇒ K.',
   f'(3) MO → MCl₂: $\\dfrac{{M + 71}}{{M + 16}} = 1.359$ ⇒ $M = {g(Mx, 4)}$ ⇒ Ba.',
   f'لكل 100 g: CO₂ 6.7 g ⇒ BaCO₃ $0.1523 \\times 197.3 = {g(bc)}$ g ⇒ {pc(bc/100)}.'],
  kind='استنتاج'))

# ---- 415-B + 416 ----
L.append(XQ('415-B, 416',
  ('(1) ثلاثة فلزات ثنائية التكافؤ نسبة كتلها الذرية 3 : 5 : 7 ونسبة عدد ذراتها في الخليط 4 : 2 : 1؛ 2.32 g منه تطلق 1.568 dm³ من H₂ (عادية) ويذوب كل فلز. (2) 5.40 g من خليط فلزين مع حمض الكبريتيك المخفف تطلق 0.45 mol من الغاز؛ الكتلة الذرية للأول ثلث الثاني، ونسبة عدد الذرات 3 : 1، وعددا تأكسدهما مختلفان. (3) سبيكة فلزين قُسمت ثلاثة أجزاء متساوية: الأول يطلق 1.792 dm³ من H₂ (عادية) مع HCl، والثاني 1.344 dm³ مع NaOH ويبقى فلز غير ذائب (52% من كتلة الجزء)، والثالث يعطي مع الأكسجين 3.53 g من الأكاسيد.',
   '(1) Three divalent metals whose atomic masses are in ratio 3 : 5 : 7 and numbers of atoms 4 : 2 : 1; 2.32 g evolves 1.568 dm³ H₂ (normal) and each metal dissolves. (2) 5.40 g of a two-metal mixture with dilute sulphuric acid evolves 0.45 mol gas; the atomic mass of the first is a third of the second, the atom ratio is 3 : 1 and the oxidation numbers differ. (3) An alloy of two metals is split into three equal parts: the first evolves 1.792 dm³ H₂ (normal) with HCl; the second 1.344 dm³ with NaOH leaving insoluble metal (52% of the part); the third gives 3.53 g oxides with oxygen.'),
  ('ما الفلزات في كل حالة؟', 'Which metals are they in each case?'),
  P('(1) Mg, Ca, Fe', '(2) Be, Al', '(3) Al 66.7% · Ni 33.3% (n/n)'),
  [(P('(1) Mg, Ca, Fe', '(2) Be, Al', '(3) Zn 66.7% · Ni 33.3% (n/n)'), 'في (3) اختير الخارصين فلزًا مذبذبًا، وهو يعطي H₂ واحدًا لكل مول فلا يوافق الكتل.'),
   (P('(1) Mg, Ca, Fe', '(2) Be, Al', '(3) Al 33.3% · Ni 66.7% (n/n)'), 'في (3) بُدّلت كميتا الفلزين: كمية Al من NaOH ‏0.0400 وكمية Ni ‏0.0200.'),
   (P('(1) Mg, Ca, Fe', '(2) Li, Na', '(3) Al 66.7% · Ni 33.3% (n/n)'), 'في (2) لم يُشترط اختلاف عددي التأكسد.')],
  ['(1) فلزات ثنائية: الكمية $= 1.568/22.41 = 0.0700 = 7x$ ⇒ $x = 0.0100$؛ $(4 \\cdot 3k + 2 \\cdot 5k + 7k)(0.01) = 2.32$ ⇒ $k = 8$ ⇒ 24، 40، 56.',
   '(2) $3m \\cdot A + m \\cdot 3A = 5.40$؛ $3z_1 m + z_2 m = 0.90$: مع $A = 9$ (Be، 2+) و27 (Al، 3+) ⇒ $m = 0.100$ و$0.6 + 0.3 = 0.9$.',
   '(3) NaOH: H₂ 0.0600 ⇒ Al 0.0400 (1.08 g = 48%) ⇒ الجزء 2.25 g والفلز الآخر 1.17 g؛ HCl: 0.0200 mol H₂ إضافية ⇒ فلز ثنائي 0.0200 mol ⇒ $M = 58.5$ ⇒ Ni؛ تحقّق: Al₂O₃ 2.04 + NiO 1.49 = 3.53 g.'],
  kind='استنتاج'))

write('../questions/4-7.json', 'مسائل المركبات غير العضوية', L)
