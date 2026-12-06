# الجزء 5، الدرسان 1 و2: حرارة التكوين (417–421) وحرارة التفاعل (422–436) بأسلوب السؤال المطوَّر
from qlib import *
from figlib import levels_png
g = sig
P = lambda *xs: ' · '.join(xs)
IMGDIR = '../../../public/qimg/nasmo/'
kj = lambda x: f'{x:+g} kJ' if x != 0 else '0 kJ'

def kjm(x):
    """قيمة بالكيلوجول لكل مول مع الإشارة."""
    s = f'{x:+.1f}'.rstrip('0').rstrip('.') if abs(x - round(x)) > 1e-9 else f'{int(round(x)):+d}'
    return s.replace('-', '−') + ' kJ/mol'

def kjt(x):
    s = f'{x:+.1f}'.rstrip('0').rstrip('.') if abs(x - round(x)) > 1e-9 else f'{int(round(x)):+d}'
    return s.replace('-', '−') + ' kJ'

# جدول حرارة التكوين (kJ/mol) كما في المرجع
HF = {'AgCl': -127, 'Ag2O': -30.6, 'AgNO3': -123, 'Al2O3': -1671, 'AlOH3': -1285, 'Al2SO43': -3222, 'alum12': -6059,
      'CO': -111, 'CO2': -394, 'CaCO3': -1208, 'CaO': -636, 'CaOH2': -987, 'CuSO4': -770, 'CuSO45': -2280, 'Fe2O3': -823,
      'HCl': -92.5, 'H2Og': -242, 'H2Ol': -286, 'H2S': -20.1, 'MgO': -602, 'NH4NO3': -365, 'N2O': 82.4, 'NaOH': -428,
      'Na2CO3': -1132, 'soda10': -4082, 'NaHCO3': -948, 'SO2': -297, 'quartz': -854, 'tridymite': -849,
      'Ag+': 106, 'CO3--': -677, 'Ca++': -543, 'Cl-': -168, 'Cu++': 65, 'H+': 0, 'K+': -252, 'Mg++': -462, 'Na+': -240,
      'NO3-': -207, 'OH-': -230, 'SO4--': -898, 'CH4': -74.9, 'C2H6': -84.6, 'C2H2': 226.9, 'C3H8': -105, 'C4H10': -144, 'C6H6': 49}

def dH(prod, reac):
    return round(sum(n*HF[k] for k, n in prod) - sum(n*HF[k] for k, n in reac), 2)

# ================= 5-1 =================
L = []
FIG1 = '5-01-bond-energy-levels.png'
levels_png(IMGDIR + FIG1, [(0, 0, '½ N₂ + 3/2 H₂'), (1, 1129, 'N + 3 H'), (2, -44, 'NH₃')],
           [(0, 1, '+475 + 654'), (1, 2, '−3 × 391')], (-200, 1300))
L.append(XQ('417–419-A',
  ('يبيّن الشكل تكوين الأمونيا من عناصرها عبر الذرات الحرة. استعمل: E(O–H) = 463، ΔU(N₂) = 950، ΔU(H₂) = 436، E(N–H) = 391 kJ/mol.',
   'The figure shows ammonia formed from its elements through free atoms. Use: E(O–H) = 463, ΔU(N₂) = 950, ΔU(H₂) = 436, E(N–H) = 391 kJ/mol.'),
  ('ما الطاقة اللازمة لتذرية 2 mol من جزيئات الماء، وتغيّر الطاقة عند تكوين 2 mol من الأمونيا من ذرات حرة، وحرارة تكوين الأمونيا؟', 'What energy is needed to atomise 2 mol water molecules, what is the energy change when 2 mol ammonia forms from free atoms, and what is the heat of formation of ammonia?'),
  P('+1852 kJ', '−2346 kJ', '−44 kJ/mol'),
  [(P('+926 kJ', '−2346 kJ', '−44 kJ/mol'), 'في تذرية الماء حُسبت رابطة O–H واحدة لكل جزيء، وفي كل جزيء رابطتان.'),
   (P('+1852 kJ', '+2346 kJ', '+44 kJ/mol'), 'عُكست الإشارات: تكوين الروابط يحرّر طاقة، وتكوين الأمونيا طارد للحرارة.'),
   (P('+1852 kJ', '−2346 kJ', '−88 kJ/mol'), 'حُسبت الحرارة لمعادلة تكوين مولين ($\\text{N}_2 + 3\\text{H}_2 \\to 2\\text{NH}_3$)، وحرارة التكوين لمول واحد من الناتج.')],
  ['تذرية 2 H₂O: $2 \\times 2 \\times 463 = +1852$ kJ (طاقة ممتصة).',
   'تكوين 2 NH₃ من الذرات: تتكوّن $2 \\times 3 = 6$ روابط N–H ⇒ $-6 \\times 391 = -2346$ kJ.',
   'حرارة التكوين: $\\tfrac12(950) + \\tfrac32(436) - 3(391) = 475 + 654 - 1173 = -44$ kJ/mol.'],
  images=[{'src': f'qimg/nasmo/{FIG1}', 'alt': 'مخطط طاقة: نصف مول نيتروجين وثلاثة أنصاف مول هيدروجين يرتفعان بامتصاص 1129 كيلوجول إلى ذرات حرة، ثم تنخفض الذرات بتكوين ثلاث روابط N-H إلى الأمونيا تحت مستوى البداية بـ 44'}],
  diff='متوسط'))

L.append(XQ('419-B, 419-C, 420',
  ('من طاقات الروابط: ΔU(O₂) = 500، ΔU(H₂) = 436، E(O–H) = 463، ΔU(Cl₂) = 243، ΔU(HCl) = 432، E(S–H) = 368، E(S–S) = 266 kJ/mol؛ حرارة تبخّر الماء عند 25 °C ‏+44 kJ/mol؛ وطاقة شبكة الكبريت المعيني +111.2 kJ لكل مول S₈.',
   'From bond energies: ΔU(O₂) = 500, ΔU(H₂) = 436, E(O–H) = 463, ΔU(Cl₂) = 243, ΔU(HCl) = 432, E(S–H) = 368, E(S–S) = 266 kJ/mol; the heat of evaporation of water at 25 °C is +44 kJ/mol; the lattice energy of rhombic sulphur is +111.2 kJ per mol S₈.'),
  ('ما حرارة تكوين بخار الماء، والماء السائل، وغاز HCl، وغاز H₂S؟', 'What is the heat of formation of water vapour, liquid water, HCl gas and H₂S gas?'),
  P('H₂O(g) −240', 'H₂O(l) −284', 'HCl −92.5', 'H₂S −20.1 kJ/mol'),
  [(P('H₂O(g) −240', 'H₂O(l) −196', 'HCl −92.5', 'H₂S −20.1 kJ/mol'), 'أُضيفت حرارة التبخّر بدل طرحها: التكثّف يحرّر حرارة.'),
   (P('H₂O(g) −240', 'H₂O(l) −284', 'HCl −185', 'H₂S −20.1 kJ/mol'), 'في HCl أُخذ مول كامل من H₂ ومول من Cl₂ (حرارة تكوين 2 HCl).'),
   (P('H₂O(g) −240', 'H₂O(l) −284', 'HCl −92.5', 'H₂S −6.2 kJ/mol'), 'في H₂S أُخذت طاقة الشبكة 111.2 kJ لكل مول S بدل كل مول S₈.')],
  ['$\\text{H}_2 + \\tfrac12\\text{O}_2 \\to \\text{H}_2\\text{O(g)}$: $436 + 250 - 2(463) = -240$؛ والسائل: $-240 - 44 = -284$ kJ/mol.',
   '$\\tfrac12\\text{H}_2 + \\tfrac12\\text{Cl}_2 \\to \\text{HCl}$: $218 + 121.5 - 432 = -92.5$ kJ/mol.',
   'S(معيني) → S(g): $111.2/8 + 266 = 279.9$ (كل ذرة S في S₈ الحلقي لها رابطتان، أي رابطة واحدة لكل ذرة)؛ $436 + 279.9 - 2(368) = -20.1$ kJ/mol.'],
  kind='حساب'))

FIG2 = '5-01-born-haber-nacl.png'
levels_png(IMGDIR + FIG2, [(0, 0, 'Na(s) + ½Cl₂'), (1, 110, 'Na(g) + ½Cl₂'), (2, 612, 'Na⁺ + ½Cl₂'), (3, 733.5, 'Na⁺ + Cl'),
                           (4, 378.5, 'Na⁺ + Cl⁻'), (5, -411, 'NaCl(s)')],
           [(0, 1, '+110'), (1, 2, '+502'), (2, 3, '+121.5'), (3, 4, '−355'), (4, 5, '−789.5')], (-500, 850), W=1800)
L.append(XQ('421',
  ('يبيّن الشكل دورة بورن–هابر لكلوريد الصوديوم: ΔU(Cl₂) = 243، حرارة تسامي Na ‏110.0، طاقة شبكة NaCl ‏789.5، طاقة تأين Na ‏+502، والألفة الإلكترونية لـ Cl ‏355 kJ/mol. ولأكسيد الصوديوم: طاقة شبكة Na₂O ‏2530، ΔU(O₂) = 500؛ O⁻(g) → O(g) + e⁻ ‏(+147)، O²⁻(g) → O⁻(g) + e⁻ ‏(−787 kJ/mol).',
   'The figure shows the Born–Haber cycle of sodium chloride: ΔU(Cl₂) = 243, sublimation of Na 110.0, lattice energy of NaCl 789.5, ionisation energy of Na +502, electron affinity of Cl 355 kJ/mol. For sodium oxide: lattice energy of Na₂O 2530, ΔU(O₂) = 500; O⁻(g) → O(g) + e⁻ (+147), O²⁻(g) → O⁻(g) + e⁻ (−787 kJ/mol).'),
  ('ما حرارة تكوين NaCl وNa₂O؟', 'What are the heats of formation of NaCl and Na₂O?'),
  P('NaCl −411', 'Na₂O −416 kJ/mol'),
  [(P('NaCl −411', 'Na₂O −1696 kJ/mol'), 'في Na₂O جُمعت قيمتا O⁻ وO²⁻ بإشارتيهما المكتوبتين ($+147 - 787 = -640$) دون عكس المعادلتين.'),
   (P('NaCl −289.5', 'Na₂O −416 kJ/mol'), 'في NaCl أُخذت طاقة تفكك Cl₂ كاملة (243) بدل نصفها.'),
   (P('NaCl −411', 'Na₂O −1028 kJ/mol'), 'في Na₂O حُسب تسامي Na وتأينه مرة واحدة، وفي الصيغة ذرتا صوديوم.')],
  ['NaCl: $110 + 502 + \\tfrac12(243) - 355 - 789.5 = -411$ kJ/mol.',
   'O + 2e⁻ → O²⁻ = عكس المعادلتين: $-147 + 787 = +640$ kJ/mol.',
   'Na₂O: $2(110) + 2(502) + \\tfrac12(500) + 640 - 2530 = -416$ kJ/mol.'],
  images=[{'src': f'qimg/nasmo/{FIG2}', 'alt': 'دورة بورن-هابر لكلوريد الصوديوم: تسامي الصوديوم ثم تأينه ثم تفكك نصف مول كلور ثم اكتساب الإلكترون ثم تكوين الشبكة البلورية، وينتهي المستوى عند -411'}],
  kind='حساب'))

write('../questions/5-1.json', 'حرارة التكوين', L)

# ================= 5-2 =================
L = []
T = lambda *ks: {'headers': ['المادة / Substance', 'ΔfH (kJ/mol)'], 'rows': [[n, f'{HF[k]:g}'.replace('-', '−')] for n, k in ks]}

FIG3 = '5-02-water-evaporation.png'
levels_png(IMGDIR + FIG3, [(0, 0, 'H₂ + ½O₂'), (1, -242, 'H₂O(g)'), (2, -286, 'H₂O(l)')],
           [(0, 1, '−242'), (2, 1, '+44 ?')], (-330, 60))
L.append(XQ('422–423',
  ('الشكل لتبخّر الماء: حرارة تكوين H₂O(l) ‏−286 وH₂O(g) ‏−242 kJ/mol. وحرارة تكوين الفوسفور الأبيض +17.7 kJ/mol (الأحمر هو الصورة المستقرة)، وحرارة تكوين الألماس +2.1 kJ/mol (الجرافيت هو المستقر)، وحرارة تكوين الكوارتز −854 والتريديميت −849 kJ/mol.',
   'The figure is for water evaporation: ΔfH of H₂O(l) −286 and of H₂O(g) −242 kJ/mol. The heat of formation of white phosphorus is +17.7 kJ/mol (red is the stable form), of diamond +2.1 kJ/mol (graphite is stable), of quartz −854 and of tridymite −849 kJ/mol.'),
  ('ما حرارة التحوّلات: أحمر → أبيض، ألماس → جرافيت، تبخّر الماء، كوارتز → تريديميت؟', 'What are the heats of: red → white P, diamond → graphite, evaporation of water, quartz → tridymite?'),
  P('+17.7', '−2.1', '+44', '+5 kJ/mol'),
  [(P('−17.7', '+2.1', '−44', '−5 kJ/mol'), 'حُسبت المتفاعلات ناقص النواتج، والصحيح النواتج ناقص المتفاعلات.'),
   (P('+17.7', '+2.1', '+44', '+5 kJ/mol'), 'في الألماس → الجرافيت أُخذت حرارة تكوين الألماس نفسها؛ الجرافيت المستقر حرارته صفر فيكون التحوّل −2.1.'),
   (P('+17.7', '−2.1', '+528', '+5 kJ/mol'), 'في التبخّر جُمعت حرارتا التكوين بدل طرحهما.')],
  ['حرارة التفاعل = Σ(النواتج) − Σ(المتفاعلات)، وحرارة تكوين الصورة المستقرة للعنصر صفر.',
   'P(أحمر) → P(أبيض): $17.7 - 0 = +17.7$؛ C(ألماس) → C(جرافيت): $0 - 2.1 = -2.1$ kJ/mol.',
   'H₂O(l) → H₂O(g): $-242 - (-286) = +44$؛ كوارتز → تريديميت: $-849 - (-854) = +5$ kJ/mol (ماصّان).'],
  images=[{'src': f'qimg/nasmo/{FIG3}', 'alt': 'مخطط طاقة: الهيدروجين ونصف مول أكسجين عند الصفر، وبخار الماء عند -242، والماء السائل عند -286، وسهم من السائل إلى البخار'}],
  diff='متوسط'))

r = [dH([('CO', 1)], [('H2Og', 1)]), dH([('Al2O3', 1)], [('Fe2O3', 1)]), dH([('CO', 2)], [('CO2', 1)]), dH([('MgO', 2)], [('CO2', 1)])]
L.append(XQ('424–425',
  ('استعمل حرارات التكوين في الجدول.', 'Use the heats of formation in the table.'),
  ('ما حرارة التفاعلات: (1) C + H₂O(g) → CO + H₂ (الغاز المائي)، (2) الألومنيوم الحراري لأكسيد الحديد(III)، (3) C + CO₂ → 2 CO، (4) 2 Mg + CO₂ → 2 MgO + C؟', 'What are the heats of reaction: (1) C + H₂O(g) → CO + H₂ (water gas), (2) the aluminothermic reaction of iron(III) oxide, (3) C + CO₂ → 2 CO, (4) 2 Mg + CO₂ → 2 MgO + C?'),
  P(*[f'({i + 1}) {kjt(x)}' for i, x in enumerate(r)]),
  [(P(f'(1) {kjt(r[0])}', f'(2) {kjt(r[1])}', f'(3) {kjt(dH([("CO", 1)], [("CO2", 1)]))}', f'(4) {kjt(dH([("MgO", 1)], [("CO2", 1)]))}'), 'في (3) و(4) أُهملت المعاملات الحسابية (2 CO و2 MgO).'),
   (P(f'(1) {kjt(r[0])}', f'(2) {kjt(-1671 - 823)}', f'(3) {kjt(r[2])}', f'(4) {kjt(r[3])}'), 'في (2) جُمعت حرارتا التكوين بدل الطرح.'),
   (P(f'(1) {kjt(-r[0])}', f'(2) {kjt(-r[1])}', f'(3) {kjt(-r[2])}', f'(4) {kjt(-r[3])}'), 'عُكست الإشارة (المتفاعلات − النواتج).')],
  [f'(1) $-111 - (-242) = {r[0]:+g}$ kJ. (2) $2\\text{{Al}} + \\text{{Fe}}_2\\text{{O}}_3 \\to \\text{{Al}}_2\\text{{O}}_3 + 2\\text{{Fe}}$: $-1671 - (-823) = {r[1]:g}$ kJ.',
   f'(3) $2(-111) - (-394) = {r[2]:+g}$ kJ (ماص). (4) $2(-602) - (-394) = {r[3]:g}$ kJ.',
   'الكربون والهيدروجين والفلزات عناصر في صورها المستقرة: حرارة تكوينها صفر.'],
  stimulus=T(('CO(g)', 'CO'), ('CO₂(g)', 'CO2'), ('H₂O(g)', 'H2Og'), ('Al₂O₃(s)', 'Al2O3'), ('Fe₂O₃(s)', 'Fe2O3'), ('MgO(s)', 'MgO')),
  kind='حساب'))

r6 = [dH([('CO2', 1), ('H2Og', 2)], [('CH4', 1)]),
      dH([('N2O', 1), ('H2Ol', 2)], [('NH4NO3', 1)]), dH([('Al2SO43', 1), ('H2Og', 12)], [('alum12', 1)]), dH([('Al2O3', 1), ('H2Og', 3)], [('AlOH3', 2)]),
      dH([('H2Ol', 2)], [('H2S', 2), ('SO2', 1)]), dH([('Na2CO3', 1), ('H2Og', 1), ('CO2', 1)], [('NaHCO3', 2)])]
L.append(XQ('426–427',
  ('وازن المعادلات ثم احسب حرارة كل تفاعل من الجدول: (1) CH₄ + O₂ → CO₂ + H₂O(g). (2) NH₄NO₃(s) → N₂O(g) + H₂O(l). (3) Al₂(SO₄)₃·12H₂O(s) → Al₂(SO₄)₃(s) + H₂O(g). (4) Al(OH)₃(s) → Al₂O₃(s) + H₂O(g). (5) H₂S(g) + SO₂(g) → S(s) + H₂O(l). (6) NaHCO₃(s) → Na₂CO₃(s) + H₂O(g) + CO₂(g).',
   'Balance the equations, then calculate each heat of reaction from the table: (1) CH₄ + O₂ → CO₂ + H₂O(g). (2) NH₄NO₃(s) → N₂O(g) + H₂O(l). (3) Al₂(SO₄)₃·12H₂O(s) → Al₂(SO₄)₃(s) + H₂O(g). (4) Al(OH)₃(s) → Al₂O₃(s) + H₂O(g). (5) H₂S(g) + SO₂(g) → S(s) + H₂O(l). (6) NaHCO₃(s) → Na₂CO₃(s) + H₂O(g) + CO₂(g).'),
  ('ما حرارة كل تفاعل للمعادلة الموزونة بأصغر أعداد صحيحة؟', 'What is the heat of each reaction for the equation balanced with the smallest integers?'),
  ' · '.join(f'({i + 1}) {kjt(x)}' for i, x in enumerate(r6)),
  [(' · '.join(f'({i + 1}) {kjt(x)}' for i, x in enumerate([dH([('CO2', 1), ('H2Og', 1)], [('CH4', 1)]), r6[1], r6[2], dH([('Al2O3', 1), ('H2Og', 1)], [('AlOH3', 1)]), dH([('H2Ol', 1)], [('H2S', 1), ('SO2', 1)]), dH([('Na2CO3', 1), ('H2Og', 1), ('CO2', 1)], [('NaHCO3', 1)])])), 'حُسبت الحرارة من المعادلات غير الموزونة.'),
   (' · '.join(f'({i + 1}) {kjt(x)}' for i, x in enumerate([dH([('CO2', 1), ('H2Ol', 2)], [('CH4', 1)]), r6[1], dH([('Al2SO43', 1), ('H2Ol', 12)], [('alum12', 1)]), dH([('Al2O3', 1), ('H2Ol', 3)], [('AlOH3', 2)]), r6[4], dH([('Na2CO3', 1), ('H2Ol', 1), ('CO2', 1)], [('NaHCO3', 2)])])), 'استُعملت حرارة تكوين الماء السائل (−286) حيث الماء بخار.'),
   (' · '.join(f'({i + 1}) {kjt(-x)}' for i, x in enumerate(r6)), 'عُكست الإشارات (المتفاعلات − النواتج).')],
  ['(1) $\\text{CH}_4 + 2\\text{O}_2 \\to \\text{CO}_2 + 2\\text{H}_2\\text{O}$: $-394 + 2(-242) - (-74.9) = -803.1$. (2) $\\text{NH}_4\\text{NO}_3 \\to \\text{N}_2\\text{O} + 2\\text{H}_2\\text{O}$: $82.4 - 572 + 365 = -124.6$.',
   '(3) يخرج 12 H₂O(g): $-3222 + 12(-242) + 6059 = -67$. (4) $2\\text{Al(OH)}_3 \\to \\text{Al}_2\\text{O}_3 + 3\\text{H}_2\\text{O}$: $-1671 - 726 + 2570 = +173$.',
   '(5) $2\\text{H}_2\\text{S} + \\text{SO}_2 \\to 3\\text{S} + 2\\text{H}_2\\text{O}$: $-572 + 40.2 + 297 = -234.8$. (6) $2\\text{NaHCO}_3 \\to \\text{Na}_2\\text{CO}_3 + \\text{H}_2\\text{O} + \\text{CO}_2$: $-1132 - 242 - 394 + 1896 = +128$ kJ.'],
  stimulus=T(('CH₄(g)', 'CH4'), ('CO₂(g)', 'CO2'), ('H₂O(g)', 'H2Og'), ('H₂O(l)', 'H2Ol'), ('NH₄NO₃(s)', 'NH4NO3'), ('N₂O(g)', 'N2O'), ('Al₂(SO₄)₃(s)', 'Al2SO43'),
             ('Al₂(SO₄)₃·12H₂O(s)', 'alum12'), ('Al(OH)₃(s)', 'AlOH3'), ('Al₂O₃(s)', 'Al2O3'), ('H₂S(g)', 'H2S'), ('SO₂(g)', 'SO2'), ('NaHCO₃(s)', 'NaHCO3'), ('Na₂CO₃(s)', 'Na2CO3')),
  kind='حساب'))

s8 = [dH([('Na+', 2), ('CO3--', 1)], [('Na2CO3', 1)]), dH([('Ag+', 1), ('NO3-', 1)], [('AgNO3', 1)]),
      dH([('Cu++', 1), ('SO4--', 1), ('H2Ol', 5)], [('CuSO45', 1)]), dH([('Na+', 2), ('CO3--', 1), ('H2Ol', 10)], [('soda10', 1)])]
L.append(XQ('428–429',
  ('حرارة الذوبان = حرارة تكوين الأيونات المميهة (وماء التبلّر السائل) − حرارة تكوين الصلب. استعمل الجدول.', 'Heat of solution = heats of formation of the hydrated ions (and the liquid crystal water) − heat of formation of the solid. Use the table.'),
  ('ما حرارة ذوبان: Na₂CO₃ اللامائي، وAgNO₃، وCuSO₄·5H₂O، وNa₂CO₃·10H₂O؟', 'What is the heat of solution of anhydrous Na₂CO₃, AgNO₃, CuSO₄·5H₂O and Na₂CO₃·10H₂O?'),
  P(*[kjm(x) for x in s8]),
  [(P(kjm(dH([('Na+', 1), ('CO3--', 1)], [('Na2CO3', 1)])), kjm(s8[1]), kjm(s8[2]), kjm(dH([('Na+', 1), ('CO3--', 1), ('H2Ol', 10)], [('soda10', 1)]))), 'أُخذ أيون Na⁺ واحد بدل اثنين في صيغتي الكربونات.'),
   (P(kjm(s8[0]), kjm(s8[1]), kjm(dH([('Cu++', 1), ('SO4--', 1)], [('CuSO45', 1)])), kjm(dH([('Na+', 2), ('CO3--', 1)], [('soda10', 1)]))), 'نُسي ماء التبلّر الذي يصبح جزءًا من المذيب.'),
   (P(*[kjm(-x) for x in s8]), 'عُكست الإشارة.')],
  ['$\\text{Na}_2\\text{CO}_3(s) \\to 2\\text{Na}^+ + \\text{CO}_3^{2-}$: $2(-240) - 677 + 1132 = -25$. $\\text{AgNO}_3 \\to \\text{Ag}^+ + \\text{NO}_3^-$: $106 - 207 + 123 = +22$ kJ/mol.',
   '$\\text{CuSO}_4\\cdot5\\text{H}_2\\text{O} \\to \\text{Cu}^{2+} + \\text{SO}_4^{2-} + 5\\text{H}_2\\text{O(l)}$: $65 - 898 - 1430 + 2280 = +17$ kJ/mol.',
   '$\\text{Na}_2\\text{CO}_3\\cdot10\\text{H}_2\\text{O}$: $-480 - 677 - 2860 + 4082 = +65$ kJ/mol؛ ذوبان البلورات المائية ماص بينما ذوبان اللامائي طارد.'],
  stimulus=T(('Na₂CO₃(s)', 'Na2CO3'), ('Na₂CO₃·10H₂O(s)', 'soda10'), ('AgNO₃(s)', 'AgNO3'), ('CuSO₄·5H₂O(s)', 'CuSO45'), ('H₂O(l)', 'H2Ol'),
             ('Na⁺(aq)', 'Na+'), ('CO₃²⁻(aq)', 'CO3--'), ('Ag⁺(aq)', 'Ag+'), ('NO₃⁻(aq)', 'NO3-'), ('Cu²⁺(aq)', 'Cu++'), ('SO₄²⁻(aq)', 'SO4--')),
  kind='حساب', note='(تكييف: في جدول المرجع «CuSO₄×H₂O ‏−2280»، والقيمة لخماسي الماء CuSO₄·5H₂O.)'))

s9 = [dH([('Mg++', 1)], [('H+', 2)]), dH([('Cu++', 1)], [('Ag+', 2)]), dH([('K+', 1), ('OH-', 1)], [('H2Ol', 1)]), dH([('Ca++', 1), ('OH-', 2)], [('H2Ol', 2)])]
L.append(XQ('430–431',
  ('تفاعلات فلزات في محاليل مائية (معادلات أيونية؛ الجدول لحرارة تكوين الأيونات المميهة، وحرارة H⁺(aq) صفر).', 'Reactions of metals in aqueous solutions (ionic equations; the table gives heats of formation of hydrated ions, H⁺(aq) is zero).'),
  ('ما حرارة: Mg مع HCl، وصفيحة Cu في محلول AgNO₃، وK مع فائض الماء، وCa مع فائض الماء (لكل مول فلز)؟', 'What is the heat of: Mg with HCl, a Cu plate in AgNO₃ solution, K with excess water, Ca with excess water (per mol metal)?'),
  P(*[kjm(x) for x in s9]),
  [(P(kjm(s9[0]), kjm(dH([('Cu++', 1)], [('Ag+', 1)])), kjm(s9[2]), kjm(s9[3])), 'في Cu/Ag⁺ أُخذ أيون فضة واحد، والنحاس يختزل اثنين.'),
   (P(kjm(s9[0]), kjm(s9[1]), kjm(dH([('K+', 1), ('OH-', 1)], [])), kjm(dH([('Ca++', 1), ('OH-', 2)], []))), 'نُسيت حرارة تكوين الماء المتفاعل.'),
   (P(kjm(s9[0]), kjm(s9[1]), kjm(dH([('K+', 1), ('OH-', 1)], [('H2Og', 1)])), kjm(dH([('Ca++', 1), ('OH-', 2)], [('H2Og', 2)]))), 'استُعملت حرارة تكوين بخار الماء لا السائل.')],
  ['المغنيسيوم مع الحمض: $\\text{Mg} + 2\\text{H}^+ \\to \\text{Mg}^{2+} + \\text{H}_2$: $-462$. $\\text{Cu} + 2\\text{Ag}^+ \\to \\text{Cu}^{2+} + 2\\text{Ag}$: $65 - 2(106) = -147$ kJ.',
   'البوتاسيوم مع الماء السائل: $\\text{K} + \\text{H}_2\\text{O} \\to \\text{K}^+ + \\text{OH}^- + \\tfrac12\\text{H}_2$: $-252 - 230 + 286 = -196$ kJ.',
   'الكالسيوم مع الماء: $\\text{Ca} + 2\\text{H}_2\\text{O} \\to \\text{Ca}^{2+} + 2\\text{OH}^- + \\text{H}_2$: $-543 - 460 + 572 = -431$ kJ.'],
  stimulus=T(('Mg²⁺(aq)', 'Mg++'), ('Cu²⁺(aq)', 'Cu++'), ('Ag⁺(aq)', 'Ag+'), ('K⁺(aq)', 'K+'), ('Ca²⁺(aq)', 'Ca++'), ('OH⁻(aq)', 'OH-'), ('H₂O(l)', 'H2Ol'), ('H₂O(g)', 'H2Og')),
  kind='حساب'))

s10 = [dH([('AgCl', 1)], [('Ag+', 1), ('Cl-', 1)]), dH([('Ag2O', 1), ('H2Ol', 1)], [('Ag+', 2), ('OH-', 2)]), dH([('H2Ol', 1)], [('H+', 1), ('OH-', 1)]),
       dH([('Na+', 1), ('H2Ol', 1)], [('NaOH', 1)]), dH([('Ca++', 1), ('CO2', 1), ('H2Ol', 1)], [('CaCO3', 1)])]
L.append(XQ('432–434',
  ('تفاعلات في المحاليل المخففة: الأيونات المتفرجة لا تدخل الحساب. استعمل الجدول.', 'Reactions in dilute solutions: spectator ions do not enter the calculation. Use the table.'),
  ('ما حرارة: AgNO₃ + NaCl، و2 AgNO₃ + 2 NaOH (يتكوّن Ag₂O)، والتعادل HCl + NaOH، وNaOH(s) في HCl، والحجر الجيري في HCl؟', 'What is the heat of: AgNO₃ + NaCl, 2 AgNO₃ + 2 NaOH (Ag₂O forms), HCl + NaOH neutralisation, NaOH(s) in HCl, limestone in HCl?'),
  P(*[kjt(x) for x in s10]),
  [(P(kjt(s10[0]), kjt(s10[1]), kjt(s10[2]), kjt(s10[3]), kjt(dH([('Ca++', 1), ('CO2', 1), ('H2Ol', 1)], [('CaCO3', 1), ('Cl-', 2)]))), 'في الحجر الجيري أُدخلت أيونات Cl⁻ المتفرجة في المتفاعلات.'),
   (P(kjt(s10[0]), kjt(s10[1]), kjt(s10[2]), kjt(dH([('Na+', 1), ('OH-', 1)], [('NaOH', 1)])), kjt(s10[4])), 'لـ NaOH(s) حُسبت حرارة الذوبان وحدها ونُسي التعادل.'),
   (P(kjt(s10[0]), kjt(dH([('Ag2O', 1)], [('Ag+', 2), ('OH-', 2)])), kjt(s10[2]), kjt(s10[3]), kjt(s10[4])), 'في تكوين Ag₂O نُسي الماء الناتج.')],
  ['$\\text{Ag}^+ + \\text{Cl}^- \\to \\text{AgCl}$: $-127 - 106 + 168 = -65$. $2\\text{Ag}^+ + 2\\text{OH}^- \\to \\text{Ag}_2\\text{O} + \\text{H}_2\\text{O}$: $-30.6 - 286 - 212 + 460 = -68.6$ kJ.',
   '$\\text{H}^+ + \\text{OH}^- \\to \\text{H}_2\\text{O}$: $-286 + 230 = -56$ kJ (ومع ماء الجير لـ 2 HCl: $-112$ kJ).',
   '$\\text{NaOH(s)} + \\text{H}^+ \\to \\text{Na}^+ + \\text{H}_2\\text{O}$: $-240 - 286 + 428 = -98$. $\\text{CaCO}_3 + 2\\text{H}^+ \\to \\text{Ca}^{2+} + \\text{CO}_2 + \\text{H}_2\\text{O}$: $-543 - 394 - 286 + 1208 = -15$ kJ.'],
  stimulus=T(('AgCl(s)', 'AgCl'), ('Ag₂O(s)', 'Ag2O'), ('NaOH(s)', 'NaOH'), ('CaCO₃(s)', 'CaCO3'), ('CO₂(g)', 'CO2'), ('H₂O(l)', 'H2Ol'),
             ('Ag⁺(aq)', 'Ag+'), ('Cl⁻(aq)', 'Cl-'), ('OH⁻(aq)', 'OH-'), ('Na⁺(aq)', 'Na+'), ('Ca²⁺(aq)', 'Ca++')),
  kind='حساب'))

L.append(XQ('435, 436-A',
  ('(1) الاحتراق التام للإيثين: C₂H₄(g) + 3 O₂ → 2 CO₂(g) + 2 H₂O(g)، ΔrH = −1324.6 kJ/mol. (2) الاحتراق التام لمول من الإيثانول السائل يحرّر 1236.2 kJ ويتكوّن بخار الماء وCO₂. (3) ΔfH[CO] = −111، ΔfH[CO₂] = −394، ΔU(O₂) = 500، E(C=O) = 725 kJ/mol. (CO₂ ‏−394، H₂O(g) ‏−242)',
   '(1) Complete combustion of ethene: C₂H₄(g) + 3 O₂ → 2 CO₂(g) + 2 H₂O(g), ΔrH = −1324.6 kJ/mol. (2) Complete combustion of 1 mol liquid ethanol releases 1236.2 kJ, forming water vapour and CO₂. (3) ΔfH[CO] = −111, ΔfH[CO₂] = −394, ΔU(O₂) = 500, E(C=O) = 725 kJ/mol. (CO₂ −394, H₂O(g) −242)'),
  ('ما حرارة تكوين الإيثين والإيثانول، وطاقة الرابطة بين الكربون والأكسجين في CO؟', 'What are the heats of formation of ethene and ethanol, and the C–O bond energy in carbon monoxide?'),
  P('C₂H₄ +52.6', 'C₂H₅OH −277.8', 'E(CO) 917 kJ/mol'),
  [(P('C₂H₄ −52.6', 'C₂H₅OH +277.8', 'E(CO) 917 kJ/mol'), 'عُكست الإشارة: حرارة التكوين = Σ النواتج − ΔrH.'),
   (P('C₂H₄ +52.6', 'C₂H₅OH −409.8', 'E(CO) 917 kJ/mol'), 'في الإيثانول استُعملت حرارة الماء السائل، والناتج بخار.'),
   (P('C₂H₄ +52.6', 'C₂H₅OH −277.8', 'E(CO) 361 kJ/mol'), 'في CO نُسي تسامي الكربون (556 kJ/mol) المحسوب من CO₂.')],
  ['(1) $-1324.6 = 2(-394) + 2(-242) - \\Delta_f H$ ⇒ $\\Delta_f H(\\text{C}_2\\text{H}_4) = +52.6$ kJ/mol.',
   '(2) $\\text{C}_2\\text{H}_5\\text{OH} + 3\\text{O}_2 \\to 2\\text{CO}_2 + 3\\text{H}_2\\text{O(g)}$: $-1236.2 = -788 - 726 - \\Delta_f H$ ⇒ $-277.8$ kJ/mol.',
   '(3) من CO₂: $X + 500 - 2(725) = -394$ ⇒ تسامي C ‏$X = 556$؛ CO: $556 + 250 - E = -111$ ⇒ $E = 917$ kJ/mol.'],
  kind='حساب', note='(في المرجع «2 CO(g)» في معادلة احتراق الإيثين خطأ طباعي، والصحيح 2 CO₂(g) كما يدل السياق. تُركت 436-B: معطياتها تعطي E(C–H) ‏≈ 260 kJ/mol وهي قيمة بعيدة عن الواقع.)'))

write('../questions/5-2.json', 'حرارة التفاعل', L)
