# الجزء 3، الدرس 2: صيغ الهيدروكربونات من تفاعلات الإضافة والاستبدال (272–281) بأسلوب السؤال المطوَّر
from qlib import *
from figlib import curve_png
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'
VS, VN = 24.5, 22.41

# ---- 272 (A+B) ----
nB = 0.250/VS; nI = 2.72/68
L.append(XQ('272',
  ('في مختبر للبوليمرات: (1) مُرّر 250 cm³ من البيوت-1-ين (C₄H₈) في ظروف قياسية في محلول البروم، (2) أُضيف الكلور إلى 2.72 g من الأيزوبرين (C₅H₈، ثنائي الرابطة الثنائية) حتى التشبع.',
   'In a polymer laboratory: (1) 250 cm³ of but-1-ene (C₄H₈) in standard state was passed into bromine solution; (2) chlorine was added to 2.72 g isoprene (C₅H₈, a diene) until saturation.'),
  ('ما كتلة البروم المضاف في (1)، وما حجم الكلور (ظروف قياسية) في (2)؟', 'What mass of bromine is attached in (1), and what volume of chlorine (standard state) in (2)?'),
  P(f'{g(nB*160)} g Br₂', f'{g(nI*2*VS*1000)} cm³ Cl₂'),
  [(P(f'{g(nB*80)} g Br₂', f'{g(nI*VS*1000)} cm³ Cl₂'), 'استُعملت كتلة ذرة البروم (80) بدل Br₂، وعُدّ الأيزوبرين برابطة ثنائية واحدة.'),
   (P(f'{g(nB*160)} g Br₂', f'{g(nI*VS*1000)} cm³ Cl₂'), 'عُدّ الأيزوبرين برابطة ثنائية واحدة، وهو ثنائي الرابطة.'),
   (P(f'{g(0.250/VN*160)} g Br₂', f'{g(nI*2*VN*1000)} cm³ Cl₂'), 'استُعمل الحجم المولاري العادي 22.41 بدل 24.5.')],
  [f'(1) $n = 0.250/24.5 = {g(nB)}$ mol؛ C₄H₈ + Br₂ ⇒ $m = {g(nB)}\\times160 = {g(nB*160)}\\ \\text{{g}}$.',
   f'(2) $n(\\text{{C}}_5\\text{{H}}_8) = 2.72/68 = {g(nI)}$؛ رابطتان ثنائيتان ⇒ $n(\\text{{Cl}}_2) = {g(2*nI)}$ ⇒ $V = {g(2*nI)}\\times24.5 = {g(nI*2*VS)}\\ \\text{{dm}}^3$.'],
  diff='متوسط', order='asc',
  note='(تكييف: في المرجع «البيوتان»، وهو مشبع لا يضيف البروم، فاستُعمل البيوتين.)'))

# ---- 273 (A+B) ----
n = 20/VS/1000
L.append(XQ('273',
  ('في خط لإنتاج المطاط الصناعي يتفاعل 20 cm³ من البيوتا-1,3-دايين مع الكلور حتى التشبع، وفي خط آخر يتفاعل 20 cm³ من الإيثين مع كلوريد الهيدروجين (كل الغازات في ظروف قياسية).',
   'In a synthetic-rubber line 20 cm³ buta-1,3-diene reacts with chlorine until saturated; in another line 20 cm³ ethylene reacts with hydrogen chloride (all gases in standard state).'),
  ('ما حجم الكلور وحجم HCl المستهلكين، وما كتلة كلوروإيثان الناتج؟', 'What volumes of chlorine and HCl are used, and what is the mass of chloroethane formed?'),
  P('Cl₂ 40 cm³', 'HCl 20 cm³', f'{g(n*64.5*1000)} mg'),
  [(P('Cl₂ 20 cm³', 'HCl 20 cm³', f'{g(n*64.5*1000)} mg'), 'عُدّ البيوتاديين برابطة ثنائية واحدة.'),
   (P('Cl₂ 40 cm³', 'HCl 40 cm³', f'{g(2*n*64.5*1000)} mg'), 'أُخذ الإيثين يضيف جزيئي HCl.'),
   (P('Cl₂ 40 cm³', 'HCl 20 cm³', f'{g(20/VN/1000*64.5*1000)} mg'), 'استُعمل الحجم المولاري العادي 22.41.')],
  ['الحجوم بنسبة المعاملات: C₄H₆ + 2 Cl₂ ⇒ 40 cm³؛ C₂H₄ + HCl ⇒ 20 cm³.',
   f'$n(\\text{{C}}_2\\text{{H}}_5\\text{{Cl}}) = 0.020/24.5 = {g(n)}$ mol ⇒ $m = {g(n)}\\times64.5 = {g(n*64.5)}\\ \\text{{g}} = {g(n*64.5*1000)}\\ \\text{{mg}}$.'],
  diff='متوسط', order='asc'))

# ---- 274-A ----
nM = 1/VS
L.append(XQ('274-A',
  ('في مصنع لمذيبات التنظيف الجاف يُكلور الميثان تمامًا إلى رابع كلوريد الكربون: CH₄ + 4 Cl₂ → CCl₄ + 4 HCl. الدفعة 1.00 dm³ من الميثان في الظروف القياسية.',
   'In a dry-cleaning solvent plant methane is fully chlorinated to carbon tetrachloride: CH₄ + 4 Cl₂ → CCl₄ + 4 HCl. The batch is 1.00 dm³ methane in standard state.'),
  ('ما حجم الكلور اللازم (ظروف قياسية)، وما كتلة CCl₄ الناتج؟', 'What volume of chlorine (standard state) is needed, and what mass of CCl₄ is formed?'),
  P('4.00 dm³', f'{g(nM*154)} g'),
  [(P('2.00 dm³', f'{g(nM*154)} g'), 'عُدّ كل جزيء Cl₂ يستبدل ذرتي هيدروجين.'),
   (P('4.00 dm³', f'{g(nM*154*4)} g'), 'ضُربت كمية CCl₄ في 4 كأنها تتبع الكلور.'),
   (P('4.00 dm³', f'{g(1/VN*154)} g'), 'استُعمل الحجم المولاري العادي 22.41.')],
  ['الاستبدال: كل ذرة H تحتاج جزيء Cl₂ (ويخرج HCl) ⇒ $V(\\text{Cl}_2) = 4\\times1.00 = 4.00\\ \\text{dm}^3$.',
   f'$n(\\text{{CCl}}_4) = n(\\text{{CH}}_4) = 1.00/24.5 = {g(nM)}$ ⇒ $m = {g(nM)}\\times154 = {g(nM*154)}\\ \\text{{g}}$.'],
  diff='متوسط'))

# ---- 274-B ----
nT = 1000/181.5; Vb = nT*78/0.879
L.append(XQ('274-B',
  ('لإنتاج 1.00 kg من ثلاثي كلوروبنزين (C₆H₃Cl₃) يُكلور البنزين (كثافته 0.879 g/cm³) بوجود عامل حفاز: C₆H₆ + 3 Cl₂ → C₆H₃Cl₃ + 3 HCl.',
   'To produce 1.00 kg trichlorobenzene (C₆H₃Cl₃) benzene (density 0.879 g/cm³) is chlorinated with a catalyst: C₆H₆ + 3 Cl₂ → C₆H₃Cl₃ + 3 HCl.'),
  ('ما حجم البنزين، وما حجم الكلور (ظروف قياسية)؟', 'What volume of benzene and what volume of chlorine (standard state) are needed?'),
  P(f'{g(Vb)} cm³', f'{g(3*nT*VS)} dm³'),
  [(P(f'{g(nT*78*0.879)} cm³', f'{g(3*nT*VS)} dm³'), 'ضُربت الكتلة في الكثافة بدل القسمة عليها.'),
   (P(f'{g(Vb)} cm³', f'{g(1.5*nT*VS)} dm³'), 'عُدّ كل جزيء Cl₂ يستبدل ذرتي هيدروجين.'),
   (P(f'{g(1000/0.879)} cm³', f'{g(3*nT*VS)} dm³'), 'أُخذت كتلة البنزين 1.00 kg مثل كتلة الناتج.')],
  [f'$M(\\text{{C}}_6\\text{{H}}_3\\text{{Cl}}_3) = 181.5$ ⇒ $n = 1000/181.5 = {g(nT)}$ mol.',
   f'البنزين: $m = {g(nT)}\\times78 = {g(nT*78)}$ g ⇒ $V = {g(nT*78)}/0.879 = {g(Vb)}\\ \\text{{cm}}^3$.',
   f'الكلور: $3\\times{g(nT)} = {g(3*nT)}$ mol ⇒ $V = {g(3*nT*VS)}\\ \\text{{dm}}^3$.'],
  ))

# ---- 275 (A+B) ----
nA = 1.422/160; nBr = 2.48/160
L.append(XQ('275',
  ('في مختبر لمراقبة الجودة: (1) 0.2400 g من ألكادايين أضافت 1.422 g من البروم، (2) 0.8680 g من ألكين أضافت 2.4800 g من البروم (في الظروف القياسية من الضغط والحرارة).',
   'In a quality-control laboratory: (1) 0.2400 g of a diolefin attached 1.422 g bromine; (2) 0.8680 g of an olefin attached 2.4800 g bromine (at standard temperature and pressure).'),
  ('ما صيغتا الهيدروكربونين؟', 'What are the formulae of the two hydrocarbons?'),
  P('(1) C₄H₆', '(2) C₄H₈'),
  [(P('(1) C₂H₂', '(2) C₄H₈'), 'نُسي أن الدايين يضيف جزيئي Br₂، فخرجت $M = 27.0$ وقُرّبت إلى 26.'),
   (P('(1) C₄H₆', '(2) C₂H₄'), 'في (2) قُسمت كتلة البروم على 80 (ذرة) بدل 160، فنقصت الكتلة المولية إلى النصف (28).'),
   (P('(1) C₄H₆', '(2) C₄H₁₀'), 'الكتلة 56 تُطابق CₙH₂ₙ لا الألكان.')],
  [f'(1) كمية البروم: $n(\\text{{Br}}_2) = 1.422/160 = {g(nA, 4)}$ ⇒ $n(\\text{{diene}}) = {g(nA/2, 4)}$ ⇒ $M = 0.2400/{g(nA/2, 4)} = {g(0.24/(nA/2), 3)}$ ⇒ بالصيغة العامة للدايين CₙH₂ₙ₋₂: $14n - 2 = 54$ ⇒ C₄H₆.',
   f'(2) الألكين يضيف جزيء بروم واحدًا: $n = 2.4800/160 = {g(nBr, 4)}$ ⇒ $M = 0.8680/{g(nBr, 4)} = {g(0.868/nBr, 3)}$ ⇒ $14n = 56$ ⇒ C₄H₈.'],
  diff='متوسط'))

# ---- 276 (A+B) ----
nH = 0.35/VS; nH2 = 1.64/VN
L.append(XQ('276',
  ('(1) 1.00 g من ألكين أضاف 350.0 cm³ من كلوريد الهيدروجين في الظروف القياسية. (2) 3.00 g من ألكادايين أضاف 1.64 dm³ من HCl في الظروف العادية.',
   '(1) 1.00 g of an olefin attached 350.0 cm³ hydrogen chloride in standard state. (2) 3.00 g of a diolefin attached 1.64 dm³ HCl in normal state.'),
  ('ما الهيدروكربونان؟', 'Which are the hydrocarbons?'),
  P('(1) C₅H₁₀', '(2) C₆H₁₀'),
  [(P('(1) C₅H₁₀', '(2) C₃H₄'), 'نُسي أن الدايين يضيف جزيئي HCl، فخرجت $M = 41$ وقُرّبت إلى 40.'),
   (P('(1) C₅H₁₀', '(2) C₇H₁₂'), 'استُعمل الحجم المولاري القياسي 24.5 لغاز في الظروف العادية ($M = 89.6$) ثم قُرّب إلى أقرب دايين (96).'),
   (P('(1) C₅H₁₂', '(2) C₆H₁₀'), 'الألكين صيغته CₙH₂ₙ؛ C₅H₁₂ ألكان كتلته 72.')],
  [f'(1) الألكين يضيف جزيء HCl واحدًا: $n = 0.3500/24.5 = {g(nH, 4)}$ ⇒ $M = 1.00/{g(nH, 4)} = {g(1/nH, 3)}$ ⇒ $14n = 70$ ⇒ C₅H₁₀.',
   f'(2) في الظروف العادية: $n(\\text{{HCl}}) = 1.64/22.41 = {g(nH2, 4)}$ ⇒ $n(\\text{{diene}}) = {g(nH2/2, 4)}$ ⇒ $M = 3.00/{g(nH2/2, 4)} = {g(3/(nH2/2), 3)}$ ⇒ الدايين: $14n - 2 = 82$ ⇒ C₆H₁₀.'],
  diff='متوسط'))

# ---- 277 (A+B) ----
nm = 9.188/VS; Mp = 31.875/nm
L.append(XQ('277',
  ('(1) كُلور 9.188 dm³ من الميثان (ظروف قياسية) فتكوّن 31.875 g من مشتق واحد. (2) بُرّم 3.90 g من البنزين فتكوّن 15.75 g من مشتق بروميّ واحد. (افترض في الحالتين نوعًا واحدًا من المشتقات.)',
   '(1) 9.188 dm³ methane (standard state) was chlorinated, giving 31.875 g of a single derivative. (2) 3.90 g benzene was brominated, giving 15.75 g of a single bromine derivative. (Assume only one kind of derivative in each case.)'),
  ('ما المشتقان، وما حجم الكلور المتفاعل في (1) وحجم الناتج الثانوي في (2) (ظروف قياسية)؟', 'What are the derivatives, what volume of chlorine reacted in (1), and what volume of by-product formed in (2) (standard state)?'),
  P('CH₂Cl₂', f'Cl₂ {g(2*nm*VS)} dm³', 'C₆H₃Br₃', f'HBr {g(0.15*VS)} dm³'),
  [(P('CH₂Cl₂', f'Cl₂ {g(nm*VS)} dm³', 'C₆H₃Br₃', f'HBr {g(0.05*VS)} dm³'), 'عُدّ جزيء هالوجين واحد لكل جزيء ناتج مهما كان عدد ذرات الهالوجين فيه.'),
   (P('CH₂Cl₂', f'Cl₂ {g(2*nm*VS)} dm³', 'C₆H₃Br₃', f'HBr {g(0.15*VN)} dm³'), 'استُعمل الحجم المولاري العادي 22.41 والمطلوب ظروف قياسية.'),
   (P('CH₂Cl₂', f'Cl₂ {g(2*nm*VS)} dm³', 'C₆H₃Br₃', 'HBr 0 dm³'), 'أُهمل HBr الناتج: كل استبدال يُخرج جزيء HBr.')],
  [f'(1) $n = 9.188/24.5 = {g(nm, 4)}$ ⇒ $M = 31.875/{g(nm, 4)} = {g(Mp, 3)}$ ⇒ $16 + 34.5x = 85$ ⇒ $x = 2$: CH₂Cl₂؛ Cl₂ $= 2n$ ⇒ ${g(2*nm*VS, 4)}\\ \\text{{dm}}^3$.',
   '(2) $n(\\text{C}_6\\text{H}_6) = 3.90/78 = 0.0500$ ⇒ $M = 15.75/0.0500 = 315$ ⇒ $78 + 79x = 315$ ⇒ $x = 3$: C₆H₃Br₃.',
   f'HBr $= 3\\times0.0500 = 0.150$ mol ⇒ $V = {g(0.15*VS)}\\ \\text{{dm}}^3$.'],
  ))

# ---- 278 (A، B، C) ----
L.append(XQ('278',
  ('ثلاثة هيدروكربونات سائلة في مختبر تحليلي، ومع كل منها نتيجة تجربة إضافة كما في الجدول.',
   'Three liquid hydrocarbons in an analytical laboratory, each with the result of an addition experiment as in the table.'),
  ('ما صيغة كل منها، وكم رابطة ثنائية (غير عطرية) في جزيئه؟', 'What is the formula of each, and how many (non-aromatic) double bonds does its molecule contain?'),
  P('(1) C₆H₁₀، 1', '(2) C₇H₁₄، 1', '(3) C₈H₈، 1'),
  [(P('(1) C₆H₁₀، 2', '(2) C₇H₁₄، 1', '(3) C₈H₈، 1'), 'C₆H₁₀ تحتمل رابطتين، لكن كمية البروم تعطي رابطة واحدة فقط ⇒ حلقة ورابطة (هكسين حلقي).'),
   (P('(1) C₆H₁₀، 1', '(2) C₇H₁₆، 0', '(3) C₈H₈، 1'), 'نسبة 85.7% تطابق CₙH₂ₙ لا الألكان، والألكان لا يضيف الهيدروجين.'),
   (P('(1) C₆H₁₀، 1', '(2) C₇H₁₄، 1', '(3) C₆H₆، 0'), 'C₆H₆ (البنزين) لا يضيف البروم في الظروف العادية؛ الكمية المضافة تقابل C₈H₈ (الستايرين).')],
  ['(1) C : H $= 7.32 : 12.2 = 3 : 5$ ⇒ C₆H₁₀ ($M = 82$)؛ $1.00/82 = 0.0122$ و$1.95/160 = 0.0122$ ⇒ رابطة واحدة (هكسين حلقي).',
   '(2) 85.7% ⇒ CₙH₂ₙ؛ $n(\\text{H}_2) = 0.2500/24.5 = 0.01020$ ⇒ $M = 98.0$ ⇒ C₇H₁₄، رابطة واحدة.',
   '(3) 92.3% ⇒ CₙHₙ؛ $n(\\text{Br}_2) = 7.69/160 = 0.0481$؛ C₈H₈ ($M = 104$): $5.00/104 = 0.0481$ ⇒ رابطة واحدة خارج الحلقة (ستايرين).'],
  stimulus={'headers': ['العينة · Sample', 'C (w/w%)', 'التجربة · Experiment'],
            'rows': [['(1)', '87.8', '1.00 g + 1.95 g Br₂'],
                     ['(2)', '85.7', '1.00 g + 250.0 cm³ H₂ (25 °C, 101.3 kPa)'],
                     ['(3)', '92.3', '5.00 g + 7.69 g Br₂']]},
  kind='تحليل'))

# ---- 279 (A+B) ----
M1 = 128/1.305; M2 = 0.22*142/0.78
L.append(XQ('279',
  ('(1) عند إضافة يوديد الهيدروجين إلى ألكين زادت الكتلة بنسبة 130.5%. (2) أُضيف الكلور إلى ألكادايين حتى التشبع، فكانت كتلة الدايين 22% من كتلة الناتج.',
   '(1) During hydrogen iodide addition to an olefin the mass increased by 130.5%. (2) Chlorine was added to a diene until saturation; the mass of the diene was 22% of the mass of the product.'),
  ('ما الهيدروكربونان؟', 'Which hydrocarbons are they?'),
  P('(1) C₇H₁₄', '(2) C₃H₄'),
  [(P('(1) C₃₀H₆₀', '(2) C₃H₄'), 'عُدّت 130.5% كتلةَ الناتج لا الزيادة: $(M + 128)/M = 1.305$ ⇒ $M = 420$.'),
   (P('(1) C₇H₁₄', '(2) C₃H₆'), 'استُعملت للدايين الصيغة CₙH₂ₙ ($M = 40$ لا تطابقها، فقُرّبت إلى 42).'),
   (P('(1) C₇H₁₆', '(2) C₃H₄'), 'استُعملت للألكين صيغة الألكان CₙH₂ₙ₊₂ وقُرّب $n = 6.86$ إلى 7.')],
  [f'(1) الزيادة = كتلة HI: $128/M = 1.305$ ⇒ $M = {g(M1, 3)}$ ⇒ $14n = 98$ ⇒ C₇H₁₄.',
   f'(2) $M/(M + 142) = 0.22$ ⇒ $0.78M = 31.24$ ⇒ $M = {g(M2, 3)}$ ⇒ $14n - 2 = 40$ ⇒ C₃H₄ (بروبادايين).'],
  ))

# ---- 280 (A+B) ----
M1 = 128/1.304; M2 = 160/2.286
L.append(XQ('280',
  ('(1) هيدروكربون مجهول فيه 14.3% هيدروجينًا بالكتلة، وعند إضافة يوديد الهيدروجين إليه زادت الكتلة بنسبة 130.4%. (2) بعد إضافة البروم إلى ألكين أحادي كانت كتلة الناتج 328.6% من كتلة الهيدروكربون، وفي جزيء الناتج مركزان كيراليان.',
   '(1) An unknown hydrocarbon contains 14.3 w/w% hydrogen; during hydrogen iodide addition its mass increased by 130.4%. (2) After bromine addition to a mono-olefin the mass of the product was 328.6% of the original hydrocarbon, and the product molecule has two chirality centres.'),
  ('ما الهيدروكربون في (1)، وما الألكين في (2)، وهل له متصاوغ cis/trans؟', 'What is the hydrocarbon in (1), which olefin is in (2), and does it have a cis–trans isomer?'),
  P('(1) C₇H₁₄', '(2) pent-2-ene · بنت-2-ين', 'نعم · yes'),
  [(P('(1) C₇H₁₄', '(2) pent-1-ene · بنت-1-ين', 'لا · no'), 'ناتج بنت-1-ين (1,2-ثنائي بروموبنتان) فيه مركز كيرالي واحد.'),
   (P('(1) C₇H₁₆', '(2) pent-2-ene · بنت-2-ين', 'نعم · yes'), 'نسبة 14.3% H تطابق CₙH₂ₙ؛ في C₇H₁₆ ‏16.0% هيدروجين، والألكان لا يضيف HI.'),
   (P('(1) C₇H₁₄', '(2) pent-2-ene · بنت-2-ين', 'لا · no'), 'لكل من ذرتي الرابطة الثنائية مجموعتان مختلفتان (H وألكيل)، فله cis/trans.')],
  [f'(1) 14.3% H ⇒ CₙH₂ₙ؛ $128/M = 1.304$ ⇒ $M = {g(M1, 3)}$ ⇒ C₇H₁₄.',
   f'(2) $(M + 160)/M = 3.286$ ⇒ $M = 160/2.286 = {g(M2, 3)}$ ⇒ C₅H₁₀.',
   'مركزان كيراليان في الناتج ⇒ CH₃–C*HBr–C*HBr–CH₂–CH₃ ⇒ بنت-2-ين، وله متصاوغا cis وtrans.'],
  kind='استنتاج'))

# ---- 281 (A+B) مع الشكل ----
nL = 1/536; nO = 1/136
FIG = '3-02-terpene-bromine.png'
curve_png(IMGDIR + FIG,
  [('C10H16', [(k, k*160/136) for k in range(0, 5)], '#1f6fb2')],
  (0, 4), (0, 5), 1, 0.5, 'Number of C=C bonds per molecule', 'Mass of Br2 attached by 1.00 g (g)', smooth=False)
L.append(XQ('281',
  ('اللون الأحمر في الطماطم سببه اللايكوبين (C₄₀H₅₆، مفتوح السلسلة)، و1.00 g منه يضيف 3.88 g من البروم. ورائحة ورق الغار والليمون من الأوسيمين والليمونين، وكلاهما C₁₀H₁₆ (وحدتا أيزوبرين). 1.00 g من الأوسيمين يضيف 3.53 g من البروم، و1.00 g من الليمونين يضيف 2.35 g. يبيّن الشكل كتلة البروم التي يضيفها 1.00 g من C₁₀H₁₆ بدلالة عدد الروابط الثنائية.',
   'The red colour of tomato is due to lycopene (C₄₀H₅₆, open-chained); 1.00 g of it attaches 3.88 g bromine. The scents of bay leaf and lemon come from ocimene and limonene, both C₁₀H₁₆ (two isoprene units). 1.00 g ocimene attaches 3.53 g bromine and 1.00 g limonene 2.35 g. The figure shows the mass of bromine attached by 1.00 g C₁₀H₁₆ versus the number of double bonds.'),
  ('كم رابطة ثنائية في كل من اللايكوبين والأوسيمين والليمونين، ولماذا يختلف الأخيران؟', 'How many double bonds are in lycopene, ocimene and limonene, and why do the last two differ?'),
  P('13 · 3 · 2', 'في الليمونين حلقة · limonene has a ring'),
  [(P('13 · 3 · 2', 'الليمونين متصاوغ فراغي · stereoisomer'), 'المتصاوغان الفراغيان لهما عدد الروابط نفسه؛ الفرق أن درجة عدم التشبع 3 في الاثنين، وفي الليمونين واحدة منها حلقة.'),
   (P('13 · 2 · 3', 'في الأوسيمين حلقة · ocimene has a ring'), 'بُدّل المركّبان: الأقل إضافةً للبروم (2.35 g) هو الحلقي، أي الليمونين.'),
   (P('26 · 6 · 4', 'في الليمونين حلقة · limonene has a ring'), 'قُسمت كتلة البروم على 80 (ذرة Br) بدل 160.')],
  [f'اللايكوبين: $n = 1.00/536 = {g(nL)}$؛ $n(\\text{{Br}}_2) = 3.88/160 = {g(3.88/160)}$ ⇒ ${g(3.88/160/nL, 3)} \\approx 13$ رابطة.',
   f'C₁₀H₁₆: $n = 1.00/136 = {g(nO)}$؛ الأوسيمين $3.53/160 = {g(3.53/160)}$ ⇒ 3؛ الليمونين $2.35/160 = {g(2.35/160)}$ ⇒ 2 (أو من الشكل: 3.53 g عند 3، و2.35 g عند 2).',
   'درجة عدم التشبع لـ C₁₀H₁₆ = 3 في الاثنين: الأوسيمين مفتوح (3 روابط)، والليمونين حلقي (حلقة + رابطتان).'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'خط مستقيم يبيّن كتلة البروم التي يضيفها 1.00 g من C10H16 بدلالة عدد الروابط الثنائية: نحو 1.18 g لكل رابطة، و3.53 g عند ثلاث روابط'}],
  kind='تحليل'))

write('../questions/3-2.json', 'صيغ الهيدروكربونات من تفاعلات الإضافة والاستبدال', L)
