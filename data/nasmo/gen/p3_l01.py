# الجزء 3، الدرس 1: صيغ الهيدروكربونات ومشتقاتها الهالوجينية من النسب الكتلية (264–271) بأسلوب السؤال المطوَّر
from qlib import *
from figlib import curve_png
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'
VS = 24.5
C, H, Cl, Br, I = 12, 1, 35.5, 80, 127

# ---- 264 (A+B) ----
L.append(XQ('264',
  ('في مختبر لتحليل وقود الطائرات حدّد مطياف الكتلة الكتلة المولية لهيدروكربون مشبع مفتوح السلسلة بأنها 114 g/mol، ولألكين (أوليفين) آخر في العينة بأنها 98 g/mol.',
   'In a jet-fuel laboratory a mass spectrometer gave a molar mass of 114 g/mol for a saturated open-chain hydrocarbon, and 98 g/mol for an olefin (alkene) in the same sample.'),
  ('ما الصيغتان الجزيئيتان؟', 'What are the two molecular formulae?'),
  P('C₈H₁₈', 'C₇H₁₄'),
  [(P('C₈H₁₆', 'C₇H₁₄'), 'استُعملت الصيغة CₙH₂ₙ للهيدروكربون المشبع أيضًا: $14n = 114$ لا تعطي عددًا صحيحًا فقُرّب.'),
   (P('C₈H₁₈', 'C₇H₁₂'), 'استُعملت للألكين الصيغة CₙH₂ₙ₋₂.'),
   (P('C₉H₆', 'C₈H₂'), 'قُسمت الكتلة على 12 وأُخذ الباقي هيدروجينًا دون مراعاة الصيغة العامة.')],
  ['الألكان CₙH₂ₙ₊₂: $14n + 2 = 114$ ⇒ $n = 8$ ⇒ C₈H₁₈ (أوكتان).',
   'الألكين CₙH₂ₙ: $14n = 98$ ⇒ $n = 7$ ⇒ C₇H₁₄ (هبتين).'],
  level='تطبيق', diff='سهل', order='shuffle'))

# ---- 265 (A+B) ----
L.append(XQ('265',
  ('في مصنع للمذيبات وُجد في خط الإنتاج هيدروكربونان: كتلة الأول المولية 70 g/mol، والثاني 92 g/mol.',
   'In a solvent plant two hydrocarbons were found in the production line: the first has a molar mass of 70 g/mol, the second 92 g/mol.'),
  ('ما صيغتاهما الجزيئيتان؟', 'What are their molecular formulae?'),
  P('C₅H₁₀', 'C₇H₈'),
  [(P('C₅H₁₀', 'C₆H₂₀'), 'قُسمت 92 بطريقة تعطي 6 كربونات و20 هيدروجينًا، وأقصى هيدروجين لـ 6 كربونات هو 14.'),
   (P('C₄H₂₂', 'C₇H₈'), 'أُخذ أقل عدد من الكربون ($4\\times12 = 48$) والباقي هيدروجين، وأقصى هيدروجين لـ 4 كربونات هو 10.'),
   (P('C₆H₁₀', 'C₇H₈'), 'أُخذ الأول مثل الثاني بنقص كربون واحد دون التحقق من الكتلة (C₆H₁₀ = 82).')],
  ['لكل كتلة: عدد الكربون $c$ والهيدروجين $h = M - 12c$ بشرط $h$ زوجي و$h \\le 2c + 2$.',
   '$M = 70$: $c = 5$ ⇒ $h = 10$ ✓ (C₅H₁₀: بنتين أو بنتان حلقي)؛ $c = 4$ ⇒ $h = 22 > 10$ ✗.',
   '$M = 92$: $c = 7$ ⇒ $h = 8$ ✓ (C₇H₈: التولوين)؛ $c = 6$ ⇒ $h = 20 > 14$ ✗.'],
  kind='استنتاج', diff='متوسط'))

# ---- 266 (A+B) ----
L.append(XQ('266',
  ('في درس عملي عن التمييز بين الهيدروكربونات: الهيدروكربون (أ) كتلته المولية 84 g/mol ولا يزيل لون ماء البروم في الظروف العادية، والهيدروكربون (ب) كتلته المولية 70 g/mol ويزيل لون ماء البروم بسرعة.',
   'In a practical on distinguishing hydrocarbons: hydrocarbon (a) has a molar mass of 84 g/mol and does not decolourise bromine water in ordinary conditions; hydrocarbon (b) has a molar mass of 70 g/mol and decolourises bromine water quickly.'),
  ('ما (أ) وما (ب)؟', 'What are (a) and (b)?'),
  P('(أ) الهكسان الحلقي C₆H₁₂', '(ب) بنتين C₅H₁₀'),
  [(P('(أ) هكسين C₆H₁₂', '(ب) بنتين C₅H₁₀'), 'الهكسين ألكين يزيل لون البروم بسرعة؛ الصيغة C₆H₁₂ المشبعة هي الحلقية.'),
   (P('(أ) الهكسان الحلقي C₆H₁₂', '(ب) البنتان الحلقي C₅H₁₀'), 'البنتان الحلقي مشبع لا يزيل لون البروم بسرعة.'),
   (P('(أ) الهكسان C₆H₁₄', '(ب) بنتين C₅H₁₀'), 'كتلة الهكسان 86 لا 84.')],
  ['$84 = 14\\times6$ ⇒ C₆H₁₂؛ و$70 = 14\\times5$ ⇒ C₅H₁₀ (الصيغة CₙH₂ₙ: ألكين أو ألكان حلقي).',
   'عدم إزالة لون البروم ⇒ لا رابطة ثنائية ⇒ (أ) ألكان حلقي: الهكسان الحلقي.',
   'إزالة اللون بسرعة (إضافة) ⇒ (ب) ألكين: بنتين.'],
  kind='استنتاج', diff='متوسط'))

# ---- 267 (A+B) ----
L.append(XQ('267',
  ('(أ) الصبغة البرتقالية في الجزر هيدروكربون فيه 89.55% كربونًا بالكتلة، وكتلته المولية 536 g/mol. (ب) مذيب صناعي فيه 71.7% كلورًا و24.2% كربونًا بالكتلة (والباقي هيدروجين)، وكتلته المولية 99 g/mol.',
   '(a) The orange pigment of carrots is a hydrocarbon containing 89.55 w/w% carbon with a molar mass of 536 g/mol. (b) An industrial solvent contains 71.7 w/w% chlorine and 24.2 w/w% carbon (the rest is hydrogen), with a molar mass of 99 g/mol.'),
  ('ما الصيغتان الجزيئيتان؟', 'What are the two molecular formulae?'),
  P('(أ) C₄₀H₅₆', '(ب) C₂H₄Cl₂'),
  [(P('(أ) C₄₀H₅₆', '(ب) CH₂Cl'), 'وُجدت الصيغة الأولية فقط ولم تُضرب في 2 ($M = 49.5$).'),
   (P('(أ) C₃₀H₉₈', '(ب) C₂H₄Cl₂'), 'عُدّت 89.55% نسبةَ الهيدروجين بالخطأ.'),
   (P('(أ) C₄₀H₅₆', '(ب) C₂H₂Cl₂'), 'حُسب الهيدروجين من 100 − 71.7 − 24.2 = 4.1 ثم قُسم على 2 كأنه H₂.')],
  [f'(أ) $m(\\text{{C}}) = 0.8955\\times536 = {g(0.8955*536, 4)}$ g ⇒ 40 ذرة كربون؛ $m(\\text{{H}}) = 536 - 480 = 56$ ⇒ C₄₀H₅₆ (كاروتين).',
   f'(ب) Cl: $0.717\\times99 = {g(0.717*99)}$ ⇒ 2؛ C: $0.242\\times99 = {g(0.242*99)}$ ⇒ 2؛ H: $0.041\\times99 = {g(0.041*99)}$ ⇒ 4 ⇒ C₂H₄Cl₂.'],
  level='تطبيق', diff='متوسط'))

# ---- 268 (A+B) ----
L.append(XQ('268',
  ('في مختبر تحليل عنصري أعطى جهاز CHN النتائج التالية لعينتين.',
   'In an elemental-analysis laboratory a CHN analyser gave the following results for two samples.'),
  ('ما الصيغة الأولية للعينة (1)، وأبسط صيغة جزيئية للعينة (2)؟', 'What is the empirical formula of sample (1), and the simplest molecular formula of sample (2)?'),
  P('(1) C₆H₅Br', '(2) C₃H₄'),
  [(P('(1) C₆H₅Br', '(2) CH₂'), 'قُرّبت نسبة H : C (1.33) إلى 1 : 2 دون ضرب في 3.'),
   (P('(1) C₄H₄Br', '(2) C₃H₄'), 'قُسمت كتلة البروم على 160 (Br₂) بدل 80.'),
   (P('(1) C₆H₅Br', '(2) C₆H₈'), 'أُخذت الصيغة مضاعفة؛ C₃H₄ صيغة ممكنة (البروباين) وهي أبسط.')],
  ['(1) Br $= 100 - 45.9 - 3.2 = 50.9\\%$. لكل 100 g: C $45.9/12 = 3.83$، H $3.2/1 = 3.2$، Br $50.9/80 = 0.636$.',
   'القسمة على 0.636: $6.01 : 5.03 : 1$ ⇒ C₆H₅Br (بروموبنزين).',
   '(2) C $90.0/12 = 7.50$، H $10.0$ ⇒ $1 : 1.33 = 3 : 4$ ⇒ C₃H₄ (عدد الهيدروجين زوجي فالصيغة ممكنة).'],
  stimulus={'headers': ['العينة · Sample', 'C (w/w%)', 'H (w/w%)', 'العنصر الآخر · Other'],
            'rows': [['(1)', '45.9', '3.2', 'Br (الباقي · rest)'], ['(2)', '90.0', '10.0', '—']]},
  kind='تحليل', diff='متوسط'))

# ---- 269-A ----
M = 2.286*VS
L.append(XQ('269-A',
  ('هيدروكربون غازي فيه 85.7% كربونًا بالكتلة، وكثافته 2.286 g/dm³ في الظروف القياسية. عند إضافة الكلور إليه يتكوّن مركّب فيه مركز كيرالي واحد فقط.',
   'A gaseous hydrocarbon contains 85.7 w/w% carbon and has a density of 2.286 g/dm³ in standard state. Chlorine addition gives a compound with only one chirality centre.'),
  ('ما الهيدروكربون؟', 'Which hydrocarbon is it?'),
  'but-1-ene · بيوت-1-ين (CH₂=CH–CH₂–CH₃)',
  [('but-2-ene · بيوت-2-ين (CH₃–CH=CH–CH₃)', 'إضافة الكلور تعطي 2,3-ثنائي كلوروبيوتان وفيه مركزان كيراليان.'),
   ('2-methylpropene · 2-ميثيل بروبين', 'الناتج 1,2-ثنائي كلورو-2-ميثيل بروبان لا مركز كيرالي فيه.'),
   ('cyclobutane · البيوتان الحلقي', 'البيوتان الحلقي لا يضيف الكلور إضافةً في الظروف العادية.')],
  ['$85.7\\%$ C ⇒ C : H = $7.14 : 14.3 = 1 : 2$ ⇒ (CH₂)ₙ.',
   f'$M = 2.286\\times24.5 = {g(M, 3)}$ ⇒ $14n = 56$ ⇒ C₄H₈.',
   'CH₂Cl–C*HCl–CH₂–CH₃ (من بيوت-1-ين): مركز كيرالي واحد.'],
  kind='استنتاج'))

# ---- 269-B, C ----
L.append(XQ('269-BC',
  ('مشتقان كلوريان من الهيدروكربونات: (1) فيه 37.2% كربونًا و55.0% كلورًا بالكتلة والباقي هيدروجين، (2) فيه 38.4% كربونًا و56.8% كلورًا والباقي هيدروجين.',
   'Two chlorine derivatives of hydrocarbons: (1) contains 37.2 w/w% carbon and 55.0 w/w% chlorine, the rest hydrogen; (2) contains 38.4 w/w% carbon and 56.8 w/w% chlorine, the rest hydrogen.'),
  ('ما أبسط صيغتين واسمَي المركّبين؟', 'What are the simplest formulae and names of the compounds?'),
  P('(1) C₂H₅Cl كلوروإيثان', '(2) C₂H₃Cl كلوروإيثين (كلوريد الفينيل)'),
  [(P('(1) C₂H₅Cl كلوروإيثان', '(2) C₂H₅Cl كلوروإيثان'), 'التقارب في النسب لا يعني تطابق الصيغ: نسبة H في (2) ثلاثة لكل كلور.'),
   (P('(1) C₄H₁₀Cl₂', '(2) C₂H₃Cl كلوروإيثين'), 'ضوعفت الصيغة الأولى، وC₄H₁₀Cl₂ مستحيلة (أقصى H لأربع كربونات مع ذرتي كلور 8).'),
   (P('(1) CH₂Cl₂ ثنائي كلوروميثان', '(2) C₂H₃Cl كلوروإيثين'), 'قُسم الكلور على 71 بدل 35.5.')],
  ['(1) C $37.2/12 = 3.10$، Cl $55.0/35.5 = 1.55$، H $7.8$ ⇒ $2 : 1 : 5$ ⇒ C₂H₅Cl (الصيغة المضاعفة مستحيلة، فالتركيب محدد: كلوروإيثان).',
   '(2) C $38.4/12 = 3.20$، Cl $56.8/35.5 = 1.60$، H $4.8$ ⇒ $2 : 1 : 3$ ⇒ C₂H₃Cl: كلوروإيثين CH₂=CHCl.'],
  kind='تحليل', diff='متوسط'))

# ---- 269-D ----
L.append(XQ('269-D',
  ('مركّب كيرالي فيه 51.9% كربونًا و38.4% كلورًا بالكتلة والباقي هيدروجين.',
   'A chiral compound contains 51.9 w/w% carbon and 38.4 w/w% chlorine, the rest hydrogen.'),
  ('ما المركّب؟', 'Which compound is it?'),
  '2-chlorobutane · 2-كلوروبيوتان',
  [('1-chlorobutane · 1-كلوروبيوتان', 'صيغته صحيحة (C₄H₉Cl) لكنه غير كيرالي.'),
   ('2-chloro-2-methylpropane · 2-كلورو-2-ميثيل بروبان', 'صيغته صحيحة لكن الكربون المرتبط بالكلور يحمل مجموعتي ميثيل متماثلتين.'),
   ('2-chloropropane · 2-كلوروبروبان', 'C₃H₇Cl فيه 45.2% كلورًا، وهو غير كيرالي.')],
  ['C $51.9/12 = 4.33$، Cl $38.4/35.5 = 1.08$، H $9.7$ ⇒ $4 : 1 : 9$ ⇒ C₄H₉Cl.',
   'المتصاوغات: 1-كلوروبيوتان، 2-كلوروبيوتان، 1-كلورو-2-ميثيل بروبان، 2-كلورو-2-ميثيل بروبان.',
   'الكيرالي الوحيد: CH₃–C*HCl–CH₂–CH₃.'],
  kind='استنتاج'))

# ---- 269-E ----
x = (C*6/0.38 - 86)/34.5
L.append(XQ('269-E',
  ('هيدروكربون مجهول A فيه 83.72% كربونًا بالكتلة، ومشتقه الكلوري B فيه 38.00% كربونًا، وللصيغة البنائية الواحدة لـ B ثمانية متصاوغات فراغية.',
   'An unknown hydrocarbon A contains 83.72 w/w% carbon; its chlorine derivative B contains 38.00 w/w% carbon, and 8 different stereoisomers belong to one constitution of B.'),
  ('ما الصيغتان الجزيئيتان لـ A وB، وكم مركزًا كيراليًا في B؟', 'What are the molecular formulae of A and B, and how many chirality centres does B have?'),
  P('A: C₆H₁₄', 'B: C₆H₁₁Cl₃', '3 مراكز · centres'),
  [(P('A: C₃H₇', 'B: C₆H₁₁Cl₃', '3 مراكز · centres'), 'C₃H₇ صيغة أولية، وعدد ذرات H في الهيدروكربون زوجي.'),
   (P('A: C₆H₁₄', 'B: C₆H₁₁Cl₃', '8 مراكز · centres'), 'عُدّ كل متصاوغ مركزًا، والعدد $2^n = 8$.'),
   (P('A: C₆H₁₄', 'B: C₆H₁₂Cl₂', '3 مراكز · centres'), 'C₆H₁₂Cl₂ فيه 46.5% كربونًا لا 38.00%.')],
  ['A: C $83.72/12 = 6.977$، H $16.28$ ⇒ $1 : 2.33 = 3 : 7$ ⇒ C₃H₇ ⇒ الجزيئية C₆H₁₄.',
   f'B = C₆H₁₄₋ₓClₓ: $72/(86 + 34.5x) = 0.3800$ ⇒ $x = {g(x)}$ ⇒ C₆H₁₁Cl₃.',
   '$2^n = 8$ ⇒ ثلاثة مراكز كيرالية (دون شكل meso).'],
  kind='استنتاج'))

# ---- 270 (A, B, C) مع الشكل ----
FIG = '3-01-carbon-percent-series.png'
ns = range(1, 11)
curve_png(IMGDIR + FIG,
  [('CnH2n+2', [(n, 1200*n/(14*n + 2)) for n in ns], '#1f6fb2'),
   ('CnH2n', [(n, 1200/14) for n in range(2, 11)], '#2e9e5b'),
   ('CnH2n-2', [(n, 1200*n/(14*n - 2)) for n in range(2, 11)], '#c0392b')],
  (0, 10), (74, 92), 1, 2, 'Number of carbon atoms, n', 'Carbon content (w/w%)')
L.append(XQ('270',
  ('يبيّن الشكل النسبة الكتلية للكربون في ثلاث سلاسل من الهيدروكربونات مفتوحة السلسلة بدلالة عدد ذرات الكربون. ثلاثة هيدروكربونات مفتوحة السلسلة: (1) غاز في الظروف القياسية فيه 88.89% كربونًا، (2) سائل فيه 85.7% كربونًا، (3) فيه 16% هيدروجينًا.',
   'The figure shows the carbon content of three series of open-chain hydrocarbons versus the number of carbon atoms. Three open-chain hydrocarbons: (1) a gas in standard state containing 88.89 w/w% carbon, (2) a liquid containing 85.7 w/w% carbon, (3) one containing 16 w/w% hydrogen.'),
  ('كم رابطة ثنائية في جزيء كل منها (عُدّ الرابطة الثلاثية رابطتين)، وما حالة (3) في الظروف القياسية؟',
   'How many double bonds are there in each molecule (count a triple bond as two), and what is the state of (3) in standard conditions?'),
  P('(1) 2', '(2) 1', '(3) 0، سائل · liquid'),
  [(P('(1) 1', '(2) 1', '(3) 0، سائل · liquid'), 'قُرئت 88.89% على منحنى CₙH₂ₙ، وهي على منحنى CₙH₂ₙ₋₂ عند n = 4.'),
   (P('(1) 2', '(2) 0', '(3) 0، غاز · gas'), 'قُرئت 85.7% على منحنى الألكانات، وهذه النسبة ثابتة لسلسلة CₙH₂ₙ؛ والهبتان سائل.'),
   (P('(1) 2', '(2) 1', '(3) 1، سائل · liquid'), 'عُدّت 16% نسبة H في الألكين، والألكينات فيها 14.3% هيدروجينًا دائمًا.')],
  ['(1) C : H $= 7.41 : 11.1 = 2 : 3$ ⇒ C₄H₆ (غاز ⇒ n ≤ 4): CₙH₂ₙ₋₂ ⇒ رابطتان ثنائيتان (بيوتاديين) أو رابطة ثلاثية.',
   '(2) 85.7% ثابتة لـ CₙH₂ₙ (الخط الأفقي)؛ مفتوح السلسلة ⇒ رابطة ثنائية واحدة (سائل ⇒ n ≥ 5).',
   '(3) C 84%: $7.00 : 16$ ⇒ C₇H₁₆ (هبتان) ⇒ لا روابط ثنائية، وهو سائل.'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'ثلاثة منحنيات للنسبة الكتلية للكربون بدلالة عدد ذرات الكربون: الألكانات CnH2n+2 تزداد من 75% نحو 85.7%، والألكينات CnH2n خط أفقي عند 85.7%، وCnH2n-2 تتناقص من 92.3% نحو 85.7%'}],
  kind='تحليل'))

# ---- 271-A ----
M = I/0.599; R = M - I
L.append(XQ('271-A',
  ('مشتق أحادي الهالوجين لهيدروكربون فيه 59.9% هالوجينًا بالكتلة، وفي جزيئه مركزان كيراليان. عند تفاعله مع NaOH يتكوّن مركّب غير عضوي يصبح محلوله المائي بنيًا عند تفاعله مع الكلور، وإذا أُضيف رابع كلوريد الكربون صار الطور غير القطبي بنفسجيًا.',
   'A monohalogen derivative of a hydrocarbon contains 59.9 w/w% halogen and its molecule has two chirality centres. Reacted with NaOH it forms an inorganic compound whose aqueous solution turns brownish with chlorine; on adding carbon tetrachloride the apolar phase becomes violet.'),
  ('ما صيغة المشتق، ومثال على بنيته؟', 'What is the formula of the derivative, and an example of its constitution?'),
  P('C₆H₁₃I', '2-iodo-3-methylpentane · 2-يودو-3-ميثيل بنتان'),
  [(P('C₂H₅Br', 'bromoethane · بروموإيثان'), 'اللون البنفسجي في CCl₄ لليود لا للبروم (البروم يعطي لونًا بنيًا محمرًا).'),
   (P('C₆H₁₃I', '3-iodohexane · 3-يودوهكسان'), 'صيغته صحيحة لكن فيه مركز كيرالي واحد فقط.'),
   (P('C₆H₁₃I', '3-iodo-2-methylpentane · 3-يودو-2-ميثيل بنتان'), 'صيغته صحيحة لكن الكربون 2 يحمل مجموعتي ميثيل، ففيه مركز كيرالي واحد.')],
  ['NaOH يحرر الهاليد (NaX)، والكلور يؤكسده إلى X₂ الذي يلوّن CCl₄ بالبنفسجي ⇒ الهالوجين يود.',
   f'$M = 127/0.599 = {g(M, 3)}$ ⇒ R $= {g(R, 2)}$ = C₆H₁₃ ⇒ C₆H₁₃I.',
   'CH₃–C*HI–C*H(CH₃)–CH₂–CH₃: مركزان كيراليان.'],
  kind='استنتاج'))

# ---- 271-B ----
n = (71/0.559 - 71)/14
L.append(XQ('271-B',
  ('عند إضافة الكلور إلى ألكين تكوّن مركّب فيه 55.9% كلورًا بالكتلة. ليس للألكين ولا لمشتقه الكلوري أي متصاوغ فراغي.',
   'Chlorine was added to an olefin; the compound formed contains 55.9 w/w% chlorine. Neither the olefin nor its chlorine derivative has a stereoisomer.'),
  ('ما الألكين؟', 'Which olefin is it?'),
  '2-methylpropene · 2-ميثيل بروبين',
  [('but-1-ene · بيوت-1-ين', 'ناتج إضافته (1,2-ثنائي كلوروبيوتان) كيرالي.'),
   ('but-2-ene · بيوت-2-ين', 'له متصاوغا cis وtrans.'),
   ('propene · بروبين', 'ناتج إضافته C₃H₆Cl₂ فيه 62.8% كلورًا، وهو كيرالي.')],
  [f'CₙH₂ₙCl₂: $71/(14n + 71) = 0.559$ ⇒ $14n = {g(71/0.559 - 71, 3)}$ ⇒ $n = {g(n, 2)}$ ⇒ C₄H₈.',
   'متصاوغات C₄H₈ المفتوحة: بيوت-1-ين (ناتجه كيرالي)، بيوت-2-ين (cis/trans)، 2-ميثيل بروبين.',
   'الوحيد بلا متصاوغ فراغي له ولناتجه (CH₃)₂CCl–CH₂Cl: 2-ميثيل بروبين.'],
  kind='استنتاج'))

# ---- 271-C ----
M = Br/0.5366; R = M - Br
L.append(XQ('271-C',
  ('مشتق أحادي الهالوجين لهيدروكربون مفتوح السلسلة فيه 53.66% هالوجينًا بالكتلة. عند تسخينه مع هيدروكسيد الصوديوم يتكوّن مركّب غير عضوي يصبح محلوله المائي بلون بني فاتح بالكلور، وإذا أُضيف رابع كلوريد الكربون ورُجّ صارت الطبقة السفلى بنية محمرة. للمركّب أربعة متصاوغات فراغية.',
   'A monohalogen derivative of an open-chain hydrocarbon contains 53.66 w/w% halogen. Heated with sodium hydroxide it forms an inorganic compound whose aqueous solution becomes fawn-coloured with chlorine; adding carbon tetrachloride and shaking turns the lower phase reddish-brown. The compound has four stereoisomers.'),
  ('ما صيغته وبنيته؟', 'What are its formula and constitution?'),
  P('C₅H₉Br', '4-bromopent-2-ene · 4-برومو بنت-2-ين'),
  [(P('C₅H₁₁Br', '2-bromopentane · 2-بروموبنتان'), 'C₅H₁₁Br فيه 53.0% بروم، ومركزه الكيرالي الواحد يعطي متصاوغين فقط.'),
   (P('C₅H₉Br', '3-bromopent-1-ene · 3-برومو بنت-1-ين'), 'صيغته صحيحة لكن له متصاوغان فقط (لا cis/trans عند الرابطة الطرفية).'),
   (P('C₅H₉Br', '1-bromopent-2-ene · 1-برومو بنت-2-ين'), 'صيغته صحيحة لكن له متصاوغان (cis/trans) فقط بلا مركز كيرالي.')],
  ['الطبقة البنية المحمرة في CCl₄ ⇒ الهالوجين بروم.',
   f'$M = 80/0.5366 = {g(M, 4)}$ ⇒ R $= {g(R, 2)}$ = C₅H₉ ⇒ C₅H₉Br (رابطة ثنائية واحدة).',
   'أربعة متصاوغات = مركز كيرالي + رابطة cis/trans: CH₃–CH=CH–C*HBr–CH₃.'],
  kind='استنتاج'))

write('../questions/3-1.json', 'صيغ الهيدروكربونات ومشتقاتها الهالوجينية من النسب الكتلية', L)
