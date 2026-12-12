# الجزء 2، الدرس 10: مسائل الغازات ومخاليطها (258–263) بأسلوب السؤال المطوَّر
from qlib import *
from figlib import flow_png
VS, VN = 24.5, 22.41
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'

# ---- 258 (A+B) ----
L.append(XQ('258',
  ('في مختبر لتحليل الوقود الصلب أُحرقت عينة من الكربون في الهواء، ومُرّر الغاز الناتج في محلول NaOH فزادت كتلته 5.50 g. وفي تجربة ثانية أُحرقت عينة كبريت فزادت كتلة محلول NaOH بمقدار 2.56 g.',
   'In a solid-fuel laboratory a carbon sample was burned in air and the gas formed passed through NaOH solution, whose mass increased by 5.50 g. In a second run a sulfur sample was burned and the NaOH solution gained 2.56 g.'),
  ('ما كتلة الكربون وكتلة الكبريت المحترقين؟', 'What masses of carbon and sulfur were burned?'),
  P('C: 1.50 g', 'S: 1.28 g'),
  [(P('C: 5.50 g', 'S: 2.56 g'), 'عُدّت زيادة كتلة المحلول كتلةَ العنصر نفسه، وهي كتلة الأكسيد الممتص.'),
   (P('C: 1.50 g', 'S: 0.853 g'), 'افتُرض أن الكبريت يحترق إلى SO₃ (M = 80).'),
   (P('C: 2.36 g', 'S: 1.28 g'), 'افتُرض أن الكربون يحترق إلى CO (M = 28) والممتص CO.')],
  ['NaOH يمتص الأكسيد الحمضي، فزيادة الكتلة = كتلة CO₂ أو SO₂ (النيتروجين والأكسجين لا يُمتصان).',
   '$n(\\text{CO}_2) = 5.50/44 = 0.125\\ \\text{mol}$ ⇒ $m(\\text{C}) = 0.125\\times12 = 1.50\\ \\text{g}$.',
   '$n(\\text{SO}_2) = 2.56/64 = 0.0400\\ \\text{mol}$ ⇒ $m(\\text{S}) = 0.0400\\times32 = 1.28\\ \\text{g}$.'],
  diff='متوسط', order='asc'))

# ---- 259 (A+B) ----
mMg = 0.5/VS*2*24; mNa = 0.25/VN*2*23
L.append(XQ('259',
  ('في عرض عملي: (1) أُحرق شريط مغنيسيوم في 1.00 dm³ من الأكسجين (ظروف قياسية) فصار حجم الغاز نصف الأصلي، (2) أُحرق الصوديوم في 1.000 dm³ من الكلور (ظروف عادية) فصار حجم الغاز ثلاثة أرباع الأصلي (كل حجم في ظروفه نفسها).',
   'In a demonstration: (1) a magnesium ribbon was burned in 1.00 dm³ oxygen (standard state) and the gas volume fell to half; (2) sodium was burned in 1.000 dm³ chlorine (normal state) and the gas volume fell to three-quarters (each volume in its own state).'),
  ('ما كتلة المغنيسيوم وكتلة الصوديوم المتفاعلين؟', 'What masses of magnesium and sodium reacted?'),
  P(f'Mg: {g(mMg)} g', f'Na: {g(mNa)} g'),
  [(P(f'Mg: {g(mMg/2)} g', f'Na: {g(mNa/2)} g'), 'أُخذت نسبة الفلز إلى الغاز 1 : 1 (والصحيح 2 Mg + O₂ و2 Na + Cl₂).'),
   (P(f'Mg: {g(0.5/VN*2*24)} g', f'Na: {g(0.25/VS*2*23)} g'), 'بُدّل الحجمان المولاريان بين التجربتين.'),
   (P(f'Mg: {g(mMg)} g', f'Na: {g(0.75/VN*2*23)} g'), 'عُدّ الحجم المتبقي (0.75) حجمَ الكلور المتفاعل.')],
  ['الناتجان MgO وNaCl صلبان، فنقص حجم الغاز = حجم الغاز المتفاعل.',
   f'(1) $V(\\text{{O}}_2) = 0.500\\ \\text{{dm}}^3$ ⇒ $n = 0.500/24.5 = {g(0.5/VS)}$؛ 2 Mg + O₂ → 2 MgO ⇒ $m = 2\\times{g(0.5/VS)}\\times24 = {g(mMg)}\\ \\text{{g}}$.',
   f'(2) $V(\\text{{Cl}}_2) = 0.250\\ \\text{{dm}}^3$ ⇒ $n = 0.250/22.41 = {g(0.25/VN)}$؛ 2 Na + Cl₂ → 2 NaCl ⇒ $m = {g(mNa)}\\ \\text{{g}}$.'],
  diff='متوسط', order='asc'))

# ---- 260-A ----
n0 = 1/VS; x = n0/20.5
L.append(XQ('260-A',
  ('في تجربة لاختبار وقود السيارات أُحرق الأوكتان (C₈H₁₈) في 1.000 dm³ من الأكسجين في الظروف القياسية. بعد التفاعل تساوى عدد جزيئات الأكسجين وجزيئات CO₂.',
   'In a motor-fuel test octane (C₈H₁₈) was burned in 1.000 dm³ oxygen in standard state. After the reaction the numbers of oxygen and carbon dioxide molecules were equal.'),
  ('ما كتلة الأوكتان المحترق، وما تركيب الغاز الساخن (وفيه بخار الماء)؟', 'What mass of octane was burned, and what is the composition of the hot gas (including water vapour)?'),
  P(f'{g(x*114)} g', 'O₂ 32.0% · CO₂ 32.0% · H₂O 36.0%'),
  [(P(f'{g(n0/16*114)} g', 'O₂ 32.0% · CO₂ 32.0% · H₂O 36.0%'), 'أُخذ الأكسجين المتبقي مساويًا لـ CO₂ مع معامل O₂ يساوي 8 بدل 12.5.'),
   (P(f'{g(x*114)} g', 'O₂ 50.0% · CO₂ 50.0%'), 'أُهمل بخار الماء والمطلوب تركيب الغاز الساخن.'),
   (P(f'{g(n0/12.5*114)} g', 'O₂ 0% · CO₂ 47.1% · H₂O 52.9%'), 'افتُرض أن الأكسجين كله احترق.')],
  ['C₈H₁₈ + 12.5 O₂ → 8 CO₂ + 9 H₂O.',
   f'$n_0(\\text{{O}}_2) = 1.000/24.5 = {g(n0)}$؛ لـ $x$ mol أوكتان: O₂ المتبقي $= {g(n0)} - 12.5x = 8x$ ⇒ $x = {g(n0)}/20.5 = {g(x)}\\ \\text{{mol}}$.',
   f'$m = {g(x)}\\times114 = {g(x*114)}\\ \\text{{g}}$.',
   'الغاز الساخن: O₂ $8x$، CO₂ $8x$، H₂O $9x$ (المجموع $25x$) ⇒ 32.0%، 32.0%، 36.0%.'],
  order='asc'))

# ---- 260-B ----
n0 = 5/VN; x = n0/27
L.append(XQ('260-B',
  ('أُحرق الهكسان الحلقي (C₆H₁₂) في 5.000 dm³ من الأكسجين في الظروف العادية. بعد التفاعل كان عدد جزيئات الأكسجين ثلاثة أضعاف عدد جزيئات CO₂.',
   'Cyclohexane (C₆H₁₂) was burned in 5.000 dm³ oxygen in normal state. After the reaction the number of oxygen molecules was three times that of carbon dioxide molecules.'),
  ('ما كتلة الهكسان الحلقي، وما تركيب الغاز الساخن؟', 'What mass of cyclohexane was burned, and what is the composition of the hot gas?'),
  P(f'{g(x*84)} g', 'O₂ 60.0% · CO₂ 20.0% · H₂O 20.0%'),
  [(P(f'{g(n0/15*84)} g', 'O₂ 60.0% · CO₂ 20.0% · H₂O 20.0%'), 'عُدّ الأكسجين المتبقي ثلاثة أضعاف الهكسان الحلقي لا ثلاثة أضعاف CO₂ (6x).'),
   (P(f'{g(x*84)} g', 'O₂ 75.0% · CO₂ 25.0%'), 'أُهمل بخار الماء.'),
   (P(f'{g(5/VS/27*84)} g', 'O₂ 60.0% · CO₂ 20.0% · H₂O 20.0%'), 'استُعمل الحجم المولاري القياسي 24.5 dm³/mol.')],
  ['C₆H₁₂ + 9 O₂ → 6 CO₂ + 6 H₂O.',
   f'$n_0 = 5.000/22.41 = {g(n0)}$؛ O₂ المتبقي $= {g(n0)} - 9x = 3\\times6x$ ⇒ $x = {g(n0)}/27 = {g(x)}\\ \\text{{mol}}$ ⇒ $m = {g(x*84)}\\ \\text{{g}}$.',
   'الغاز الساخن: O₂ $18x$، CO₂ $6x$، H₂O $6x$ ⇒ 60.0%، 20.0%، 20.0%.'],
  order='asc'))

# ---- 261-A ----
n0 = 1/VS; x = (32 - 30.34)*n0/(30.34*4.5 - 114)
L.append(XQ('261-A',
  ('أُحرق الأوكتان في 1.000 dm³ من الأكسجين في الظروف القياسية، فكانت الكتلة المولية المتوسطة للغاز الساخن (وفيه بخار الماء) 30.34 g/mol.',
   'Octane was burned in 1.000 dm³ oxygen in standard state; the average molar mass of the hot gas (including water vapour) was 30.34 g/mol.'),
  ('ما كتلة الأوكتان المحترق؟', 'What mass of octane was burned?'),
  f'{g(x*114)} g',
  [(f'{g((32 - 30.34)*n0/(30.34*8.5 - 114)*114)} g', 'حُسبت زيادة عدد مولات الغاز 8.5 لكل mol أوكتان بدل $8 + 9 - 12.5 = 4.5$.'),
   (f'{g((32 - 30.34)*n0/30.34*114)} g', 'افتُرض أن عدد المولات لا يتغير فنُسب نقص الكتلة المولية إلى الكتلة وحدها.'),
   (f'{g((32 - 30.34)*(1/VN)/(30.34*4.5 - 114)*114)} g', 'استُعمل الحجم المولاري العادي 22.41 dm³/mol.')],
  ['C₈H₁₈ + 12.5 O₂ → 8 CO₂ + 9 H₂O: لكل $x$ mol أوكتان يزيد عدد مولات الغاز بـ $(8 + 9 - 12.5)x = 4.5x$، وتزيد كتلة الغاز بكتلة الأوكتان $114x$.',
   f'$n_0 = 1.000/24.5 = {g(n0)}$: $\\dfrac{{32n_0 + 114x}}{{n_0 + 4.5x}} = 30.34$ ⇒ $1.66n_0 = 22.53x$ ⇒ $x = {g(x)}\\ \\text{{mol}}$.',
   f'$m = {g(x)}\\times114 = {g(x*114)}\\ \\text{{g}}$ (والأكسجين يكفي: $12.5x = {g(12.5*x)} < {g(n0)}$).'],
  order='asc'))

# ---- 261-B ----
n0 = 1/VN; x = (34.27 - 32)*n0/(78 - 34.27*1.5)
L.append(XQ('261-B',
  ('أُحرق البنزين (C₆H₆) احتراقًا تامًا في 1.000 dm³ من الأكسجين في الظروف العادية، فكانت الكتلة المولية المتوسطة للغاز الساخن (وفيه بخار الماء) 34.27 g/mol.',
   'Benzene (C₆H₆) was burned completely in 1.000 dm³ oxygen in normal state; the average molar mass of the hot gas (including water vapour) was 34.27 g/mol.'),
  ('ما كتلة البنزين المحترق؟', 'What mass of benzene was burned?'),
  f'{g(x*78)} g',
  [(f'{g((34.27 - 32)*n0/78*78)} g', 'افتُرض أن عدد المولات لا يتغير.'),
   (f'{g((34.27 - 32)*n0/(78 - 34.27*0.5)*78)} g', 'حُسبت زيادة المولات بمعامل خطأ (0.5 بدل 1.5 لكل mol بنزين).'),
   (f'{g((34.27 - 32)*(1/VS)/(78 - 34.27*1.5)*78)} g', 'استُعمل الحجم المولاري القياسي 24.5 dm³/mol.')],
  ['C₆H₆ + 7.5 O₂ → 6 CO₂ + 3 H₂O: يزيد عدد مولات الغاز $1.5x$، وتزيد الكتلة $78x$.',
   f'$n_0 = 1.000/22.41 = {g(n0)}$: $\\dfrac{{32n_0 + 78x}}{{n_0 + 1.5x}} = 34.27$ ⇒ $26.6x = 2.27n_0$ ⇒ $x = {g(x)}\\ \\text{{mol}}$.',
   f'$m = {g(x)}\\times78 = {g(x*78)}\\ \\text{{g}}$.'],
  order='asc'))

# ---- 262-A (شكل) ----
FIG = '2-10-glowing-carbon.png'
flow_png(IMGDIR + FIG, [['In', 'hot O₂'], ['Glowing carbon', '10.00 kg C'], ['Out (no O₂)', '1.000 m³', 'm = 1.2245 kg', '(25 °C, 101 kPa)']], ['', ''], H=460)
n = 1000/VS; Mb = 1224.5/n; y = (Mb - 28)/16
L.append(XQ('262-A',
  ('في مولّد غاز صناعي يُمرَّر أكسجين ساخن على 10.00 kg من الفحم المتوهج. يبيّن الشكل بيانات الغاز الخارج، وليس فيه أكسجين.',
   'In an industrial gas generator hot oxygen is passed over 10.00 kg of glowing carbon. The figure gives data for the leaving gas, which contains no oxygen.'),
  ('ما تركيب الغاز الخارج، وما النسبة المئوية للكربون الذي تأكسد؟', 'What is the composition of the leaving gas, and what percentage of the carbon was oxidised?'),
  P(f'CO {pc(1 - y)}', f'CO₂ {pc(y)}', f'{g(n*12/100)}%'),
  [(P(f'CO {pc(y)}', f'CO₂ {pc(1 - y)}', f'{g(n*12/100)}%'), 'بُدّل CO وCO₂.'),
   (P('CO₂ 100%', f'{g(n*12/100)}%'), 'افتُرض أن الكربون يتأكسد إلى CO₂ فقط، والكتلة المولية 30.0 g/mol أقل من 44.'),
   (P(f'CO {pc(1 - y)}', f'CO₂ {pc(y)}', f'{g(n*(1 - y)*12/100)}%'), 'حُسب الكربون المتأكسد من CO وحده.')],
  [f'$n = 1000/24.5 = {g(n, 4)}\\ \\text{{mol}}$، و$\\bar{{M}} = 1224.5/{g(n, 4)} = {g(Mb)}\\ \\text{{g/mol}}$ (بين 28 و44: خليط CO وCO₂).',
   f'$28(1 - y) + 44y = {g(Mb)}$ ⇒ $y(\\text{{CO}}_2) = {g(y)}$.',
   f'كل جزيء (CO أو CO₂) فيه ذرة C واحدة ⇒ $n(\\text{{C}}) = {g(n, 4)}$، $m = {g(n*12/1000, 3)}\\ \\text{{kg}}$ أي ${g(n*12/100)}\\%$ من 10.00 kg.'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'مخطط: أكسجين ساخن يدخل إلى 10.00 kg من الكربون المتوهج، ويخرج غاز بلا أكسجين حجمه 1.000 m³ وكتلته 1.2245 kg في الظروف القياسية'}],
  kind='تحليل'))

# ---- 262-B ----
nH = 50/VS; c = (33.06 - 2*nH)/71
L.append(XQ('262-B',
  ('يُدخَل الكلور عبر أنبوب رفيع إلى خزان سعته 50 dm³ مملوء بالهيدروجين في الظروف القياسية فيحترق فيه. بعد مدة أُوقف تدفق الكلور، فكانت كتلة الغاز في الخزان 33.06 g.',
   'Chlorine is led through a thin pipe into a 50 dm³ tank filled with hydrogen in standard state and burns there. After a while the chlorine flow was stopped; the mass of gas in the tank was then 33.06 g.'),
  ('ما تركيب الغاز في الخزان، وما حجم الكلور المُدخَل في الظروف القياسية؟', 'What is the composition of the gas in the tank, and what volume of chlorine was led in (standard state)?'),
  P(f'H₂ {pc((nH - c)/(nH + c))}', f'HCl {pc(2*c/(nH + c))}', f'{g(c*VS)} dm³'),
  [(P(f'H₂ {pc((nH - c)/nH)}', f'HCl {pc(2*c/nH)}', f'{g(c*VS)} dm³'), 'نُسبت الكميات إلى كمية H₂ الابتدائية بدل الكمية الكلية بعد التفاعل.'),
   (P(f'H₂ {pc((nH - (33.06 - 2*nH)/73)/(nH + (33.06 - 2*nH)/73))}', f'HCl {pc(2*(33.06 - 2*nH)/73/(nH + (33.06 - 2*nH)/73))}', f'{g((33.06 - 2*nH)/73*VS)} dm³'), 'قُسمت زيادة الكتلة على 73 (كتلة 2 HCl) بدل 71 (كتلة Cl₂ المضاف).'),
   (P('Cl₂ فائض · excess Cl₂', f'{g(c*VS)} dm³'), 'لو بقي كلور فائض لكانت الكتلة أكبر من 145 g؛ الكتلة 33.06 g تدل على فائض H₂.')],
  [f'$n(\\text{{H}}_2) = 50/24.5 = {g(nH, 4)}\\ \\text{{mol}}$ ($m = {g(2*nH, 4)}\\ \\text{{g}}$).',
   f'كل mol Cl₂ مضاف يزيد الكتلة 71 g (H₂ + Cl₂ → 2 HCl): $c = (33.06 - {g(2*nH, 4)})/71 = {g(c)}\\ \\text{{mol}}$ = ${g(c*VS)}\\ \\text{{dm}}^3$.',
   f'الغاز: H₂ ${g(nH - c)}$ وHCl ${g(2*c)}$ ⇒ H₂ ${pc((nH - c)/(nH + c))}$ وHCl ${pc(2*c/(nH + c))}$.'],
  order='shuffle'))

# ---- 263-A ----
n0 = 1000/VS; nC = 49/12; nf = 1500/VS; a = nf - n0 - nC; r = n0 - nC - a
L.append(XQ('263-A',
  ('في وحدة لإنتاج الأسيتيلين بالانحلال الحراري للميثان، عولج 1.000 m³ من الميثان (ظروف قياسية) فترسب 49 g من السخام على جدران الجهاز، وصار حجم الغاز 1.500 m³ (ظروف قياسية) وفيه CH₄ وH₂ وC₂H₂.',
   'In a unit producing acetylene by methane pyrolysis, 1.000 m³ methane (standard state) was treated; 49 g of soot deposited on the walls, and the gas became 1.500 m³ (standard state) containing CH₄, H₂ and C₂H₂.'),
  ('ما نسبة الميثان الذي تفكك إلى عناصره، والذي تحول إلى أسيتيلين، والذي بقي؟', 'What percentage of methane decomposed to its elements, turned into acetylene, and stayed intact?'),
  P(f'عناصر · elements {pc(nC/n0)}', f'C₂H₂ {pc(a/n0)}', f'بقي · intact {pc(r/n0)}'),
  [(P(f'عناصر · elements {pc(nC/n0)}', f'C₂H₂ {pc(a/2/n0)}', f'بقي · intact {pc((n0 - nC - a/2)/n0)}'), 'عُدّ كل جزيء C₂H₂ من جزيء ميثان واحد (والصحيح من جزيئين).'),
   (P(f'عناصر · elements {pc(nC/n0)}', f'C₂H₂ {pc(0.5)}', f'بقي · intact {pc(1 - 0.5 - nC/n0)}'), 'عُدّت زيادة الحجم (50%) كلها من تكوّن الأسيتيلين.'),
   (P(f'عناصر · elements {pc(nC*VN/1000)}', f'C₂H₂ {pc((1500/VN - 1000/VN - nC)/(1000/VN))}', f'بقي · intact {pc(1 - nC*VN/1000 - (1500/VN - 1000/VN - nC)/(1000/VN))}'), 'استُعمل الحجم المولاري العادي 22.41 dm³/mol.')],
  [f'$n_0 = 1000/24.5 = {g(n0, 4)}$، و$n(\\text{{C}}) = 49/12 = {g(nC)}$، و$n_\\text{{نهائي}} = 1500/24.5 = {g(nf, 4)}\\ \\text{{mol}}$.',
   'CH₄ → C + 2 H₂ (زيادة 1 mol غاز لكل CH₄)، و2 CH₄ → C₂H₂ + 3 H₂ (زيادة 1 mol لكل CH₄ أيضًا).',
   f'الزيادة الكلية $= {g(nf - n0, 4)} = d + a$ مع $d = {g(nC)}$ ⇒ $a = {g(a, 4)}$، والباقي $r = {g(r, 4)}$.',
   f'النسب: ${pc(nC/n0)}$ إلى عناصر، ${pc(a/n0)}$ إلى أسيتيلين، ${pc(r/n0)}$ بقي.'],
  stimulus={'headers': ['القياس · Measurement', 'القيمة · Value'],
            'rows': [['الميثان المُدخل · methane fed', '1.000 m³ (25 °C)'], ['السخام · soot', '49 g'], ['الغاز الخارج · gas out', '1.500 m³ (25 °C)']]}))

# ---- 263-B ----
V = 2000/2.2; acet = 2*0.12*V; left = 0.10*V; elem = 500 - left - acet; soot = elem/VN*12
L.append(XQ('263-B',
  ('في فرن كهربائي فُكك 500 m³ من الميثان. تركيب الغاز الخارج: 12% أسيتيلين و10% ميثان و78% هيدروجين بالحجم (كل الحجوم في الظروف العادية).',
   'In an electric furnace 500 m³ of methane was decomposed. The leaving gas is 12% acetylene, 10% methane and 78% hydrogen by volume (all volumes in normal state).'),
  ('ما حجم الغاز الخارج، وما كتلة السخام المترسب؟', 'What is the volume of the leaving gas, and the mass of soot deposited?'),
  P(f'{g(V)} m³', f'{g(soot)} kg'),
  [(P('500 m³', f'{g((500 - 50 - 120)/VN*12)} kg'), 'افتُرض أن الحجم لا يتغير بالتفكك.'),
   (P(f'{g(V)} m³', f'{g((500 - left - acet/2)/VN*12)} kg'), 'عُدّ كل جزيء C₂H₂ من جزيء ميثان واحد.'),
   (P(f'{g(V)} m³', f'{g(elem/VS*12)} kg'), 'استُعمل الحجم المولاري القياسي والتجربة في الظروف العادية.')],
  ['توازن الهيدروجين (لا يرسب منه شيء): $4\\times500 = 4(0.10V) + 2(0.12V) + 2(0.78V) = 2.2V$.',
   f'$V = {g(V)}\\ \\text{{m}}^3$؛ الميثان الباقي ${g(left)}$، والمتحول إلى أسيتيلين $2\\times0.12V = {g(acet)}\\ \\text{{m}}^3$.',
   f'المتفكك إلى عناصره $= 500 - {g(left)} - {g(acet)} = {g(elem)}\\ \\text{{m}}^3$.',
   f'السخام: $n = {g(elem*1000)}/22.41 = {g(elem*1000/VN)}\\ \\text{{mol}}$ ⇒ $m = {g(soot)}\\ \\text{{kg}}$.'],
  order='asc'))

write('../questions/2-10.json', 'مسائل الغازات ومخاليطها', L)
