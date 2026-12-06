# الجزء 2، الدرس 11: اختبر نفسك IV (مخاليط الغازات) بأسلوب السؤال المطوَّر
from qlib import *
from figlib import flow_png
VS, VN = 24.5, 22.41
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'

# ---- 1 ----
vS = 0.05/32*VN
L.append(XQ('CY IV-1',
  ('في مختبر للسلامة يُراد معرفة سعة وعاء مجهول الحجم مملوء بالهواء (21% O₂) في الظروف العادية. أُحرقت فيه 50.0 mg من الكبريت، فاحتوى الغاز الناتج على 5% من SO₂ بالحجم.',
   'A safety laboratory needs the capacity of a vessel of unknown volume filled with air (21% O₂) in normal state. 50.0 mg of sulfur was burned in it, and the gas formed contained 5% SO₂ by volume.'),
  ('ما حجم الوعاء؟', 'What is the volume of the vessel?'),
  f'{g(vS/0.05*1000)} cm³',
  [(f'{g(vS/0.21*1000)} cm³', 'حُسب حجم الهواء الذي يحتوي الأكسجين اللازم فقط، والغاز فيه أكسجين فائض.'),
   (f'{g(0.05/32*VS/0.05*1000)} cm³', 'استُعمل الحجم المولاري القياسي 24.5 dm³/mol والوعاء في الظروف العادية.'),
   (f'{g(vS/0.05*1000 + vS*1000)} cm³', 'أُضيف حجم SO₂ إلى حجم الهواء، مع أن S + O₂ → SO₂ لا يغيّر حجم الغاز.')],
  [f'$n(\\text{{S}}) = 0.0500/32 = {g(0.05/32)}\\ \\text{{mol}}$ ⇒ $V(\\text{{SO}}_2) = {g(0.05/32)}\\times22.41 = {g(vS*1000)}\\ \\text{{cm}}^3$.',
   'S + O₂ → SO₂: حجم O₂ المستهلك يساوي حجم SO₂ الناتج، فحجم الغاز لا يتغير.',
   f'SO₂ يشكّل 5% من الغاز ⇒ $V = {g(vS*1000)}/0.05 = {g(vS/0.05*1000)}\\ \\text{{cm}}^3$ وهو حجم الوعاء.'],
  diff='متوسط', order='asc'))

# ---- 2 ----
L.append(XQ('CY IV-2',
  ('خُلط 10 cm³ من خليط الميثان والإيثان مجهول التركيب مع 38 cm³ من الأكسجين وأُشعل. بعد تكثيف الماء والعودة إلى الظروف الأصلية بقي 24 cm³ من غاز كثافته النسبية إلى الهيدروجين 20.5.',
   '10 cm³ of a methane–ethane mixture of unknown composition was mixed with 38 cm³ oxygen and ignited. After condensing the water and returning to the original state, 24 cm³ of gas remained with a relative density referred to hydrogen of 20.5.'),
  ('ما التركيب الحجمي للخليط، وما فائض الأكسجين؟', 'What is the percentage by volume composition of the mixture, and the oxygen excess?'),
  P('CH₄ 20%', 'C₂H₆ 80%', f'{g(6/32*100, 2)}%'),
  [(P('CH₄ 80%', 'C₂H₆ 20%', f'{g(6/32*100, 2)}%'), 'بُدّل الميثان والإيثان.'),
   (P('CH₄ 20%', 'C₂H₆ 80%', f'{g(6/38*100, 2)}%'), 'نُسب الفائض إلى الأكسجين المُدخل بدل المستهلك.'),
   (P('CH₄ 20%', 'C₂H₆ 80%', '25%'), 'عُدّت نسبة الأكسجين في الغاز المتبقي (25%) فائضًا.')],
  ['$\\bar{M} = 20.5\\times2 = 41$: الغاز CO₂ وO₂ فقط ⇒ $44y + 32(1 - y) = 41$ ⇒ $y(\\text{CO}_2) = 0.75$ ⇒ CO₂ 18 وO₂ 6 cm³.',
   '$m + e = 10$ و$m + 2e = 18$ ⇒ $e(\\text{C}_2\\text{H}_6) = 8$ و$m = 2$.',
   f'O₂ المستهلك $= 38 - 6 = 32 = 2\\times2 + 3.5\\times8$ ✓، والفائض $6/32 = {g(6/32*100, 2)}\\%$.'],
  order='shuffle'))

# ---- 3 ----
Mb = 0.5551*VS; a = 17/Mb - 1
L.append(XQ('CY IV-3',
  ('سُخّنت الأمونيا فتفكك جزء منها (2 NH₃ ⇌ N₂ + 3 H₂). كثافة مزيج N₂ وH₂ وNH₃ الناتج 0.5551 g/dm³ عند 25 °C والضغط القياسي. ثم مُرّر المزيج في فائض من حمض الهيدروكلوريك.',
   'Ammonia was heated and part of it dissociated (2 NH₃ ⇌ N₂ + 3 H₂). The density of the N₂–H₂–NH₃ mixture formed is 0.5551 g/dm³ at 25 °C and standard pressure. The mixture was then led through excess hydrochloric acid.'),
  ('ما نسبة الأمونيا المتفككة، وما تركيب المزيج، وكيف تتغير كثافة الغاز بعد الحمض؟', 'What percentage of ammonia dissociated, what is the composition of the mixture, and how does the gas density change after the acid?'),
  P(f'{pc(a)}', f'NH₃ {pc((1 - a)/(1 + a))} · N₂ {pc(a/2/(1 + a))} · H₂ {pc(1.5*a/(1 + a))}', 'الكثافة تقل · density decreases'),
  [(P(f'{pc(a)}', f'NH₃ {pc((1 - a)/(1 + a))} · N₂ {pc(a/2/(1 + a))} · H₂ {pc(1.5*a/(1 + a))}', 'الكثافة تزداد · density increases'), 'الحمض يمتص NH₃ (17 g/mol)، فيبقى N₂ وH₂ ومتوسطهما 8.5 g/mol، فتقل الكثافة.'),
   (P(f'{pc(1 - Mb/17)}', f'NH₃ {pc(Mb/17)} · N₂ {pc((1 - Mb/17)/4)} · H₂ {pc(3*(1 - Mb/17)/4)}', 'الكثافة تقل · density decreases'), 'حُسب $\\alpha = 1 - \\bar{M}/M_0$ بدل $M_0/\\bar{M} - 1$.'),
   (P(f'{pc(a)}', f'NH₃ {pc(1 - a)} · N₂ {pc(a/2)} · H₂ {pc(1.5*a)}', 'الكثافة تقل · density decreases'), 'نُسبت الكميات إلى كمية NH₃ الابتدائية بدل الكمية الكلية بعد التفكك.')],
  [f'$\\bar{{M}} = 0.5551\\times24.5 = {g(Mb, 4)}$؛ الكتلة محفوظة: $n/n_0 = 17/{g(Mb, 4)} = {g(1 + a, 3)} = 1 + \\alpha$ ⇒ $\\alpha = {pc(a)}$.',
   f'لكل 1 mol NH₃: يبقى {g(1 - a)}، وينتج N₂ {g(a/2)} وH₂ {g(1.5*a)} (المجموع {g(1 + a)}).',
   f'بعد الحمض يبقى N₂ وH₂ فقط (40% من الحجم) و$\\bar{{M}} = (0.125\\times28 + 0.375\\times2)/0.5 = 8.5$، فالكثافة $8.5/24.5 = {g(8.5/VS)}\\ \\text{{g/dm}}^3$: يقل الحجم والكثافة.'],
  kind='تحليل'))

# ---- 4 ----
L.append(XQ('CY IV-4',
  ('أُضيف محفّز بلاتين إلى خليط من الإيثيلين والأسيتيلين والهيدروجين، فنقص حجمه إلى النصف (في الظروف نفسها)، وصارت الكثافة النسبية للغاز الناتج إلى الميثان 1.175.',
   'Platinum catalyst was added to a mixture of ethylene, acetylene and hydrogen; its volume fell to half (same state), and the relative density of the gas formed referred to methane became 1.175.'),
  ('ما التركيب الحجمي للخليط الأصلي، وما كثافته النسبية إلى الميثان؟', 'What is the percentage by volume composition of the original mixture, and its relative density referred to methane?'),
  P('C₂H₄ 10% · C₂H₂ 20% · H₂ 70%', 'd = 0.5875'),
  [(P('C₂H₄ 20% · C₂H₂ 10% · H₂ 70%', 'd = 0.5875'), 'بُدّل الإيثيلين والأسيتيلين.'),
   (P('C₂H₄ 10% · C₂H₂ 20% · H₂ 70%', 'd = 1.175'), 'افتُرض أن الكتلة المولية لا تتغير، والكتلة محفوظة مع نقص المولات إلى النصف.'),
   (P('C₂H₄ 15% · C₂H₂ 15% · H₂ 70%', 'd = 0.5875'), 'افتُرض خليط متساوٍ من الإيثيلين والأسيتيلين دون حل المعادلات.')],
  ['$\\bar{M}_2 = 1.175\\times16 = 18.8$، والكتلة محفوظة مع نقص المولات إلى النصف ⇒ $\\bar{M}_1 = 9.40$ (الكثافة النسبية 0.5875).',
   'النقص 0.50 = H₂ المستهلك: $e + 2a = 0.50$ (لا يبقى غير مشبع لأن $\\bar{M}_2 < 26$ لا يسمح ببقائه مع الإيثان).',
   '$28e + 26a + 2h = 9.40$ و$e + a + h = 1$ ⇒ $26e + 24a = 7.40$؛ مع $e = 0.50 - 2a$: $a = 0.20$، $e = 0.10$، $h = 0.70$.',
   'تحقُّق: الناتج C₂H₆ 0.30 وH₂ 0.20 ⇒ $(9.0 + 0.4)/0.50 = 18.8$ ✓.'],
  order='shuffle'))

# ---- 5 (شكل) ----
FIG = '2-11-eudiometer-co-h2-h2s.png'
flow_png(IMGDIR + FIG, [['Start', '50 cm³ (CO + H₂ + H₂S)', '+ 500 cm³ air (20% O₂)'], ['After burning', 'water condensed', '490 cm³'], ['After alkali', '470 cm³']], ['burn', 'NaOH'], H=440)
n = 0.05/VS; Mb = 0.3*28 + 0.6*2 + 0.1*34
L.append(XQ('CY IV-5',
  ('يحلّل مختبر بيئي غازًا من بئر نفطي يحتوي CO وH₂ وH₂S. أُجريت التجربة المبيّنة في الشكل (الحجوم في الظروف القياسية؛ الهواء المستعمل فيه 20% O₂).',
   'An environmental laboratory analyses a gas from an oil well containing CO, H₂ and H₂S. The experiment in the figure was carried out (volumes in standard state; the air used contains 20% O₂).'),
  ('ما التركيب الحجمي للغاز، وما كتلة العينة المفحوصة؟', 'What is the percentage by volume composition of the gas, and the mass of the sample examined?'),
  P('CO 30% · H₂ 60% · H₂S 10%', f'{g(n*Mb*1000)} mg'),
  [(P('CO 40% · H₂ 60% · H₂S 0%', f'{g(n*(0.4*28 + 0.6*2)*1000)} mg'), 'نُسي أن SO₂ الناتج من H₂S يُمتص أيضًا في القلوي، فعُدّ النقص (20) كله CO₂.'),
   (P('CO 30% · H₂ 60% · H₂S 10%', f'{g(0.05/VN*Mb*1000)} mg'), 'استُعمل الحجم المولاري العادي 22.41 dm³/mol.'),
   (P('CO 10% · H₂ 60% · H₂S 30%', f'{g(n*(0.1*28 + 0.6*2 + 0.3*34)*1000)} mg'), 'بُدّل CO وH₂S عند الحل.')],
  ['في 500 cm³ هواء: O₂ 100 وN₂ 400. القلوي يمتص CO₂ وSO₂ ⇒ $c + s = 490 - 470 = 20$ ⇒ $h(\\text{H}_2) = 50 - 20 = 30$.',
   'الغاز الجاف: $20 + (100 - V_{\\text{O}_2}) + 400 = 490$ ⇒ O₂ المستهلك $= 30 = 0.5c + 0.5\\times30 + 1.5s$ (H₂S + 1.5 O₂ → SO₂ + H₂O).',
   '$0.5c + 1.5s = 15$ مع $c + s = 20$ ⇒ $s = 5$ و$c = 15$ ⇒ CO 30%، H₂ 60%، H₂S 10%.',
   f'$\\bar{{M}} = 0.3\\times28 + 0.6\\times2 + 0.1\\times34 = {g(Mb)}$، و$n = 0.050/24.5 = {g(n)}\\ \\text{{mol}}$ ⇒ $m = {g(n*Mb*1000)}\\ \\text{{mg}}$.'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'مخطط ثلاث مراحل: 50 cm³ من CO وH₂ وH₂S مع 500 cm³ من الهواء (20% O₂)، ثم بعد الاحتراق وتكثيف الماء 490 cm³، ثم بعد التمرير في محلول قلوي 470 cm³'}]))

write('../questions/2-11.json', 'اختبر نفسك IV', L)
