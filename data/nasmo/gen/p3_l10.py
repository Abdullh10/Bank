# الجزء 3، الدروس 10 و11: اختبر نفسك VI وVII (الصيغ) بأسلوب السؤال المطوَّر
from qlib import *
from figlib import flow_png
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'
VS, VN = 24.5, 22.41

# ======== اختبر نفسك VI ========
L = []
L.append(XQ('CY VI-1',
  ('في مختبر لتحليل البروتينات وُجد أن حمضًا أمينيًا ناتجًا عن تحلل بروتين فيه 36.1% كربونًا و10.5% نيتروجينًا و48.1% أكسجينًا بالكتلة، والباقي هيدروجين.',
   'In a protein-analysis laboratory an amino acid from a protein was found to contain 36.1 w/w% carbon, 10.5 w/w% nitrogen and 48.1 w/w% oxygen, the rest being hydrogen.'),
  ('ما صيغته الأولية، وما الحمض الأميني المرجح؟', 'What is its empirical formula, and which amino acid is it likely to be?'),
  P('C₄H₇NO₄', 'حمض الأسبارتيك · aspartic acid'),
  [(P('C₄H₇NO₄', 'الجلايسين · glycine'), 'الجلايسين C₂H₅NO₂ فيه 32.0% كربونًا و42.6% أكسجينًا.'),
   (P('C₂H₄NO₂', 'حمض الأسبارتيك · aspartic acid'), 'قُسم كل شيء على 2 بعد الحساب، وC₄H₇NO₄ لا تقبل القسمة (7 H و1 N).'),
   (P('C₄H₇NO₂', 'حمض الأسبارتيك · aspartic acid'), 'قُسمت كتلة الأكسجين على 32 (O₂) بدل 16.')],
  ['H $= 100 - 36.1 - 10.5 - 48.1 = 5.3\\%$. لكل 100 g: C $3.01$، N $0.750$، O $3.01$، H $5.3$.',
   'القسمة على 0.750: C 4.01، H 7.07، N 1، O 4.01 ⇒ C₄H₇NO₄ ($M = 133$).',
   'حمض أميني فيه مجموعتا كربوكسيل: HOOC–CH₂–CH(NH₂)–COOH (حمض الأسبارتيك).'],
  kind='استنتاج', diff='متوسط'))

M = 160/1.905
L.append(XQ('CY VI-2',
  ('عند إضافة البروم إلى ألكين أحادي زادت كتلة المركّب بنسبة 190.5%. ليس للألكين متصاوغ cis/trans، ومشتقه البروميّ غير كيرالي.',
   'During bromine addition to a mono-olefin the mass of the compound increased by 190.5%. The olefin has no cis–trans isomer, and its bromine derivative is achiral.'),
  ('ما الألكينات التي تحقق الشرطين؟', 'Which olefins satisfy both conditions?'),
  P('2,3-ثنائي ميثيل بيوت-2-ين', '2-إيثيل بيوت-1-ين'),
  [(P('2,3-ثنائي ميثيل بيوت-2-ين', 'فقط · only'), 'للـ 2-إيثيل بيوت-1-ين ناتج غير كيرالي أيضًا (ذرة الكربون الثانية تحمل مجموعتي إيثيل)، فالحلان صحيحان.'),
   (P('هكس-1-ين', '2-إيثيل بيوت-1-ين'), 'ناتج الهكس-1-ين (1,2-ثنائي بروموهكسان) كيرالي.'),
   (P('2,3-ثنائي ميثيل بيوت-2-ين', '2-ميثيل بنت-2-ين'), 'ناتج 2-ميثيل بنت-2-ين (2,3-ثنائي برومو-2-ميثيل بنتان) فيه مركز كيرالي عند ذرة الكربون الثالثة.')],
  [f'الزيادة = كتلة Br₂: $160/M = 1.905$ ⇒ $M = {g(M, 3)}$ ⇒ C₆H₁₂.',
   'المتصاوغات بلا cis/trans: هكس-1-ين، 2-ميثيل بنت-1-ين، 2-ميثيل بنت-2-ين، 2,3-ثنائي ميثيل بيوت-1-ين و-2-ين، 3,3-ثنائي ميثيل بيوت-1-ين، 2-إيثيل بيوت-1-ين، 3- و4-ميثيل بنت-1-ين.',
   'الناتج غير كيرالي فقط في: (CH₃)₂CBr–CBr(CH₃)₂ و(C₂H₅)₂CBr–CH₂Br.'],
  kind='استنتاج'))

dens = 50/VN
L.append(XQ('CY VI-4',
  ('في خليط غازي من هيدروكربونين مفتوحَي السلسلة تساوي النسبة الكتلية لكل مكوّن عدديًا كتلته المولية، ونسبة الكتلتين المولتين 1.38 : 1.00. ثم أُضيف إلى الخليط حجم مساوٍ له من الهيدروجين بوجود حفاز البلاتين.',
   'In a gas mixture of two open-chain hydrocarbons the mass percentage of each component equals numerically its molar mass, and the ratio of the two molar masses is 1.38 : 1.00. The same volume of hydrogen was then added in the presence of a platinum catalyst.'),
  ('ما الهيدروكربونان وتركيب الخليط بالحجم، وكثافته عند 0 °C والضغط القياسي، وتغير الحجم بعد الهدرجة؟', 'Which hydrocarbons make up the mixture and in what volume ratio, what is its density at 0 °C and standard pressure, and what is the volume change after hydrogenation?'),
  P('C₄H₁₀ 50% · C₃H₆ 50%', f'{g(dens, 4)} g/dm³', 'نقص 25% من حجم الخليط مع الهيدروجين · −25%'),
  [(P('C₄H₁₀ 58% · C₃H₆ 42%', f'{g(dens, 4)} g/dm³', 'نقص 25% · −25%'), 'النسب الكتلية 58% و42% لا الحجمية؛ كميتا المادة متساويتان (0.01 mol لكل منهما).'),
   (P('C₄H₁₀ 50% · C₃H₆ 50%', f'{g(50/VS, 4)} g/dm³', 'نقص 25% · −25%'), 'استُعمل الحجم المولاري 24.5 والمطلوب 0 °C.'),
   (P('C₄H₁₀ 50% · C₃H₆ 50%', f'{g(dens, 4)} g/dm³', 'نقص 50% · −50%'), 'نُسب النقص (0.5 حجم) إلى حجم الخليط الهيدروكربوني وحده، والمطلوب نسبته إلى الخليط بعد إضافة الهيدروجين (2 حجم).')],
  ['$M_1 + M_2 = 100$ و$M_1/M_2 = 1.38$ ⇒ $M_2 = 42$ (C₃H₆) و$M_1 = 58$ (C₄H₁₀).',
   f'لكل 100 g: $58/58 = 1$ mol و$42/42 = 1$ mol ⇒ 50% لكل منهما؛ $\\bar{{M}} = 50$ ⇒ $\\rho = 50/22.41 = {g(dens, 4)}\\ \\text{{g/dm}}^3$.',
   'C₃H₆ + H₂ → C₃H₈: من 2 حجم (1 خليط + 1 H₂) يُستهلك 0.5 من كل منهما ⇒ يبقى 1.5 ⇒ النقص 25%.'],
  kind='تحليل'))

c = 1.392/VS; w = 1.227/18
FIG = '3-10-pentanol-sequence.png'
flow_png(IMGDIR + FIG, [['A₁', 'C₅H₁₂O'], ['B₁', '−H₂O'], ['A₂', '+H₂O'], ['B₂', '−H₂O'], ['A₃', '+H₂O']], ['', '', '', ''], H=420)
L.append(XQ('CY VI-5',
  ('مركّب أكسجيني كتلته المولية 88 g/mol: احتراق 1.00 g منه أعطى 1.392 dm³ من CO₂ (ظروف قياسية) و1.227 g من الماء، وهو قليل الذوبان في الماء ويطلق الهيدروجين مع الصوديوم. يدخل المركّب A₁ في سلسلة التفاعلات في الشكل (نزع الماء بحمض الكبريتيك المركز ثم إضافته)، حيث A₂ وA₃ متصاوغان بنائيان لـ A₁، وB₁ وB₂ متصاوغان بنائيان.',
   'An oxygen-containing organic compound has a molar mass of 88 g/mol: burning 1.00 g gave 1.392 dm³ CO₂ (standard state) and 1.227 g water; it is poorly soluble in water and evolves hydrogen with sodium. Compound A₁ takes part in the reaction sequence in the figure (dehydration with conc. H₂SO₄, then water addition); A₂ and A₃ are constitution isomers of A₁, and B₁ and B₂ are constitution isomers.'),
  ('ما A₁ وA₂ وA₃؟', 'What are A₁, A₂ and A₃?'),
  P('A₁ 3-ميثيل بيوتان-1-ول', 'A₂ 3-ميثيل بيوتان-2-ول', 'A₃ 2-ميثيل بيوتان-2-ول'),
  [(P('A₁ البنتان-1-ول', 'A₂ البنتان-2-ول', 'A₃ البنتان-3-ول'), 'من البنتان-1-ول: B₁ بنت-1-ين، A₂ البنتان-2-ول، ثم B₂ بنت-2-ين وإضافة الماء تعطي خليط البنتان-2-ول و-3-ول لا مركّبًا واحدًا؛ السلسلة ذات الناتج الوحيد تحتاج تفرعًا.'),
   (P('A₁ 3-ميثيل بيوتان-1-ول', 'A₂ 2-ميثيل بيوتان-2-ول', 'A₃ 3-ميثيل بيوتان-2-ول'), 'بُدّل A₂ وA₃: إضافة الماء إلى 3-ميثيل بيوت-1-ين تعطي (ماركوفنيكوف) الكحول الثانوي أولًا.'),
   (P('A₁ 2,2-ثنائي ميثيل بروبان-1-ول', 'A₂ 3-ميثيل بيوتان-2-ول', 'A₃ 2-ميثيل بيوتان-2-ول'), 'الكحول النيوبنتيلي لا ذرة هيدروجين على الكربون المجاور، فلا يُنزع منه الماء مباشرة إلى ألكين بالسلسلة نفسها.')],
  [f'$n = 1/88 = 0.01136$؛ CO₂ $= 1.392/24.5 = {g(c, 4)}$ ⇒ 5 C؛ H₂O $= {g(w, 4)}$ ⇒ 12 H ⇒ C₅H₁₂O؛ يتفاعل مع Na ⇒ بنتانول.',
   'A₁ (CH₃)₂CHCH₂CH₂OH → B₁ (CH₃)₂CHCH=CH₂ → A₂ (CH₃)₂CH–CH(OH)–CH₃ (ماركوفنيكوف).',
   'A₂ → B₂ (CH₃)₂C=CH–CH₃ (زايتسيف) → A₃ (CH₃)₂C(OH)–CH₂CH₃.'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'سلسلة تفاعلات: A1 (C5H12O) ينزع منه الماء إلى B1، ثم يضاف الماء إلى A2، ثم ينزع الماء إلى B2، ثم يضاف الماء إلى A3'}],
  kind='استنتاج',
  note='(اختبر نفسك VI-3 لم يُدرج: معطياته لا تكفي لتحديد الصيغة.)'))

write('../questions/3-10.json', 'اختبر نفسك VI', L)

# ======== اختبر نفسك VII ========
L = []
nH = 0.7206/VS
L.append(XQ('CY VII-1',
  ('1.00 g من ألكاين مفتوح السلسلة يضيف 720.6 cm³ من الهيدروجين في الظروف القياسية، ولا يطلق الهيدروجين مع الصوديوم ولو في محلول الأسيتون.',
   '1.00 g of an open-chain alkyne attaches 720.6 cm³ hydrogen in standard state, and does not evolve hydrogen with sodium, not even in acetone solution.'),
  ('ما الألكاين؟', 'Which alkyne is it?'),
  'pent-2-yne · بنت-2-اين CH₃–C≡C–CH₂–CH₃',
  [('pent-1-yne · بنت-1-اين', 'الألكاين الطرفي (≡C–H) يطلق الهيدروجين مع الصوديوم.'),
   ('3-methylbut-1-yne · 3-ميثيل بيوت-1-اين', 'ألكاين طرفي أيضًا يتفاعل مع الصوديوم.'),
   ('but-2-yne · بيوت-2-اين', 'البيوت-2-اين (54 g/mol) يضيف 907 cm³ من H₂ لكل 1.00 g لا 720.6.')],
  [f'$n(\\text{{H}}_2) = 0.7206/24.5 = {g(nH)}$؛ الألكاين يضيف 2 H₂ ⇒ $n = {g(nH/2)}$ ⇒ $M = 68$ ⇒ C₅H₈.',
   'لا يتفاعل مع Na ⇒ لا هيدروجين على الرابطة الثلاثية ⇒ داخلي: بنت-2-اين (الوحيد الداخلي من C₅H₈ المفتوح).'],
  kind='استنتاج', diff='متوسط'))

L.append(XQ('CY VII-2',
  ('مركّب فيه 24.7% كربونًا و73.2% كلورًا و2.1% هيدروجينًا بالكتلة، وله ثلاثة متصاوغات إجمالًا.',
   'A compound contains 24.7 w/w% carbon, 73.2 w/w% chlorine and 2.1 w/w% hydrogen. It has three isomers altogether.'),
  ('ما صيغته الأولية، وما المتصاوغات الثلاثة؟', 'What is its empirical formula, and what are the three structures?'),
  P('CHCl', '1,1-ثنائي كلوروإيثين · cis- و trans-1,2-ثنائي كلوروإيثين'),
  [(P('CHCl', '1,1- و1,2-ثنائي كلوروإيثان والكلوروإيثين'), 'هذه مركّبات بصيغ مختلفة (C₂H₄Cl₂ وC₂H₃Cl)، والمتصاوغات لها الصيغة الجزيئية نفسها C₂H₂Cl₂.'),
   (P('CH₂Cl', '1,1-ثنائي كلوروإيثين · cis- و trans-1,2-ثنائي كلوروإيثين'), 'قُرّبت نسبة H إلى 2 خطأً؛ $2.1/1 : 73.2/35.5 = 1 : 1$.'),
   (P('CHCl', 'ثلاثي كلوروبنزين بمواقعه الثلاثة · trichlorobenzenes'), 'C₆H₃Cl₃ صيغته الأولية C₂HCl لا CHCl.')],
  ['C $24.7/12 = 2.06$، Cl $73.2/35.5 = 2.06$، H $2.1$ ⇒ 1 : 1 : 1 ⇒ CHCl.',
   'C₂H₂Cl₂ (أصغر صيغة ممكنة) له ثلاثة متصاوغات: CH₂=CCl₂، وcis- وtrans-ClCH=CHCl.'],
  kind='استنتاج', diff='متوسط'))

M = 36.5/0.372
L.append(XQ('CY VII-3',
  ('ألكين مفتوح السلسلة كيرالي، وهو متصاوغ cis. عند إضافة HCl إليه يتكوّن خليط من مركّبات كيرالية، وتزداد كتلته بنسبة 37.2%.',
   'An open-chain, chiral cis-olefin attaches HCl giving a mixture of chiral compounds; the increase in mass during the addition is 37.2%.'),
  ('ما صيغته، ومثال على بنيته؟', 'What is its formula, and an example of its structure?'),
  P('C₇H₁₄', '(Z)-4-ميثيل هكس-2-ين · (Z)-4-methylhex-2-ene'),
  [(P('C₇H₁₄', '(Z)-هبت-2-ين · (Z)-hept-2-ene'), 'صيغته صحيحة لكنه غير كيرالي.'),
   (P('C₆H₁₂', '(Z)-3-ميثيل بنت-2-ين'), 'C₆H₁₂ يزيد بنسبة 43.5% لا 37.2%، وهو غير كيرالي.'),
   (P('C₇H₁₄', '3-ميثيل هكس-1-ين · 3-methylhex-1-ene'), 'كيرالي لكن ليس له شكل cis (الرابطة طرفية).')],
  [f'$36.5/M = 0.372$ ⇒ $M = {g(M, 3)}$ ⇒ C₇H₁₄.',
   'كيرالي وcis: CH₃–CH=CH–C*H(CH₃)–CH₂CH₃ بالشكل (Z).',
   'الإضافة تعطي 2-كلورو-4-ميثيل هكسان و3-كلورو-4-ميثيل هكسان، وكلاهما كيرالي (مركزان).'],
  kind='استنتاج'))

nAg = 2.4/108
L.append(XQ('CY VII-4',
  ('1.00 g من مركّب أكسجيني يرسّب 2.40 g من الفضة في تفاعل مرآة الفضة. كتلته المولية أقل من 100 g/mol، وفيه 53.3% أكسجينًا، ويذوب بسهولة في الماء ومحلوله متعادل.',
   '1.00 g of an oxygen-containing compound deposits 2.40 g silver in the silver mirror reaction. Its molar mass is below 100 g/mol, it contains 53.3 w/w% oxygen, dissolves readily in water and its solution is neutral.'),
  ('ما بنيته المرجحة؟', 'What can be its structural formula?'),
  'الجليسرألدهيد · glyceraldehyde HOCH₂–CH(OH)–CHO',
  [('حمض اللاكتيك · lactic acid', 'صيغته C₃H₆O₃ أيضًا، لكن محلوله حمضي ولا يعطي مرآة الفضة.'),
   ('الجلايكولألدهيد · HOCH₂CHO', 'كتلته 60 وفيه 53.3% أكسجينًا، لكن 1.00 g منه ترسّب 3.60 g من الفضة لا 2.40.'),
   ('الإيثانداي-آل (الجلايوكسال) · OHC–CHO', 'فيه مجموعتا ألدهيد (4 Ag) وكتلته 58، و1.00 g منه ترسّب 7.45 g من الفضة.')],
  [f'Ag $= 2.40/108 = {g(nAg)}$؛ بمجموعة ألدهيد واحدة (2 Ag): $n = {g(nAg/2)}$ ⇒ $M = 90$ (بمجموعتين تكون 180 > 100).',
   'O: $0.533\\times90 = 48$ ⇒ 3 O ⇒ C₃H₆O₃؛ متعادل وسهل الذوبان ⇒ ألدهيد ثنائي الهيدروكسيل: الجليسرألدهيد.'],
  kind='استنتاج'))

c = 0.7206/VS; w = 0.6176/18; mO = 0.5 - 12*c - 2*w
L.append(XQ('CY VII-5',
  ('أُحرق 500.0 mg من مركّب عضوي احتراقًا تامًا في الأكسجين، فنتج 720.6 cm³ من غاز في الظروف القياسية و617.6 mg من الماء. للمركّب أربعة أشكال فراغية لا يتحول أحدها إلى الآخر بالدوران حول الروابط.',
   '500.0 mg of an organic compound was burned completely in oxygen; the products were 720.6 cm³ of gas in standard state and 617.6 mg water. The compound has four different configurations that cannot be transformed into one another by conformational motions.'),
  ('ما صيغته الأولية، ومثال على بنيته؟', 'What is its empirical formula, and an example of its constitution?'),
  P('C₆H₁₄O', '3-ميثيل بنتان-2-ول · 3-methylpentan-2-ol'),
  [(P('C₆H₁₄O', 'الهكسان-2-ول · hexan-2-ol'), 'فيه مركز كيرالي واحد: شكلان فقط.'),
   (P('C₃H₇O', '3-ميثيل بنتان-2-ول · 3-methylpentan-2-ol'), 'قُسمت النسب على 2 خطأً، وC₃H₇O لا تمثل جزيئًا (عدد H فردي مع O فقط).'),
   (P('C₆H₁₄O', '2-ميثيل بنتان-3-ول · 2-methylpentan-3-ol'), 'صيغته صحيحة لكن فيه مركز كيرالي واحد (ذرة الكربون الثالثة)، فله شكلان فقط.')],
  [f'CO₂ $= 0.7206/24.5 = {g(c, 4)}$ mol (C $= {g(12*c, 4)}$ g)؛ H $= 2\\times0.6176/18 = {g(2*w, 4)}$ mol؛ O $= 0.5000 - {g(12*c, 4)} - {g(2*w, 4)} = {g(mO, 3)}$ g ⇒ ${g(mO/16, 3)}$ mol.',
   f'C : H : O $= {g(c/(mO/16), 3)} : {g(2*w/(mO/16), 3)} : 1$ ⇒ C₆H₁₄O.',
   'أربعة أشكال ⇒ مركزان كيراليان: CH₃–C*H(OH)–C*H(CH₃)–CH₂CH₃.'],
  kind='استنتاج'))

write('../questions/3-11.json', 'اختبر نفسك VII', L)
