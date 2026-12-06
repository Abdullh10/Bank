# الجزء 4، الدرس 5: مخاليط من أكثر من مركّبين — مركّبات عضوية (383–396) بأسلوب السؤال المطوَّر
import numpy as np
from qlib import *
from figlib import flow_png
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
IMGDIR = '../../../public/qimg/nasmo/'
VS, VN = 24.5, 22.41

def pc(x):
    assert 0 <= x <= 1.0000001, x
    return f'{g(x*100)}%'

def solve(A, b):
    x = np.linalg.solve(np.array(A, float), np.array(b, float))
    assert (x > 0).all(), x; return [float(v) for v in x]

def nn(x): s = sum(x); return [v/s for v in x]
def ww(x, M): m = [a*b for a, b in zip(x, M)]; s = sum(m); return [v/s for v in m]
trip = lambda names, fr: ' : '.join(f'{n} {pc(f)}' for n, f in zip(names, fr))

# ---- 383: ماذا يمكن أن نعرف؟ ----
L.append(XQ('383',
  ('ثلاث بيانات: (A) خليط ميثانول–إيثانول–بروبانول يطلق 224.1 cm³ من H₂ (عادية) مع الصوديوم. (B) احتراق خليط أسيتون–إيثانول–بروبانول يعطي 980.0 cm³ من CO₂ (قياسية). (C) احتراق خليط أسيتون–إيثانول–أسيتات الميثيل يعطي 2.70 g من الماء.',
   'Three pieces of data: (A) a methanol–ethanol–propanol mixture evolves 224.1 cm³ hydrogen (normal) with sodium. (B) Combustion of an acetone–ethanol–propanol mixture gives 980.0 cm³ CO₂ (standard). (C) Combustion of an acetone–ethanol–methyl acetate mixture gives 2.70 g water.'),
  ('في أي حالة نستطيع تحديد الكمية الكلية للخليط؟ وهل نستطيع تحديد تركيبه في أي منها؟', 'In which case can the total amount of the mixture be determined, and can the composition be determined in any of them?'),
  'الكمية في (A) و(C) فقط (0.0200 و0.0500 mol)؛ التركيب في لا شيء منها',
  [('الكمية في (A) و(B) و(C)؛ التركيب في لا شيء منها', 'في (B) يعطي الإيثانول 2 CO₂ والآخران 3 CO₂، فلا تُعرف الكمية من CO₂ وحده.'),
   ('الكمية في (A) فقط؛ والتركيب في (A)', 'في (C) يعطي كل من المركّبات الثلاثة 3 H₂O فتُعرف الكمية؛ والتركيب يحتاج معادلات بعدد المجاهيل.'),
   ('الكمية في (A) و(C)؛ والتركيب في (C)', 'معادلة واحدة لا تحدد ثلاثة مجاهيل؛ الكمية تُعرف لأن معامل الماء واحد للجميع.')],
  ['(A) كل كحول أحادي يعطي ½ H₂ ⇒ $n = 2 \\times 0.2241/22.41 = 0.0200$ mol؛ أما النسب فلا.',
   '(B) $n(\\text{CO}_2) = 0.0400$ لكن الإيثانول C₂ والأسيتون والبروبانول C₃ ⇒ الكمية بين 0.0133 و0.0200 فلا تتحدد.',
   '(C) C₃H₆O وC₂H₆O وC₃H₆O₂ فيها 6 H ⇒ كل مول يعطي 3 H₂O ⇒ $n = 0.150/3 = 0.0500$ mol؛ التركيب غير محدد.'],
  kind='مفهوم', diff='متوسط'))

# ---- 384 + 385-A ----
L.append(XQ('384, 385-A',
  ('(1) في خليط هكسان–هبتان عدد جزيئات الهبتان ضعف عدد جزيئات الهكسان، واحتراقه أعطى 980.0 cm³ من CO₂ (قياسية). (2) خليط فيه كميتان متساويتان من حمض الأكساليك وحمض الفورميك يتعادل مع 0.40 g من NaOH. (3) مركّبان صيغتهما الأولية C₃H₆O: الخليط يزيل لون البروم ويعطي مرآة الفضة، وكمية منه تطلق 24.5 cm³ من H₂ (قياسية) مع الصوديوم، وحرق الكمية نفسها يعطي 270.0 mg من الماء.',
   '(1) In a hexane–heptane mixture there are twice as many heptane molecules as hexane molecules; its combustion gave 980.0 cm³ CO₂ (standard). (2) A mixture of equal amounts of oxalic acid and formic acid is neutralised by 0.40 g NaOH. (3) Two compounds with empirical formula C₃H₆O: the mixture decolourises bromine water and gives the silver mirror; an amount of it evolves 24.5 cm³ H₂ (standard) with sodium, and burning the same amount gives 270.0 mg water.'),
  ('ما الكمية الكلية في (1)، وكمية كل حمض في (2)، والمركّبان ونسبتاهما في (3)؟', 'What is the total amount in (1), the amount of each acid in (2), and the two compounds and their n/n% in (3)?'),
  P('(1) 6.00 mmol', '(2) 3.33 mmol', '(3) propanal 60.0% · prop-2-en-1-ol 40.0%'),
  [(P('(1) 6.00 mmol', '(2) 5.00 mmol', '(3) propanal 60.0% · prop-2-en-1-ol 40.0%'), 'في (2) عُدّ حمض الأكساليك أحادي البروتون كالفورميك.'),
   (P('(1) 2.00 mmol', '(2) 3.33 mmol', '(3) propanal 60.0% · prop-2-en-1-ol 40.0%'), 'في (1) أُعطيت كمية الهكسان وحده لا الخليط.'),
   (P('(1) 6.00 mmol', '(2) 3.33 mmol', '(3) propanal 20.0% · prop-2-en-1-ol 80.0%'), 'في (3) أُخذت كمية الكحول أربعة أضعاف كمية H₂ (0.00400 mol) بدل ضعفيها.')],
  ['(1) $6a + 7(2a) = 0.980/24.5 = 0.0400$ ⇒ $a = 0.00200$ ⇒ الكلي $3a = 6.00$ mmol.',
   '(2) الأكساليك ثنائي البروتون: $2a + a = 0.40/40 = 0.0100$ ⇒ $a = 3.33$ mmol لكلٍّ منهما.',
   '(3) مرآة الفضة ⇒ بروبانال؛ تفاعل الصوديوم ⇒ كحول غير مشبع (يزيل البروم): بروب-2-إن-1-ول. H₂ 0.00100 ⇒ الكحول 0.00200؛ الماء 0.0150 ⇒ الكلي 0.00500 ⇒ البروبانال 0.00300؛ الكتلة 0.290 g.'],
  kind='استنتاج'))

# ---- 385-B, 386-A, 387-B, 387-C ----
ip = 2*0.0224/VS; tot = 0.4034/VN/3; ac = tot - ip
L.append(XQ('385-B, 386-A, 387-B, 387-C',
  ('(1) عينة أيزوبروبانول–أسيتون تطلق 22.4 cm³ من H₂ (قياسية) مع الصوديوم، وحرقها يعطي 403.4 cm³ من CO₂ (عادية). (2) عينة بيوتانول–بروب-2-إن-1-ول تضيف 320.0 mg من البروم، وحرقها التام يعطي 1.17 g من الماء وCO₂ معًا. (3) 2.92 g من بروبانال–بروبانون–بروبانول ترسّب 2.16 g من الفضة وتطلق 122.5 cm³ من H₂. (4) 499.0 mg من بروب-2-إن-1-ول–بروبانول–حمض البروبانويك تضيف 160.0 mg من البروم وتتعادل مع 60.0 mg من NaOH.',
   '(1) An isopropyl alcohol–acetone sample evolves 22.4 cm³ H₂ (standard) with sodium and its combustion gives 403.4 cm³ CO₂ (normal). (2) A butanol–2-propene-1-ol sample attaches 320.0 mg bromine; its complete combustion gives 1.17 g water and CO₂ in total. (3) 2.92 g propanal–propanone–propanol precipitates 2.16 g silver and evolves 122.5 cm³ H₂. (4) 499.0 mg 2-propene-1-ol–1-propanol–propanoic acid attaches 160.0 mg bromine and is neutralised by 60.0 mg NaOH.'),
  ('ما النسب المولية في كل خليط؟ وما حجم H₂ (قياسية) الذي تطلقه عينة (4) مع الصوديوم؟', 'What is the n/n% composition of each mixture, and what volume of H₂ (standard) does sample (4) evolve with sodium?'),
  P(f'(1) iPrOH {pc(ip/tot)}', '(2) BuOH 60.0%', '(3) 20 : 60 : 20', '(4) 12.5 : 68.8 : 18.8 · 98.0 cm³'),
  [(P(f'(1) iPrOH {pc(ip/tot)}', '(2) BuOH 60.0%', '(3) 20 : 60 : 20', '(4) 12.5 : 68.8 : 18.8 · 196 cm³'), 'في (4) أُخذ مول H₂ لكل مول من المواد الفعّالة، والصحيح نصف مول.'),
   (P(f'(1) iPrOH {pc(ip/2/tot)}', '(2) BuOH 60.0%', '(3) 20 : 60 : 20', '(4) 12.5 : 68.8 : 18.8 · 98.0 cm³'), 'في (1) أُخذت كمية الكحول = كمية H₂.'),
   (P(f'(1) iPrOH {pc(ip/tot)}', '(2) BuOH 40.0%', '(3) 60 : 20 : 20', '(4) 18.8 : 68.8 : 12.5 · 98.0 cm³'), 'بُدّلت المكوّنات في (2) و(3) و(4).')],
  [f'(1) الكحول $= 2 \\times 0.0224/24.5 = {g(ip)}$؛ الكلي $= 0.01800/3 = 0.00600$ ⇒ iPrOH {pc(ip/tot)}. (2) البروم 0.00200 mol = الكحول غير المشبع؛ نواتجه $0.002 \\times 186 = 0.372$ g؛ البيوتانول $0.798/266 = 0.00300$ ⇒ 60.0%؛ الكتلة 0.338 g.',
   '(3) Ag 0.0200 ⇒ البروبانال 0.0100؛ H₂ 0.00500 ⇒ البروبانول 0.0100؛ البروبانون $(2.92 - 0.58 - 0.60)/58 = 0.0300$ mol ⇒ 20 : 60 : 20.',
   '(4) Br₂ 1.00 mmol ⇒ الكحول غير المشبع؛ NaOH 1.50 mmol ⇒ الحمض؛ البروبانول $(499 - 58 - 111)/60 = 5.50$ mmol ⇒ H₂ $= 8.00/2 = 4.00$ mmol = 98.0 cm³.'],
  kind='تحليل'))

# ---- 388 ----
x8 = [0.2, 0.3, 0.5]; y8 = [0.4, 0.3, 0.1]
W8 = ww(x8, [16, 30, 28]); V8 = ww(y8, [46, 60, 58])
L.append(XQ('388',
  ('(1) 1.00 mol من خليط ميثان–إيثان–إيثيلين يزيل لون 500 cm³ من محلول البروم 1 mol/dm³، ويُحرق في فائض من الأكسجين وتُمرَّر النواتج بعد تكثيف الماء في KOH فتزداد كتلته 79.2 g. (2) 0.8 mol من خليط إيثانول–بروبانول–بروب-2-إن-1-ول يضيف 16.00 g من البروم، واحتراقه يعطي 49.0 dm³ من CO₂ (قياسية).',
   '(1) 1.00 mol methane–ethane–ethylene decolourises 500 cm³ of 1 mol/dm³ bromine solution; it is burned in excess oxygen, and after condensing the water the gas is led through KOH, whose mass increases by 79.2 g. (2) 0.8 mol ethanol–propanol–2-propene-1-ol attaches 16.00 g bromine; its combustion gives 49.0 dm³ CO₂ (standard).'),
  ('ما التركيب الكتلي لكل خليط؟', 'What is the w/w% composition of each mixture?'),
  P(f'(1) {trip(["CH₄", "C₂H₆", "C₂H₄"], W8)}', f'(2) {trip(["EtOH", "PrOH", "allyl"], V8)}'),
  [(P(f'(1) {trip(["CH₄", "C₂H₆", "C₂H₄"], x8)}', f'(2) {trip(["EtOH", "PrOH", "allyl"], nn(y8))}'), 'هذه النسب المولية لا الكتلية.'),
   (P(f'(1) {trip(["CH₄", "C₂H₆", "C₂H₄"], ww([0.3, 0.2, 0.5], [16, 30, 28]))}', f'(2) {trip(["EtOH", "PrOH", "allyl"], ww([0.3, 0.4, 0.1], [46, 60, 58]))}'), 'بُدّلت كميتا المكوّنين المحسوبين من المعادلتين (الأول والثاني).'),
   (P(f'(1) {trip(["CH₄", "C₂H₆", "C₂H₄"], ww([0.2, 0.55, 0.25], [16, 30, 28]))}', f'(2) {trip(["EtOH", "PrOH", "allyl"], V8)}'), 'في (1) عُدّ الإيثيلين يضيف جزيئي بروم، فصارت كميته 0.250 mol.')],
  ['(1) البروم 0.500 mol ⇒ C₂H₄ 0.500؛ CO₂ $= 79.2/44 = 1.80$: $a + 2b + 2(0.5) = 1.80$، $a + b = 0.50$ ⇒ CH₄ 0.200، C₂H₆ 0.300 mol.',
   '(2) Br₂ $16.00/160 = 0.100$ ⇒ الكحول غير المشبع 0.100؛ CO₂ 2.00: $2a + 3b = 2.00 - 0.30$، $a + b = 0.70$ ⇒ EtOH 0.400، PrOH 0.300.',
   f'الكتل: (1) 3.2 و9.0 و14.0 g؛ (2) 18.4 و18.0 و5.8 g ⇒ النسب الكتلية.'],
  kind='تحليل'))

# ---- 389 ----
FIG = '4-05-hot-gas-analysis.png'
flow_png(IMGDIR + FIG, [['Mixture + O₂', 'lit'], ['Hot gas', 'CO₂ + H₂O + O₂'], ['Cool', 'H₂O condenses'], ['Lime water / KOH', 'O₂ left']], ['', '', ''], H=440)
xA = [0.1, 0.2, 0.3]; xB = solve([[1, 1, 1], [3, 2, 4], [4, 2.5, 6]], [0.09, 0.276, 0.373])
VT = 24.06
L.append(XQ('389',
  ('يبيّن الشكل خطوات التحليل. (1) 0.60 mol من بخار خليط إيثين–إيثاين–إيثانول مع 2.00 mol من O₂؛ بعد الإشعال 2.80 mol من الغاز الساخن، وبالتبريد إلى 20 °C و0.101 MPa صار 36.0 dm³، وبعد ماء الجير 7.20 dm³. (2) 0.09 mol من أسيتون–إيثاين–ثنائي إيثيل الإيثر مع خمسة أضعاف حجمه من O₂؛ بعد الإشعال 0.635 mol، وبالتبريد إلى 25 °C صار 8.649 dm³، وبعد KOH ‏1.887 dm³.',
   'The figure shows the analysis steps. (1) 0.60 mol ethene–ethyne–ethanol vapour with 2.00 mol O₂; after ignition 2.80 mol hot gas; cooled to 20 °C and 0.101 MPa it is 36.0 dm³, and after lime water 7.20 dm³. (2) 0.09 mol acetone–ethyne–diethyl ether with five times its volume of O₂; after ignition 0.635 mol; cooled to 25 °C it is 8.649 dm³, and after KOH 1.887 dm³.'),
  ('ما التركيب المولي لكل خليط، وكتلة العينة (1)؟ (الحجم المولي عند 20 °C ‏24.06 dm³/mol)', 'What is the n/n% composition of each mixture and the mass of sample (1)? (molar volume at 20 °C: 24.06 dm³/mol)'),
  P(f'(1) {trip(["C₂H₄", "C₂H₂", "EtOH"], nn(xA))} · 21.8 g', f'(2) {trip(["acetone", "C₂H₂", "Et₂O"], nn(xB))}'),
  [(P(f'(1) {trip(["C₂H₄", "C₂H₂", "EtOH"], ww(xA, [28, 26, 46]))} · 21.8 g', f'(2) {trip(["acetone", "C₂H₂", "Et₂O"], ww(xB, [58, 26, 74]))}'), 'هذه النسب الكتلية لا المولية.'),
   (P(f'(1) {trip(["C₂H₄", "C₂H₂", "EtOH"], nn([0.3, 0.2, 0.1]))} · 15.0 g', f'(2) {trip(["acetone", "C₂H₂", "Et₂O"], nn(xB))}'), 'في (1) بُدّل الإيثين والإيثانول (لهما معامل الأكسجين نفسه 3).'),
   (P(f'(1) {trip(["C₂H₄", "C₂H₂", "EtOH"], nn(xA))} · 21.8 g', f'(2) {trip(["acetone", "C₂H₂", "Et₂O"], nn([xB[0], xB[2], xB[1]]))}'), 'في (2) بُدّل الإيثاين والإيثر.')],
  ['(1) بعد التبريد $36.0/24.06 = 1.50$ mol (CO₂ + O₂)، وبعد ماء الجير O₂ ‏0.300 ⇒ CO₂ 1.20 (يوافق $2 \\times 0.60$)، H₂O $2.80 - 1.50 = 1.30$، O₂ المستهلك 1.70.',
   '$3a + 2.5b + 3c = 1.70$ مع $a + b + c = 0.60$ ⇒ C₂H₂ 0.200؛ ومن الماء $2a + b + 3c = 1.30$ ⇒ $2a + 3c = 1.10$ و$a + c = 0.40$ ⇒ C₂H₄ 0.100، EtOH 0.300 ⇒ $2.8 + 5.2 + 13.8 = 21.8$ g.',
   f'(2) O₂ 0.450؛ المتبقي $1.887/24.5 = 0.0770$ ⇒ المستهلك 0.373؛ CO₂ $= (8.649 - 1.887)/24.5 = 0.276$: $3a + 2b + 4c = 0.276$، $4a + 2.5b + 6c = 0.373$ ⇒ {g(xB[0], 2)} و{g(xB[1], 1)} و{g(xB[2], 1)} mol.'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'مخطط: الخليط مع الأكسجين يشتعل فيعطي غازًا ساخنًا من CO2 والماء والأكسجين، ثم يبرد فيتكثف الماء، ثم يمر في ماء الجير أو KOH فيبقى الأكسجين'}],
  kind='تحليل'))

# ---- 390 ----
L.append(XQ('390',
  ('(1) 1 mol من خليط إيثين–إيثاين–ميثان مع ثمانية أضعاف حجمه من O₂؛ في الغاز الساخن بعد الاحتراق عدد جزيئات الماء يساوي عدد جزيئات CO₂، وفائض الأكسجين 57.54% من حجم الخليط بعد التفاعل. (2) 0.4 mol من بنزين–هكسان حلقي–ثنائي إيثيل الإيثر يحترق تمامًا في 4.8 mol من O₂؛ في الناتج عدد جزيئات الأكسجين المتبقي ¾ عدد جزيئات CO₂، وعدد جزيئات الماء يساوي عدد جزيئات CO₂.',
   '(1) 1 mol ethene–ethyne–methane is mixed with eight times its volume of O₂ and lit; in the hot gas the number of water molecules equals that of CO₂ molecules, and the oxygen excess is 57.54% of the volume after reaction. (2) 0.4 mol benzene–cyclohexane–diethyl ether burns completely in 4.8 mol O₂; in the product the number of remaining oxygen molecules is ¾ of the CO₂ molecules, and the number of water molecules equals that of CO₂.'),
  ('ما التركيب المولي لكل خليط؟', 'What is the n/n% composition of each mixture?'),
  P('(1) C₂H₄ 80.0% : C₂H₂ 10.0% : CH₄ 10.0%', '(2) C₆H₆ 10.0% : C₆H₁₂ 60.0% : Et₂O 30.0%'),
  [(P('(1) C₂H₄ 10.0% : C₂H₂ 10.0% : CH₄ 80.0%', '(2) C₆H₆ 10.0% : C₆H₁₂ 60.0% : Et₂O 30.0%'), 'في (1) بُدّل الإيثين والميثان.'),
   (P('(1) C₂H₄ 80.0% : C₂H₂ 10.0% : CH₄ 10.0%', '(2) C₆H₆ 30.0% : C₆H₁₂ 60.0% : Et₂O 10.0%'), 'في (2) كُتب الشرط $c = 3a$ معكوسًا ($a = 3c$).'),
   (P(f'(1) {trip(["C₂H₄", "C₂H₂", "CH₄"], ww([0.8, 0.1, 0.1], [28, 26, 16]))}', f'(2) {trip(["C₆H₆", "C₆H₁₂", "Et₂O"], ww([0.04, 0.24, 0.12], [78, 84, 74]))}'), 'هذه النسب الكتلية لا المولية.')],
  ['(1) CO₂ $= 2a + 2b + c$، H₂O $= 2a + b + 2c$؛ تساويهما ⇒ $b = c$. المتبقي من O₂ $= 8 - (3a + 2.5b + 2c)$، والكلي $= 8 + a + 1.5b$ عند $b = c$.',
   '$\\dfrac{5 + 1.5b}{9 - 0.5b} = 0.5754$ (مع $a = 1 - 2b$) ⇒ $b = 0.100$ ⇒ $a = 0.800$.',
   '(2) تساوي CO₂ والماء ⇒ $c = 3a$؛ $4.8 - (7.5a + 9b + 6c) = 0.75(6a + 6b + 4c)$ ⇒ $12a + 13.5b + 9c = 4.8$ ⇒ $a = 0.04$، $b = 0.24$، $c = 0.12$.'],
  kind='تحليل'))

# ---- 391 + 392 ----
x1 = [0.001, 0.002, 0.003]; x2 = [0.001, 0.0015, 0.0045]; x3 = [0.001, 0.007, 0.002]
x4 = solve([[1, 1, 1], [2, 3, 6], [46, 58, 78]], [0.1, 0.3, 5.64])
L.append(XQ('391–392',
  ('(1) 230.0 mg من ميثانول–فورمالدهيد–حمض الفورميك تطلق 49.0 cm³ من H₂ (قياسية) مع الصوديوم وتتعادل مع 0.1200 g من NaOH. (2) 429.0 mg من حمض الأكريليك–بروب-2-إن-1-ول–1-بروبانول تتعادل مع 10.0 cm³ من NaOH ‏0.1000 mol/dm³ وتزيل لون 5.00 cm³ من البروم 0.5 mol/dm³. (3) احتراق 0.6000 g من حمض البروبانويك–أسيتون–بروبانول يعطي 735.0 cm³ من CO₂ و576.0 mg من الماء. (4) احتراق 5.64 g من إيثانول–أسيتون–بنزين يعطي 13.20 g من CO₂ و5.40 g من الماء.',
   '(1) 230.0 mg methanol–formaldehyde–formic acid evolves 49.0 cm³ H₂ (standard) with sodium and is neutralised by 0.1200 g NaOH. (2) 429.0 mg acrylic acid–2-propene-1-ol–1-propanol is neutralised by 10.0 cm³ 0.1000 mol/dm³ NaOH and decolourises 5.00 cm³ 0.5 mol/dm³ bromine. (3) Combustion of 0.6000 g propanoic acid–acetone–propanol gives 735.0 cm³ CO₂ and 576.0 mg water. (4) Combustion of 5.64 g ethanol–acetone–benzene gives 13.20 g CO₂ and 5.40 g water.'),
  ('ما التركيب المولي لكل خليط (بترتيب ذكر المكوّنات)؟', 'What is the n/n% composition of each mixture (in the order named)?'),
  P(*[f'({i + 1}) ' + ' : '.join(f'{g(v*100)}' for v in nn(x)) for i, x in enumerate([x1, x2, x3, x4])]),
  [(P(*[f'({i + 1}) ' + ' : '.join(f'{g(v*100)}' for v in ww(x, M)) for i, (x, M) in enumerate([(x1, [32, 30, 46]), (x2, [72, 58, 60]), (x3, [74, 58, 60]), (x4, [46, 58, 78])])]), 'هذه النسب الكتلية لا المولية.'),
   (P(*[f'({i + 1}) ' + ' : '.join(f'{g(v*100)}' for v in nn(x)) for i, x in enumerate([[0.003, 0.002, 0.001], x2, x3, x4])]), 'في (1) بُدّل الميثانول وحمض الفورميك.'),
   (P(*[f'({i + 1}) ' + ' : '.join(f'{g(v*100)}' for v in nn(x)) for i, x in enumerate([x1, [0.001, 0.0025, 0.212/60], x3, x4])]), 'في (2) عُدّ البروم يتفاعل مع الكحول غير المشبع وحده، والحمض الأكريليكي فيه رابطة ثنائية أيضًا.')],
  ['(1) NaOH 3.00 mmol ⇒ الحمض؛ H₂ 2.00 mmol ⇒ (الكحول + الحمض) 4.00 ⇒ الميثانول 1.00؛ الفورمالدهيد $(230 - 32 - 138)/30 = 2.00$ mmol.',
   '(2) NaOH 1.00 mmol ⇒ الحمض؛ Br₂ 2.50 mmol ⇒ (الحمض + الكحول غير المشبع) ⇒ 1.50؛ البروبانول $(429 - 72 - 87)/60 = 4.50$ mmol.',
   '(3) CO₂ 0.0300 ⇒ الكلي 0.0100 (C₃)؛ الماء 0.0320 ⇒ البروبانول (4 H₂O) 0.00200؛ $74a + 58b = 0.480$ ⇒ 1.00 و7.00 mmol. (4) CO₂ = H₂O = 0.300 ⇒ الكلي 0.100 (3 H₂O لكلٍّ)؛ $2a + 3b + 6c = 0.300$ ⇒ 0.030 و0.060 و0.010.'],
  kind='تحليل'))

# ---- 393 + 394 ----
y1 = solve([[0, 4, 2], [1, 0, 1], [32, 30, 46]], [0.006, 0.004, 0.172])
y2 = solve([[1, 1, 0], [1, 2, 3], [32, 46, 58]], [0.004, 0.009, 0.214])
y3 = [0.08/3, 0.015, 0.015]; y4 = [0.015, 0.025, 0.0175]
m3 = sum(a*b for a, b in zip(y3, [58, 26, 46])); m4 = sum(a*b for a, b in zip(y4, [32, 46, 30]))
L.append(XQ('393–394',
  ('(1) 0.1720 g من ميثانول–ميثانال–حمض الميثانويك ترسّب 648.0 mg من الفضة (محلول أمونياكي) وتطلق 44.8 cm³ من H₂ (عادية). (2) 0.2140 g من ميثانول–إيثانول–أسيتون تطلق 49.0 cm³ من H₂ (قياسية) واحتراقها يعطي 220.5 cm³ من CO₂ (قياسية). (3) أسيتون فيه شوائب إيثاين وإيثانول: احتراق عينة يعطي 3.43 dm³ من CO₂ (قياسية) و2.52 g من الماء، والعينة نفسها تطلق 183.75 cm³ من H₂. (4) ثلاث عينات متساوية من ميثانول–حمض الميثانويك–ميثانال: الأولى تطلق 490.0 cm³ من H₂، والثانية ترسّب 12.96 g من الفضة، والثالثة تطلق 612.5 cm³ من CO₂ مع فائض NaHCO₃ (قياسية).',
   '(1) 0.1720 g methanol–methanal–methanoic acid precipitates 648.0 mg silver (ammoniacal solution) and evolves 44.8 cm³ H₂ (normal). (2) 0.2140 g methanol–ethanol–acetone evolves 49.0 cm³ H₂ (standard); its combustion gives 220.5 cm³ CO₂ (standard). (3) Acetone with ethyne and ethanol impurities: burning a sample gives 3.43 dm³ CO₂ (standard) and 2.52 g water; the same sample evolves 183.75 cm³ H₂. (4) Three equal samples of methanol–methanoic acid–methanal: the first evolves 490.0 cm³ H₂, the second precipitates 12.96 g silver, the third evolves 612.5 cm³ CO₂ with excess NaHCO₃ (standard).'),
  ('ما التركيب المولي لكل خليط (بترتيب ذكر المكوّنات)؟', 'What is the n/n% composition of each mixture (in the order named)?'),
  P(*[f'({i + 1}) ' + ' : '.join(f'{g(v*100)}' for v in nn(x)) for i, x in enumerate([y1, y2, y3, y4])]),
  [(P(*[f'({i + 1}) ' + ' : '.join(f'{g(v*100)}' for v in ww(x, M)) for i, (x, M) in enumerate([(y1, [32, 30, 46]), (y2, [32, 46, 58]), (y3, [58, 26, 46]), (y4, [32, 46, 30])])]), 'هذه النسب الكتلية لا المولية.'),
   (P(*[f'({i + 1}) ' + ' : '.join(f'{g(v*100)}' for v in nn(x)) for i, x in enumerate([y1, y2, y3, [0.015, 0.025, (0.12 - 0.05)/2]])]), 'في (4) عُدّ الميثانال يرسّب 2 Ag كالألدهيدات الأخرى، والميثانال يرسّب 4 Ag.'),
   (P(*[f'({i + 1}) ' + ' : '.join(f'{g(v*100)}' for v in nn(x)) for i, x in enumerate([y1, [y2[2], y2[1], y2[0]], y3, y4])]), 'في (2) بُدّل الميثانول والأسيتون.')],
  ['(1) الميثانال يرسّب 4 Ag وحمض الفورميك 2 Ag: $4b + 2c = 0.00600$؛ H₂ 0.00200 ⇒ $a + c = 0.00400$؛ $32a + 30b + 46c = 0.172$. (2) $a + b = 0.00400$، $a + 2b + 3c = 0.00900$، $32a + 46b + 58c = 0.214$.',
   f'(3) الإيثانول $= 2 \\times 0.00750 = 0.0150$؛ CO₂ $3a + 2b + 2c = 0.140$، الماء $3a + b + 3c = 0.140$ ⇒ الإيثاين 0.0150، الأسيتون {g(y3[0])} mol؛ الكتلة {g(m3)} g.',
   f'(4) الحمض 0.0250 (CO₂ مع NaHCO₃)؛ H₂ 0.0200 ⇒ الميثانول 0.0150؛ Ag $0.120 = 2(0.025) + 4c$ ⇒ الميثانال 0.0175؛ كتلة العينة {g(m4)} g.'],
  kind='تحليل'))

# ---- 395 + 396-B ----
q1 = solve([[1, 2, 3], [2, 3, 3], [32, 46, 58]], [0.0215, 0.0275, 0.473])
q2 = solve([[4, 7, 6], [5, 8, 3], [74, 100, 78]], [0.054, 0.039, 0.742])
L.append(XQ('395, 396-B',
  ('(1) احتراق 473.0 mg من ميثانول–إيثانول–بروبينول يعطي 946 mg من CO₂ و495 mg من الماء. (2) احتراق 0.7420 g من ثنائي إيثيل الإيثر–هبتان–بنزين يعطي 2.3760 g من CO₂ و0.7020 g من الماء. (3) خليط 3.16 g من حمض كربوكسيلي مشبع أحادي البروتون، وكحول مشبع أحادي، وألدهيد مشبع أحادي، لها العدد نفسه من ذرات الكربون، يعطي بالاحتراق 2.94 dm³ من CO₂ (قياسية) و2.52 g من الماء، ويطلق 612.5 cm³ من H₂ مع الصوديوم.',
   '(1) Combustion of 473.0 mg methanol–ethanol–propenol gives 946 mg CO₂ and 495 mg water. (2) Combustion of 0.7420 g diethyl ether–heptane–benzene gives 2.3760 g CO₂ and 0.7020 g water. (3) 3.16 g of a saturated monoprotic carboxylic acid, a saturated monatomic alcohol and a saturated monatomic aldehyde with the same number of carbon atoms gives on combustion 2.94 dm³ CO₂ (standard) and 2.52 g water, and evolves 612.5 cm³ H₂ with sodium.'),
  ('ما التركيب المولي في (1) و(2)، وما مكوّنات (3) ونسبها؟', 'What is the n/n% composition in (1) and (2), and what are the components of (3) and their n/n%?'),
  P('(1) ' + ' : '.join(g(v*100) for v in nn(q1)), '(2) ' + ' : '.join(g(v*100) for v in nn(q2)), '(3) CH₃COOH 50.0 : C₂H₅OH 33.3 : CH₃CHO 16.7'),
  [(P('(1) ' + ' : '.join(g(v*100) for v in nn(q1)), '(2) ' + ' : '.join(g(v*100) for v in nn(q2)), '(3) HCOOH 50.0 : CH₃OH 33.3 : HCHO 16.7'), 'في (3) لم يُستعمل مجموع الكتلة لإيجاد عدد ذرات الكربون، فاختير C₁.'),
   (P('(1) ' + ' : '.join(g(v*100) for v in ww(q1, [32, 46, 58])), '(2) ' + ' : '.join(g(v*100) for v in ww(q2, [74, 100, 78])), '(3) CH₃COOH 50.0 : C₂H₅OH 33.3 : CH₃CHO 16.7'), 'في (1) و(2) أُعطيت النسب الكتلية.'),
   (P('(1) ' + ' : '.join(g(v*100) for v in nn(q1)), '(2) ' + ' : '.join(g(v*100) for v in nn(q2)), '(3) CH₃COOH 33.3 : C₂H₅OH 50.0 : CH₃CHO 16.7'), 'في (3) بُدّلت كميتا الحمض والكحول.')],
  ['(1) $a + 2b + 3c = 0.0215$ (CO₂)، $2a + 3b + 3c = 0.0275$ (H₂O)، $32a + 46b + 58c = 0.473$. (2) $4a + 7b + 6c = 0.0540$، $5a + 8b + 3c = 0.0390$، $74a + 100b + 78c = 0.742$.',
   '(3) H₂O − CO₂ $= 0.140 - 0.120 = 0.0200$ = الكحول (وحده يعطي ماءً أكثر من CO₂)؛ H₂ 0.0250 ⇒ الحمض + الكحول 0.0500 ⇒ الحمض 0.0300.',
   'الكتلة: $14(0.120) + 32(0.030) + 18(0.020) + 16x = 3.16$ ⇒ الألدهيد $x = 0.0100$؛ الكلي 0.0600 و C الكلي 0.120 ⇒ $n = 2$.'],
  kind='استنتاج'))

write('../questions/4-5.json', 'مخاليط من أكثر من مركبين: مركبات عضوية', L)
