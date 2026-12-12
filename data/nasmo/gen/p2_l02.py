# الجزء 2، الدرس 2: مسائل مخاليط الغازات 1 — الاحتراق في الهواء (195–202) بأسلوب السؤال المطوَّر
# الهواء: 21% O₂ و79% N₂ بالحجم.
from qlib import *
from figlib import curve_png
VS, VN = 24.5, 22.41
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
AIR = 'الهواء: 21% O₂ و79% N₂ بالحجم'
AIR_EN = 'Air: 21% O₂, 79% N₂ by volume'

# ---- 195: C (قياسية) وS (عادية) في 1.000 m³ هواء ----
mC = 210/VS*12; mS = 210/VN*32
L.append(XQ('195',
  (f'يقارن مهندس في مصنع وقودين صلبين لفرن صناعي يُغذّى بهواء الغرفة ({AIR}). يحرق الكربون في الفرن الأول بمتر مكعب واحد (1.000 m³) من الهواء مقيسًا في الظروف القياسية (25 °C)، ويحرق الكبريت (إلى SO₂) في الفرن الثاني بـ 1.000 m³ من الهواء مقيسًا في الظروف العادية (0 °C).',
   f'An engineer in a factory compares two solid fuels for an industrial furnace fed with room air ({AIR_EN}). In the first furnace carbon is burned with 1.000 m³ of air measured in standard state (25 °C); in the second, sulfur is burned (to SO₂) with 1.000 m³ of air measured in normal state (0 °C).'),
  ('ما أكبر كتلة من الكربون ومن الكبريت يمكن أن تحترق احتراقًا تامًا في كل فرن؟', 'What is the greatest mass of carbon and of sulfur that can burn completely in each furnace?'),
  P(f'C: {g(mC, 4)} g', f'S: {g(mS, 4)} g'),
  [(P(f'C: {g(1000/VS*12, 4)} g', f'S: {g(1000/VN*32, 4)} g'), 'عومل الهواء كله كأنه أكسجين (نُسي أن O₂ نسبته 21% فقط).'),
   (P(f'C: {g(210/VN*12, 4)} g', f'S: {g(210/VS*32, 4)} g'), 'بُدّل الحجمان المولاريان بين الظروف القياسية والعادية.'),
   (P(f'C: {g(mC, 4)} g', f'S: {g(mS/1.5, 4)} g'), 'افتُرض أن الكبريت يتأكسد إلى SO₃ (1.5 mol O₂ لكل mol S).')],
  ['حجم الأكسجين في $1.000\\ \\text{m}^3 = 1000\\ \\text{dm}^3$ من الهواء: $0.21\\times1000 = 210\\ \\text{dm}^3$.',
   f'الفرن الأول: $n(\\text{{O}}_2) = 210/24.5 = {g(210/VS, 4)}\\ \\text{{mol}}$، و C + O₂ → CO₂ بنسبة 1 : 1، فـ $m(\\text{{C}}) = {g(210/VS, 4)}\\times12 = {g(mC, 4)}\\ \\text{{g}}$.',
   f'الفرن الثاني: $n(\\text{{O}}_2) = 210/22.41 = {g(210/VN, 4)}\\ \\text{{mol}}$، و S + O₂ → SO₂ بنسبة 1 : 1، فـ $m(\\text{{S}}) = {g(210/VN, 4)}\\times32 = {g(mS, 4)}\\ \\text{{g}}$.'],
  order='asc'))

# ---- 196-A: 0.50 g C في 10.0 dm³ هواء (عادية) ----
vCO2 = 0.5/12*VN; o2 = 2.1 - vCO2
L.append(XQ('196-A',
  (f'في تجربة صفية لتوضيح الاحتراق، أُحرقت 0.50 g من مسحوق الفحم (كربون نقي) احتراقًا تامًا داخل دورق مغلق يحتوي 10.0 dm³ من الهواء في الظروف العادية ({AIR})، ثم أُعيد الغاز إلى الظروف نفسها.',
   f'In a class demonstration of combustion, 0.50 g of charcoal powder (pure carbon) was burned completely in a closed flask containing 10.0 dm³ of air in normal state ({AIR_EN}); the gas was then brought back to the same state.'),
  ('ما حجم الغاز الناتج وتركيبه بالنسبة المئوية الحجمية؟', 'What is the volume of the gas formed and its percentage by volume composition?'),
  P('10.0 dm³', f'CO₂ {g(vCO2*10)}%', f'O₂ {g(o2*10)}%', 'N₂ 79.0%'),
  [(P(f'{g(10 - vCO2)} dm³', f'CO₂ 0%', f'O₂ {g(o2/(10 - vCO2)*100)}%', f'N₂ {g(7.9/(10 - vCO2)*100)}%'), 'عومل CO₂ كأنه يُزال من الغاز، مع أن كل حجم O₂ مستهلك يقابله حجم مساوٍ من CO₂.'),
   (P('10.0 dm³', f'CO₂ {g(0.5/12*VS*10)}%', f'O₂ {g((2.1 - 0.5/12*VS)*10)}%', 'N₂ 79.0%'), 'استُعمل الحجم المولاري القياسي 24.5 dm³/mol والتجربة في الظروف العادية.'),
   (P(f'{g(10 + vCO2)} dm³', f'CO₂ {g(vCO2/(10 + vCO2)*100)}%', f'O₂ {g(2.1/(10 + vCO2)*100)}%', f'N₂ {g(7.9/(10 + vCO2)*100)}%'), 'أُضيف حجم CO₂ إلى حجم الهواء دون طرح الأكسجين المستهلك.')],
  [f'$n(\\text{{C}}) = 0.50/12 = {g(0.5/12)}\\ \\text{{mol}}$، و C + O₂ → CO₂: يُستهلك ${g(vCO2)}\\ \\text{{dm}}^3$ من O₂ ($n\\times22.41$) وينتج الحجم نفسه من CO₂.',
   'عدد مولات الغاز لا يتغير (1 mol O₂ → 1 mol CO₂)، فالحجم يبقى $10.0\\ \\text{dm}^3$.',
   f'O₂ المتبقي $= 2.10 - {g(vCO2)} = {g(o2)}\\ \\text{{dm}}^3$، فالتركيب: CO₂ ${g(vCO2*10)}\\%$، O₂ ${g(o2*10)}\\%$، N₂ $79.0\\%$.'],
  diff='متوسط'))

# ---- 196-B: 1.00 g S في 10.0 dm³ هواء (قياسية) ----
vSO2 = 1/32*VS
L.append(XQ('196-B',
  (f'لتعقيم برميل خشبي قبل تخزين العصير، يُحرق فيه شريط كبريت كتلته 1.00 g احتراقًا تامًا إلى SO₂. حجم الهواء داخل البرميل 10.0 dm³ في الظروف القياسية ({AIR}).',
   f'To sterilise a wooden barrel before storing juice, a sulfur strip of mass 1.00 g is burned completely to SO₂ inside it. The air inside the barrel is 10.0 dm³ in standard state ({AIR_EN}).'),
  ('بعد عودة الغاز إلى الظروف نفسها، ما نسبة الأكسجين المتبقي بالحجم، وهل يكفي الأكسجين لحرق 2.00 g من الكبريت في البرميل نفسه؟', 'After the gas returns to the same state, what is the percentage by volume of the remaining oxygen, and is the oxygen enough to burn 2.00 g of sulfur in the same barrel?'),
  P(f'O₂ {g((2.1 - vSO2)*10)}%', 'يكفي · enough'),
  [(P(f'O₂ {g((2.1 - vSO2)*10)}%', 'لا يكفي · not enough'), f'ظُن أن مضاعفة الكتلة تتجاوز الأكسجين المتاح دون حساب؛ يلزم $2\\times{g(vSO2)} = {g(2*vSO2)}\\ \\text{{dm}}^3$ وهو أقل من $2.10\\ \\text{{dm}}^3$.'),
   (P(f'O₂ {g((2.1 - 1/32*VN)*10)}%', 'يكفي · enough'), 'استُعمل الحجم المولاري للظروف العادية 22.41 dm³/mol.'),
   (P(f'O₂ {g(vSO2*10)}%', 'يكفي · enough'), 'هذه نسبة SO₂ الناتج لا الأكسجين المتبقي.')],
  [f'$n(\\text{{S}}) = 1.00/32 = 0.03125\\ \\text{{mol}}$، و S + O₂ → SO₂، فيُستهلك $0.03125\\times24.5 = {g(vSO2)}\\ \\text{{dm}}^3$ من O₂ وينتج الحجم نفسه من SO₂.',
   f'الحجم الكلي يبقى $10.0\\ \\text{{dm}}^3$، وO₂ المتبقي $2.10 - {g(vSO2)} = {g(2.1 - vSO2)}\\ \\text{{dm}}^3$ أي ${g((2.1 - vSO2)*10)}\\%$.',
   f'حرق 2.00 g يحتاج ${g(2*vSO2)}\\ \\text{{dm}}^3$ من O₂ < $2.10\\ \\text{{dm}}^3$ المتاحة، فالأكسجين يكفي.'],
  kind='استنتاج'))

# ---- 197-A: 1.20 g Mg في 10.0 dm³ هواء (عادية) ----
vO = 1.2/24/2*VN; V = 10 - vO
L.append(XQ('197-A',
  (f'في تجربة لتعيين نسبة الأكسجين في الهواء، أُحرق شريط مغنيسيوم كتلته 1.20 g احتراقًا تامًا (2 Mg + O₂ → 2 MgO) داخل 10.0 dm³ من الهواء في الظروف العادية ({AIR})، والناتج MgO صلب.',
   f'In an experiment to determine the oxygen content of air, a magnesium ribbon of mass 1.20 g was burned completely (2 Mg + O₂ → 2 MgO) in 10.0 dm³ of air in normal state ({AIR_EN}); the product MgO is a solid.'),
  ('ما حجم الغاز المتبقي في الظروف نفسها، وما تركيبه بالنسبة المئوية الحجمية؟', 'What is the volume of the remaining gas in the same state and its percentage by volume composition?'),
  P(f'{g(V)} dm³', f'O₂ {g((2.1 - vO)/V*100)}%', f'N₂ {g(7.9/V*100)}%'),
  [(P('10.0 dm³', f'O₂ {g((2.1 - vO)*10)}%', 'N₂ 79.0%'), 'افتُرض أن الحجم لا يتغير، مع أن الناتج صلب فيختفي الأكسجين المستهلك من الغاز.'),
   (P(f'{g(10 - 2*vO)} dm³', f'O₂ {g((2.1 - 2*vO)/(10 - 2*vO)*100)}%', f'N₂ {g(7.9/(10 - 2*vO)*100)}%'), 'أُخذت نسبة Mg : O₂ = 1 : 1 بدل 2 : 1.'),
   (P(f'{g(10 - 1.2/24/2*VS)} dm³', f'O₂ {g((2.1 - 1.2/24/2*VS)/(10 - 1.2/24/2*VS)*100)}%', f'N₂ {g(7.9/(10 - 1.2/24/2*VS)*100)}%'), 'استُعمل الحجم المولاري القياسي 24.5 dm³/mol.')],
  [f'$n(\\text{{Mg}}) = 1.20/24 = 0.0500\\ \\text{{mol}}$، فيلزم $n(\\text{{O}}_2) = 0.0250\\ \\text{{mol}} = {g(vO)}\\ \\text{{dm}}^3$ (الأكسجين المتاح 2.10 dm³ يكفي).',
   f'MgO صلب، فالغاز المتبقي $10.0 - {g(vO)} = {g(V)}\\ \\text{{dm}}^3$.',
   f'O₂: $2.10 - {g(vO)} = {g(2.1 - vO)}\\ \\text{{dm}}^3$ أي ${g((2.1 - vO)/V*100)}\\%$، وN₂: $7.90/{g(V)} = {g(7.9/V*100)}\\%$.'],
  order='asc'))

# ---- 197-B: 3.00 g Na → Na₂O₂ في 10.0 dm³ هواء (قياسية) ----
vO = 3/23/2*VS; V = 10 - vO; vO4 = 3/23/4*VS; V4 = 10 - vO4
L.append(XQ('197-B',
  (f'يُحرق فني 3.00 g من الصوديوم في 10.0 dm³ من الهواء في الظروف القياسية ({AIR}). الناتج الصلب فوق أكسيد الصوديوم Na₂O₂.',
   f'A technician burns 3.00 g of sodium in 10.0 dm³ of air in standard state ({AIR_EN}). The solid product is sodium peroxide, Na₂O₂.'),
  ('ما حجم الغاز المتبقي في الظروف نفسها، وما النسبة المئوية الحجمية للأكسجين فيه؟', 'What is the volume of the remaining gas in the same state, and its percentage by volume of oxygen?'),
  P(f'{g(V)} dm³', f'O₂ {g((2.1 - vO)/V*100)}%'),
  [(P(f'{g(V4)} dm³', f'O₂ {g((2.1 - vO4)/V4*100)}%'), 'افتُرض أن الناتج أكسيد الصوديوم Na₂O (4 Na + O₂) لا فوق الأكسيد.'),
   (P(f'{g(V)} dm³', f'O₂ {g((2.1 - vO)*10)}%'), 'نُسبت كمية الأكسجين المتبقي إلى 10.0 dm³ بدل الحجم المتبقي.'),
   (P(f'{g(10 - 3/23/2*VN)} dm³', f'O₂ {g((2.1 - 3/23/2*VN)/(10 - 3/23/2*VN)*100)}%'), 'استُعمل الحجم المولاري للظروف العادية 22.41 dm³/mol.')],
  [f'2 Na + O₂ → Na₂O₂: $n(\\text{{Na}}) = 3.00/23 = {g(3/23)}\\ \\text{{mol}}$، فـ $n(\\text{{O}}_2) = {g(3/46)}\\ \\text{{mol}} = {g(vO)}\\ \\text{{dm}}^3$ (المتاح 2.10 dm³ يكفي).',
   f'الغاز المتبقي $10.0 - {g(vO)} = {g(V)}\\ \\text{{dm}}^3$.',
   f'O₂ المتبقي $2.10 - {g(vO)} = {g(2.1 - vO)}\\ \\text{{dm}}^3$، أي ${g((2.1 - vO)/V*100)}\\%$ (والباقي N₂ ${g(7.9/V*100)}\\%$).'],
  order='asc'))

# ---- 198: حجم الهواء من تحليل غاز المدخنة ----
vA = 1/32*VS/0.10; vB = 1/12*VN/0.05
L.append(XQ('198',
  ('يحلّل مختبر بيئي غاز مدخنتين. في الأولى أُحرق 1.00 g من الكبريت في الهواء (ظروف قياسية)، وفي الثانية أُحرق 1.00 g من الكربون في الهواء (ظروف عادية). يبيّن الجدول تركيب الغاز الناتج في كل منهما.',
   'An environmental laboratory analyses the flue gas of two stacks. In the first, 1.00 g of sulfur was burned in air (standard state); in the second, 1.00 g of carbon was burned in air (normal state). The table shows the composition of the gas formed in each.'),
  ('ما حجم الهواء المستعمل في كل مدخنة؟', 'What volume of air was used in each stack?'),
  P(f'S: {g(vA)} dm³', f'C: {g(vB)} dm³'),
  [(P(f'S: {g(1/32*VS/0.21)} dm³', f'C: {g(1/12*VN/0.21)} dm³'), 'قُسم حجم الغاز الناتج على 0.21 (نسبة O₂ في الهواء) فحُسب الهواء الذي يحتوي الأكسجين المستهلك فقط، دون الفائض.'),
   (P(f'S: {g(1/32*VS/0.11)} dm³', f'C: {g(1/12*VN/0.16)} dm³'), 'قُسم الحجم على نسبة الأكسجين المتبقي بدل نسبة الغاز الناتج.'),
   (P(f'S: {g(1/32*VN/0.10)} dm³', f'C: {g(1/12*VS/0.05)} dm³'), 'بُدّل الحجمان المولاريان بين المدخنتين.')],
  [f'في المدخنة الأولى: $V(\\text{{SO}}_2) = (1.00/32)\\times24.5 = {g(1/32*VS)}\\ \\text{{dm}}^3$، وفي الثانية: $V(\\text{{CO}}_2) = (1.00/12)\\times22.41 = {g(1/12*VN)}\\ \\text{{dm}}^3$.',
   'في الاحتراقين لا يتغير حجم الغاز (1 mol O₂ → 1 mol من الناتج)، فحجم الغاز الناتج = حجم الهواء الأصلي. ويؤكد ذلك أن O₂ + الناتج = 21%.',
   f'$V_\\text{{هواء}} = {g(1/32*VS)}/0.100 = {g(vA)}\\ \\text{{dm}}^3$، و$V_\\text{{هواء}} = {g(1/12*VN)}/0.050 = {g(vB)}\\ \\text{{dm}}^3$.'],
  stimulus={'headers': ['المدخنة · Stack', 'الناتج · Product (V/V%)', 'O₂ (V/V%)', 'N₂ (V/V%)'],
            'rows': [['1 (S, 25 °C)', 'SO₂ 10.0', '11.0', '79.0'], ['2 (C, 0 °C)', 'CO₂ 5.0', '16.0', '79.0']]}))

# ---- شكل: الكتلة المولية المتوسطة لغاز الاحتراق مقابل نسبة الناتج ----
FIG = '2-02-flue-gas-molar-mass.png'
curve_png(f'../../../public/qimg/nasmo/{FIG}',
  [('CO₂', [(0, 28.84), (7, 29.68), (14, 30.52), (21, 31.36)], '#1f6fb2'),
   ('SO₂', [(0, 28.84), (7, 31.08), (14, 33.32), (21, 35.56)], '#c0392b')],
  (0, 21), (28, 36), 3, 1, 'CO₂ or SO₂ in product gas (% V/V)', 'Average molar mass (g/mol)')
IMG = [{'src': f'qimg/nasmo/{FIG}', 'alt': 'خطان مستقيمان يبيّنان الكتلة المولية المتوسطة لغاز احتراق الكربون (الخط الأزرق CO₂) والكبريت (الخط الأحمر SO₂) في الهواء مقابل النسبة المئوية الحجمية للناتج من 0 إلى 21%؛ يبدأ الخطان من 28.84 g/mol (الهواء) ويصل خط CO₂ إلى 31.36 وخط SO₂ إلى 35.56 g/mol عند 21%'}]
MAIR = 'الكتلة المولية للغاز الناتج: $\\bar{M} = 44x + 32(0.21 - x) + 28\\times0.79 = 28.84 + 12x$ للكربون، و$28.84 + 32x$ للكبريت ($x$ نسبة الناتج)'

# ---- 199-A: 3.0000 g C، الكثافة النسبية للهواء 1.0566 ----
Mb = 1.0566*29; x = (Mb - 28.84)/12; vC = 3/12*VS; Va = vC/x
L.append(XQ('199-A',
  ('في محطة تجريبية أُحرق 3.0000 g من الكربون في كمية من الهواء في الظروف القياسية. قيس الغاز الناتج فوجدت كثافته النسبية إلى الهواء ($M_\\text{air} = 29$ g/mol) 1.0566. يبيّن الشكل كيف تتغير الكتلة المولية المتوسطة لغاز الاحتراق بنسبة الناتج فيه.',
   'In a pilot plant 3.0000 g of carbon was burned in some air in standard state. The relative density of the product gas referred to air ($M_\\text{air} = 29$ g/mol) was 1.0566. The figure shows how the average molar mass of the combustion gas changes with its product content.'),
  ('ما حجم الهواء المستعمل؟', 'What was the volume of air used?'),
  f'{g(Va)} dm³',
  [(f'{g(vC/0.21)} dm³', 'حُسب الهواء اللازم نظريًا فقط ($V(\\text{CO}_2)/0.21$) وأُهمل الفائض الذي تكشفه الكثافة.'),
   (f'{g(vC/((Mb - 28.84)/44))} dm³', 'قُسم فرق الكتلة المولية على 44 بدل الزيادة الفعلية (44 − 32 = 12) لكل mol من الأكسجين يتحول إلى CO₂.'),
   (f'{g(3/12*VN/x)} dm³', 'استُعمل الحجم المولاري للظروف العادية 22.41 dm³/mol.')],
  [f'$\\bar{{M}} = 1.0566\\times29 = {g(Mb, 4)}\\ \\text{{g/mol}}$.',
   MAIR + f'، فـ $x(\\text{{CO}}_2) = ({g(Mb, 4)} - 28.84)/12 = {g(x)}$ (15% كما يُقرأ من الخط الأزرق).',
   f'$V(\\text{{CO}}_2) = (3.0000/12)\\times24.5 = {g(vC)}\\ \\text{{dm}}^3$، والحجم لا يتغير بالاحتراق.',
   f'$V_\\text{{هواء}} = {g(vC)}/{g(x)} = {g(Va)}\\ \\text{{dm}}^3$.'],
  images=IMG, order='asc'))

# ---- 199-B: 3.0000 g S، الكثافة 1.2555 g/dm³ (قياسية) ----
Mb = 1.2555*VS; x = (Mb - 28.84)/32; vS = 3/32*VS; Va = vS/x
L.append(XQ('199-B',
  ('في مصنع لحمض الكبريتيك أُحرق 3.0000 g من الكبريت في الهواء في الظروف القياسية، فكانت كثافة الغاز الناتج 1.2555 g/dm³ في الظروف نفسها. استعن بالشكل.',
   'In a sulfuric acid plant 3.0000 g of sulfur was burned in air in standard state; the density of the gas formed was 1.2555 g/dm³ in the same state. Use the figure.'),
  ('ما نسبة SO₂ في الغاز الناتج، وما حجم الهواء المستعمل؟', 'What is the percentage of SO₂ in the gas formed, and what volume of air was used?'),
  P(f'SO₂ {g(x*100)}%', f'{g(Va)} dm³'),
  [(P(f'SO₂ {g(x*100)}%', f'{g(3/32*VN/x)} dm³'), 'حُسب حجم SO₂ بالحجم المولاري العادي 22.41 dm³/mol والتجربة في الظروف القياسية.'),
   (P(f'SO₂ {g(x*100)}%', f'{g(vS/0.21)} dm³'), 'حُسب الهواء اللازم نظريًا فقط وأُهمل الفائض.'),
   (P(f'SO₂ {g((Mb - 28.84)/64*100)}%', f'{g(vS/((Mb - 28.84)/64))} dm³'), 'قُسم فرق الكتلة المولية على 64 بدل 64 − 32 = 32.')],
  [f'$\\bar{{M}} = \\rho\\,V_m = 1.2555\\times24.5 = {g(Mb, 4)}\\ \\text{{g/mol}}$.',
   MAIR + f'، فـ $x(\\text{{SO}}_2) = ({g(Mb, 4)} - 28.84)/32 = {g(x)}$ (يُقرأ 6% من الخط الأحمر).',
   f'$V(\\text{{SO}}_2) = (3.0000/32)\\times24.5 = {g(vS)}\\ \\text{{dm}}^3$، والحجم لا يتغير.',
   f'$V_\\text{{هواء}} = {g(vS)}/{g(x)} = {g(Va)}\\ \\text{{dm}}^3$.'],
  images=IMG, order='asc'))

# ---- 200-A: C في 2.000 dm³ هواء (عادية)، الكثافة 1.3137 g/dm³ ----
Mb = 1.3137*VN; x = (Mb - 28.84)/12; v = 2*x; mc = v/VN*12
L.append(XQ('200-A',
  ('في تجربة لمعايرة جهاز قياس CO₂، أُحرقت كمية صغيرة من الكربون في 2.000 dm³ من الهواء في الظروف العادية. كثافة الغاز الناتج 1.3137 g/dm³ في الظروف العادية.',
   'In an experiment to calibrate a CO₂ meter, a small amount of carbon was burned in 2.000 dm³ of air in normal state. The density of the gas formed is 1.3137 g/dm³ in normal state.'),
  ('ما كتلة الكربون المحترق؟', 'What mass of carbon was burned?'),
  f'{g(mc)} g',
  [(f'{g(v/VS*12)} g', 'حُوّل حجم CO₂ إلى مولات بالحجم المولاري القياسي 24.5 dm³/mol.'),
   (f'{g(2*(1.3137*VS - 28.84)/12/VS*12)} g', 'حُسبت الكتلة المولية بالحجم المولاري القياسي (1.3137 × 24.5).'),
   (f'{g(2*0.21/VN*12)} g', 'افتُرض أن الأكسجين كله احترق (الكثافة تدل على 5% CO₂ فقط).')],
  [f'$\\bar{{M}} = 1.3137\\times22.41 = {g(Mb, 4)}\\ \\text{{g/mol}}$.',
   MAIR + f'، فـ $x(\\text{{CO}}_2) = ({g(Mb, 4)} - 28.84)/12 = {g(x)}$.',
   f'$V(\\text{{CO}}_2) = {g(x)}\\times2.000 = {g(v)}\\ \\text{{dm}}^3$ و$n = {g(v)}/22.41 = {g(v/VN)}\\ \\text{{mol}}$.',
   f'$m(\\text{{C}}) = {g(v/VN)}\\times12 = {g(mc)}\\ \\text{{g}}$.'],
  images=IMG, order='asc'))

# ---- 200-B: S في 350.0 cm³ هواء (قياسية)، الكثافة النسبية 1.1931 ----
Mb = 1.1931*29; x = (Mb - 28.84)/32; v = 350*x; ms = v/1000/VS*32
L.append(XQ('200-B',
  ('حُرقت عينة صغيرة من الكبريت في دورق يحتوي 350.0 cm³ من الهواء في الظروف القياسية. الكثافة النسبية للغاز الناتج إلى الهواء ($M_\\text{air} = 29$ g/mol) تساوي 1.1931.',
   'A small sample of sulfur was burned in a flask containing 350.0 cm³ of air in standard state. The relative density of the gas formed referred to air ($M_\\text{air} = 29$ g/mol) is 1.1931.'),
  ('ما كتلة الكبريت المحترق، وما نسبة الأكسجين المتبقي في الغاز الناتج؟', 'What mass of sulfur was burned, and what is the percentage of oxygen remaining in the gas formed?'),
  P(f'{g(ms)} g', f'O₂ {g(21 - x*100)}%'),
  [(P(f'{g(v/VS*32)} g', f'O₂ {g(21 - x*100)}%'), 'لم يُحوَّل الحجم من cm³ إلى dm³ (خطأ بمعامل 1000).'),
   (P(f'{g(ms)} g', f'O₂ {g(x*100)}%'), 'هذه نسبة SO₂ لا الأكسجين المتبقي.'),
   (P(f'{g(350*(Mb - 28.84)/64/1000/VS*32)} g', f'O₂ {g(21 - (Mb - 28.84)/64*100)}%'), 'قُسم فرق الكتلة المولية على 64 بدل 64 − 32 = 32.')],
  [f'$\\bar{{M}} = 1.1931\\times29 = {g(Mb, 4)}\\ \\text{{g/mol}}$.',
   MAIR + f'، فـ $x(\\text{{SO}}_2) = ({g(Mb, 4)} - 28.84)/32 = {g(x)}$، والأكسجين المتبقي $21 - {g(x*100)} = {g(21 - x*100)}\\%$.',
   f'$V(\\text{{SO}}_2) = {g(x)}\\times350.0 = {g(v)}\\ \\text{{cm}}^3 = {g(v/1000)}\\ \\text{{dm}}^3$، و$n = {g(v/1000)}/24.5 = {g(v/1000/VS)}\\ \\text{{mol}}$.',
   f'$m(\\text{{S}}) = {g(v/1000/VS)}\\times32 = {g(ms)}\\ \\text{{g}}$.'],
  images=IMG, order='asc'))

# ---- 201: فائض الهواء من تركيب الغاز المتبقي (Mg وCa) ----
def excess(nO2, y):
    vo = nO2*VS; V = (vo - y*vo)/(0.21 - y); st = vo/0.21
    return vo, V, (V - st)/st*100, st
vo, V, ex, st = excess(1/24/2, 0.10)
L.append(XQ('201-A',
  (f'في مختبر لصناعة الألعاب النارية أُحرق 1.00 g من المغنيسيوم في الهواء في الظروف القياسية ({AIR}). الناتج MgO صلب، وتركيب الغاز المتبقي: 10.0% O₂ و90.0% N₂ بالحجم.',
   f'In a fireworks laboratory 1.00 g of magnesium was burned in air in standard state ({AIR_EN}). The product MgO is a solid, and the remaining gas is 10.0% O₂ and 90.0% N₂ by volume.'),
  ('ما حجم الهواء المستعمل، وما النسبة المئوية لفائض الأكسجين؟', 'What volume of air was used, and what was the percentage of oxygen excess?'),
  P(f'{g(V)} dm³', f'{g(ex)}%'),
  [(P(f'{g(vo/(0.21 - 0.10))} dm³', f'{g((vo/(0.21 - 0.10) - st)/st*100)}%'), 'افترض أن الحجم الكلي لا يتغير بعد الاحتراق (نُسي أن الأكسجين المستهلك يختفي من الغاز).'),
   (P(f'{g(st)} dm³', '0%'), 'حُسب الهواء اللازم نظريًا ($V(\\text{O}_2)/0.21$) وأُهمل أن الغاز المتبقي فيه أكسجين.'),
   (P(f'{g(V)} dm³', f'{g((0.21*V - vo)/(0.21*V)*100)}%'), 'نُسب الأكسجين الفائض إلى الأكسجين الكلي بدل الأكسجين اللازم.')],
  [f'$n(\\text{{O}}_2) = \\tfrac12\\times1.00/24 = {g(1/48)}\\ \\text{{mol}} = {g(vo)}\\ \\text{{dm}}^3$ (مستهلك).',
   f'إذا كان حجم الهواء $V$: الغاز المتبقي $V - {g(vo)}$ وفيه O₂ $0.21V - {g(vo)}$؛ و$\\dfrac{{0.21V - {g(vo)}}}{{V - {g(vo)}}} = 0.100$.',
   f'$0.11V = 0.9\\times{g(vo)}$ ⇒ $V = {g(V)}\\ \\text{{dm}}^3$.',
   f'الأكسجين المتاح $0.21V = {g(0.21*V)}$ واللازم ${g(vo)}\\ \\text{{dm}}^3$، فالفائض $({g(0.21*V)} - {g(vo)})/{g(vo)} = {g(ex)}\\%$.'],
  order='asc'))

vo, V, ex, st = excess(1/40/2, 0.05)
L.append(XQ('201-B',
  ('أُحرق 1.00 g من الكالسيوم في الهواء في الظروف القياسية (2 Ca + O₂ → 2 CaO). تركيب الغاز المتبقي: 5.0% O₂ و95.0% N₂ بالحجم.',
   'In standard state, 1.00 g of calcium was burned in air (2 Ca + O₂ → 2 CaO). The remaining gas is 5.0% O₂ and 95.0% N₂ by volume.'),
  ('ما حجم الهواء المستعمل، وما النسبة المئوية لفائض الهواء؟', 'What volume of air was used, and what was the percentage of air excess?'),
  P(f'{g(V)} dm³', f'{g(ex)}%'),
  [(P(f'{g(vo/(0.21 - 0.05))} dm³', f'{g((vo/0.16 - st)/st*100)}%'), 'افترض أن حجم الغاز لا يتغير بعد الاحتراق.'),
   (P(f'{g(excess(1/40, 0.05)[1])} dm³', f'{g(excess(1/40, 0.05)[2])}%'), 'أُخذت نسبة Ca : O₂ = 1 : 1 بدل 2 : 1.'),
   (P(f'{g(V)} dm³', f'{g((V - st)/V*100)}%'), 'نُسب الفائض إلى الهواء المستعمل بدل الهواء اللازم نظريًا.')],
  [f'$n(\\text{{O}}_2) = \\tfrac12\\times1.00/40 = 0.0125\\ \\text{{mol}} = {g(vo)}\\ \\text{{dm}}^3$.',
   f'$\\dfrac{{0.21V - {g(vo)}}}{{V - {g(vo)}}} = 0.050$ ⇒ $0.16V = 0.95\\times{g(vo)}$ ⇒ $V = {g(V)}\\ \\text{{dm}}^3$.',
   f'الهواء اللازم نظريًا $= {g(vo)}/0.21 = {g(st)}\\ \\text{{dm}}^3$.',
   f'فائض الهواء $= ({g(V)} - {g(st)})/{g(st)}\\times100 = {g(ex)}\\%$ (وهو نفسه فائض الأكسجين).'],
  order='asc'))

# ---- 202: الكتلة المحترقة من كثافة الغاز المتبقي ----
def burned(Vair, Mb, ratio, Mmet):
    y = (Mb - 28)/4; n2 = 0.79*Vair; r = n2*y/(1 - y); used = 0.21*Vair - r
    return y, r, used, used/VS*ratio*Mmet
y, r, used, m = burned(1.5, 14.30*2, 2, 40)
L.append(XQ('202-A',
  ('سُخّنت عينة كالسيوم في أنبوب مغلق يحتوي 1.500 dm³ من الهواء في الظروف القياسية حتى توقف التفاعل (2 Ca + O₂ → 2 CaO). الكثافة النسبية للغاز المتبقي إلى الهيدروجين 14.30.',
   'A calcium sample was heated in a closed tube containing 1.500 dm³ of air in standard state until reaction stopped (2 Ca + O₂ → 2 CaO). The relative density of the remaining gas referred to hydrogen is 14.30.'),
  ('ما كتلة الكالسيوم الذي احترق؟', 'What mass of calcium was burned?'),
  f'{g(m)} g',
  [(f'{g(burned(1.5, 14.30*2, 1, 40)[3])} g', 'أُخذت نسبة Ca : O₂ = 1 : 1 بدل 2 : 1.'),
   (f'{g(used/VN*2*40)} g', 'حُوّل حجم الأكسجين المستهلك إلى مولات بالحجم المولاري العادي 22.41 dm³/mol.'),
   (f'{g((0.315 - 0.15*1.5)/VS*2*40)} g', 'افترض أن حجم الغاز بقي 1.500 dm³ فحُسب O₂ المتبقي $0.15\\times1.500$.')],
  ['$\\bar{M} = 14.30\\times2 = 28.60\\ \\text{g/mol}$، والغاز المتبقي O₂ وN₂ فقط: $32y + 28(1 - y) = 28.60$ ⇒ $y(\\text{O}_2) = 0.150$.',
   f'N₂ لا يتغير: $0.79\\times1.500 = {g(0.79*1.5)}\\ \\text{{dm}}^3$ وهو 85.0% من الغاز المتبقي، فـ O₂ المتبقي $= {g(r)}\\ \\text{{dm}}^3$.',
   f'O₂ المستهلك $= 0.315 - {g(r)} = {g(used)}\\ \\text{{dm}}^3 = {g(used/VS)}\\ \\text{{mol}}$.',
   f'$n(\\text{{Ca}}) = 2\\times{g(used/VS)} = {g(2*used/VS)}\\ \\text{{mol}}$، و$m = {g(m)}\\ \\text{{g}}$.'],
  order='asc'))

y, r, used, m = burned(0.85, 1.1494*VS, 2, 24)
L.append(XQ('202-B',
  ('في مختبر جامعي أُحرق شريط مغنيسيوم في دورق يحتوي 850.0 cm³ من الهواء في الظروف القياسية. بعد التفاعل كانت كثافة الغاز المتبقي 1.1494 g/dm³ في الظروف القياسية.',
   'In a university laboratory a magnesium ribbon was burned in a flask containing 850.0 cm³ of air in standard state. After the reaction the density of the remaining gas was 1.1494 g/dm³ in standard state.'),
  ('ما النسبة الحجمية للأكسجين في الغاز المتبقي، وما كتلة المغنيسيوم الذي احترق؟', 'What is the percentage by volume of oxygen in the remaining gas, and what mass of magnesium was burned?'),
  P(f'O₂ {g(y*100)}%', f'{g(m)} g'),
  [(P(f'O₂ {g(y*100)}%', f'{g(burned(0.85, 1.1494*VS, 1, 24)[3])} g'), 'أُخذت نسبة Mg : O₂ = 1 : 1 بدل 2 : 1.'),
   (P(f'O₂ {g(y*100)}%', f'{g((0.21*0.85 - y*0.85)/VS*2*24)} g'), 'افترض أن حجم الغاز بقي 850.0 cm³ بعد الاحتراق.'),
   (P(f'O₂ {g(y*100)}%', f'{g(0.21*0.85/VS*2*24)} g'), 'اعتُبر أكسجين الهواء كله مستهلكًا، مع أن الغاز المتبقي ما زال فيه أكسجين.')],
  [f'$\\bar{{M}} = 1.1494\\times24.5 = {g(1.1494*VS, 4)}\\ \\text{{g/mol}}$ ⇒ $32y + 28(1 - y) = {g(1.1494*VS, 4)}$ ⇒ $y(\\text{{O}}_2) = {g(y)}$.',
   f'N₂: $0.79\\times850.0 = {g(0.79*850, 4)}\\ \\text{{cm}}^3$ وهو ${g(100 - y*100)}\\%$ من الغاز المتبقي، فـ O₂ المتبقي $= {g(r*1000)}\\ \\text{{cm}}^3$.',
   f'O₂ المستهلك $= {g(0.21*850, 4)} - {g(r*1000)} = {g(used*1000)}\\ \\text{{cm}}^3$، أي ${g(used/VS)}\\ \\text{{mol}}$.',
   f'$n(\\text{{Mg}}) = 2\\times{g(used/VS)} = {g(2*used/VS)}\\ \\text{{mol}}$، و$m = {g(m)}\\ \\text{{g}}$.'],
  order='asc'))

write('../questions/2-2.json', 'مسائل مخاليط الغازات 1', L)
