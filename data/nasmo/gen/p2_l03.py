# الجزء 2، الدرس 3: مسائل مخاليط الغازات 2 — احتراق الغازات في الهواء (203–218) بأسلوب السؤال المطوَّر
# الهواء: 21% O₂ و79% N₂ بالحجم (ما لم يُذكر هواء مُغنى بالأكسجين).
from qlib import *
VS, VN = 24.5, 22.41
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
AIR = 'الهواء: 21% O₂ و79% N₂ بالحجم'
AIR_EN = 'air: 21% O₂, 79% N₂ by volume'
# الغاز: (الصيغة، C، H، O، M)
G = {'CH4': ('CH₄', 1, 4, 0, 16), 'C2H6': ('C₂H₆', 2, 6, 0, 30), 'C3H8': ('C₃H₈', 3, 8, 0, 44), 'C4H10': ('C₄H₁₀', 4, 10, 0, 58),
     'CO': ('CO', 1, 0, 1, 28), 'H2': ('H₂', 0, 2, 0, 2), 'C2H2': ('C₂H₂', 2, 2, 0, 26)}
EQ = {'CH4': 'CH₄ + 2 O₂ → CO₂ + 2 H₂O', 'C2H6': 'C₂H₆ + 3.5 O₂ → 2 CO₂ + 3 H₂O', 'C3H8': 'C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O',
      'C4H10': 'C₄H₁₀ + 6.5 O₂ → 4 CO₂ + 5 H₂O', 'CO': 'CO + 0.5 O₂ → CO₂', 'H2': 'H₂ + 0.5 O₂ → H₂O', 'C2H2': 'C₂H₂ + 2.5 O₂ → 2 CO₂ + H₂O'}
o2 = lambda k: G[k][1] + G[k][2]/4 - G[k][3]/2
need = lambda mix: sum(v*o2(k) for k, v in mix.items())
co2 = lambda mix: sum(v*G[k][1] for k, v in mix.items())
h2o = lambda mix: sum(v*G[k][2]/2 for k, v in mix.items())

def burn(mix, supply=None, exc=0.0, fO=0.21, water=False):
    """نواتج الاحتراق: supply حجم O₂ المُدخل (أو فائض نسبي exc). يعيد قاموس الحجوم."""
    n = need(mix); S = supply if supply is not None else n*(1 + exc)
    d = {'CO₂': co2(mix), 'O₂': S - n, 'N₂': S*(1 - fO)/fO}
    if water: d['H₂O'] = h2o(mix)
    return d

def comp(d, n=3, keys=None):
    T = sum(d.values()); ks = keys or [k for k in d if d[k] > 1e-12]
    return P(*[f'{k} {g(d[k]/T*100, n)}%' for k in ks])

def eqs(mix): return '، '.join(EQ[k] for k in mix)

# ---- 203: O₂ اللازم لـ C₂H₆ وCO ----
L.append(XQ('203',
  ('يجهّز مختبر لتحليل الوقود جدولًا لحاجة الغازات إلى الأكسجين. في تجربتين يُحرق 1.0 dm³ من الإيثان، ثم 3.0 dm³ من أول أكسيد الكربون احتراقًا تامًا، وكل الحجوم مقيسة في الظروف نفسها.',
   'A fuel-analysis laboratory prepares a table of the oxygen demand of gases. In two runs 1.0 dm³ of ethane and then 3.0 dm³ of carbon monoxide are burned completely, all volumes measured in the same state.'),
  ('ما حجم الأكسجين اللازم في كل تجربة؟', 'What volume of oxygen is needed in each run?'),
  P('C₂H₆: 3.5 dm³', 'CO: 1.5 dm³'),
  [(P('C₂H₆: 7.0 dm³', 'CO: 1.5 dm³'), 'أُخذ المعامل 7 من المعادلة 2 C₂H₆ + 7 O₂ دون قسمته على 2.'),
   (P('C₂H₆: 3.5 dm³', 'CO: 3.0 dm³'), 'أُخذت نسبة CO : O₂ = 1 : 1 بدل 2 : 1.'),
   (P('C₂H₆: 5.0 dm³', 'CO: 1.5 dm³'), 'عُدّت ذرات الأكسجين في النواتج (2×2 + 3×1 = 7) ثم أُضيف أكسجين بدل القسمة على 2 (الصحيح 7/2 = 3.5 جزيء O₂).')],
  ['بحسب قانون أفوجادرو، نسبة الحجوم في الظروف نفسها = نسبة المعاملات.',
   'C₂H₆ + 3.5 O₂ → 2 CO₂ + 3 H₂O، فـ $V(\\text{O}_2) = 3.5\\times1.0 = 3.5\\ \\text{dm}^3$.',
   'CO + 0.5 O₂ → CO₂، فـ $V(\\text{O}_2) = 0.5\\times3.0 = 1.5\\ \\text{dm}^3$.'],
  level='تطبيق', diff='متوسط', order='asc'))

# ---- 204-A: 30% C₂H₆ + 70% CH₄ ----
mix = {'C2H6': 0.3, 'CH4': 0.7}; n = need(mix)
L.append(XQ('204-A',
  (f'غاز طبيعي مستخرج من حقل يحتوي 30% إيثان و70% ميثان بالحجم. يريد مهندس تصميم موقد يحرق 1.0 dm³ منه احتراقًا تامًا ({AIR}، والحجوم كلها في الظروف نفسها).',
   f'Natural gas from a field contains 30% ethane and 70% methane by volume. An engineer designs a burner that burns 1.0 dm³ of it completely ({AIR_EN}; all volumes in the same state).'),
  ('ما حجم الأكسجين اللازم، وما حجم الهواء اللازم؟', 'What volume of oxygen is needed, and what volume of air?'),
  P(f'O₂ {g(n)} dm³', f'{g(n/0.21)} dm³'),
  [(P(f'O₂ {g(0.3*7 + 0.7*2)} dm³', f'{g((0.3*7 + 0.7*2)/0.21)} dm³'), 'أُخذ معامل O₂ للإيثان 7 (من 2 C₂H₆ + 7 O₂) لكل mol إيثان.'),
   (P(f'O₂ {g(n)} dm³', f'{g(n*0.21)} dm³'), 'ضُرب حجم الأكسجين في 0.21 بدل القسمة عليه.'),
   (P(f'O₂ {g(n)} dm³', f'{g(n/0.79)} dm³'), 'قُسم على نسبة النيتروجين 0.79 بدل نسبة الأكسجين 0.21.')],
  [eqs(mix) + '.',
   f'$V(\\text{{O}}_2) = 0.30\\times3.5 + 0.70\\times2 = {g(n)}\\ \\text{{dm}}^3$.',
   f'$V_\\text{{هواء}} = {g(n)}/0.21 = {g(n/0.21)}\\ \\text{{dm}}^3$.'],
  order='asc'))

# ---- 204-B: بروبان–بيوتان، الكثافة النسبية للهواء 1.862 ----
Mb = 1.862*29; xb = (Mb - 44)/14; mix = {'C3H8': 1 - xb, 'C4H10': xb}; n = need(mix)*5
L.append(XQ('204-B',
  ('أسطوانة غاز طبخ (بروبان وبيوتان) قيست كثافة غازها النسبية إلى الهواء ($M_\\text{air} = 29$ g/mol) فكانت 1.862. يُحرق 5.0 dm³ منها احتراقًا تامًا (الحجوم في الظروف نفسها).',
   'The gas of a cooking-gas cylinder (propane and butane) has a relative density referred to air ($M_\\text{air} = 29$ g/mol) of 1.862. 5.0 dm³ of it is burned completely (volumes in the same state).'),
  ('ما النسبة الحجمية للبيوتان في الغاز، وما حجم الأكسجين اللازم؟', 'What is the percentage by volume of butane in the gas, and what volume of oxygen is needed?'),
  P(f'C₄H₁₀ {g(xb*100)}%', f'O₂ {g(n)} dm³'),
  [(P(f'C₄H₁₀ {g((1 - xb)*100)}%', f'O₂ {g(5*(xb*5 + (1 - xb)*6.5))} dm³'), 'بُدّلت النسبتان: حُسبت نسبة البروبان على أنها البيوتان.'),
   (P(f'C₄H₁₀ {g(xb*100)}%', f'O₂ {g(5*5.75)} dm³'), 'أُخذ متوسط حاجة الغازين (5 + 6.5)/2 دون مراعاة النسب.'),
   (P(f'C₄H₁₀ {g(xb*100)}%', f'O₂ {g(n/0.21)} dm³'), 'هذا حجم الهواء لا الأكسجين.')],
  [f'$\\bar{{M}} = 1.862\\times29 = {g(Mb, 4)}\\ \\text{{g/mol}}$، و$44(1 - x) + 58x = {g(Mb, 4)}$ ⇒ $x(\\text{{C}}_4\\text{{H}}_{{10}}) = {g(xb)}$.',
   eqs(mix) + '.',
   f'لكل 1 dm³: $5\\times{g(1 - xb)} + 6.5\\times{g(xb)} = {g(n/5)}\\ \\text{{dm}}^3$، ولـ 5.0 dm³: $V(\\text{{O}}_2) = {g(n)}\\ \\text{{dm}}^3$.'],
  order='asc'))

# ---- 205 (A، B، C): الهواء لـ CH₄ وC₃H₈ ونسبة الهيدروجين إلى الهواء ----
L.append(XQ('205',
  (f'يحسب فني صيانة أفران حجم الهواء ({AIR}) اللازم لثلاثة استعمالات، والحجوم كلها في الظروف نفسها: (1) احتراق 3.0 dm³ من الميثان، (2) احتراق 1.0 dm³ من البروبان، (3) خليط «الغاز المتفجر» من الهيدروجين والهواء بالنسبة المثلى (الحسابية) لمشعل لحام.',
   f'A furnace maintenance technician calculates the volume of air ({AIR_EN}) needed for three uses, all volumes in the same state: (1) burning 3.0 dm³ methane, (2) burning 1.0 dm³ propane, (3) an oxyhydrogen mixture of hydrogen and air in the optimal (stoichiometric) ratio for a welding torch.'),
  ('أي مجموعة نتائج صحيحة؟', 'Which set of results is correct?'),
  P(f'{g(6/0.21)} dm³', f'{g(5/0.21)} dm³', f'H₂ : air = 1 : {g(0.5/0.21)}'),
  [(P('6.0 dm³', '5.0 dm³', 'H₂ : air = 2 : 1'), 'هذه حجوم الأكسجين لا الهواء، ونسبة H₂ : O₂ لا H₂ : الهواء.'),
   (P(f'{g(3/0.21)} dm³', f'{g(5/0.21)} dm³', f'H₂ : air = 1 : {g(0.5/0.21)}'), 'أُخذت نسبة CH₄ : O₂ = 1 : 1 بدل 1 : 2.'),
   (P(f'{g(6/0.21)} dm³', f'{g(5/0.21)} dm³', f'H₂ : air = 1 : {g(1/0.21)}'), 'أُخذت نسبة H₂ : O₂ = 1 : 1 بدل 2 : 1.')],
  ['CH₄ + 2 O₂ → CO₂ + 2 H₂O: $V(\\text{O}_2) = 6.0\\ \\text{dm}^3$، والهواء $6.0/0.21 = ' + g(6/0.21) + '\\ \\text{dm}^3$.',
   'C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O: $V(\\text{O}_2) = 5.0\\ \\text{dm}^3$، والهواء $5.0/0.21 = ' + g(5/0.21) + '\\ \\text{dm}^3$.',
   '2 H₂ + O₂ → 2 H₂O: لكل 1 dm³ من H₂ يلزم 0.5 dm³ من O₂ أي $0.5/0.21 = ' + g(0.5/0.21) + '\\ \\text{dm}^3$ من الهواء.'],
  kind='استنتاج'))

# ---- 206 (A+B): أيهما يحتاج هواءً أكثر ----
mixA = {'C2H6': 0.4, 'CH4': 0.6}; aA = need(mixA)/0.21
Mb = 2.000*VS; xb = (Mb - 44)/14; mixB = {'C3H8': 1 - xb, 'C4H10': xb}; aB = need(mixB)/0.21
L.append(XQ('206',
  (f'تقارن شركة غاز بين وقودين لتسخين المياه: الأول غاز طبيعي (40% إيثان و60% ميثان بالحجم)، والثاني غاز بروبان–بيوتان كثافته 2.000 g/dm³ في الظروف القياسية. يُحرق 1.0 dm³ من كل منهما ({AIR}، والحجوم في الظروف نفسها).',
   f'A gas company compares two water-heating fuels: natural gas (40% ethane, 60% methane by volume) and a propane–butane gas of density 2.000 g/dm³ in standard state. 1.0 dm³ of each is burned ({AIR_EN}; volumes in the same state).'),
  ('ما حجم الهواء اللازم لكل منهما؟', 'What volume of air does each need?'),
  P(f'{g(aA)} dm³', f'{g(aB)} dm³'),
  [(P(f'{g(need(mixA))} dm³', f'{g(need(mixB))} dm³'), 'هذان حجما الأكسجين لا الهواء.'),
   (P(f'{g(aA)} dm³', f'{g(need({"C3H8": xb, "C4H10": 1 - xb})/0.21)} dm³'), 'بُدّلت نسبتا البروبان والبيوتان في الوقود الثاني.'),
   (P(f'{g(aA)} dm³', f'{g(need({"C3H8": 1 - (2.000*VN - 44)/14, "C4H10": (2.000*VN - 44)/14})/0.21)} dm³'), 'حُسبت الكتلة المولية بالحجم المولاري العادي (2.000 × 22.41).')],
  [f'الأول: $V(\\text{{O}}_2) = 0.4\\times3.5 + 0.6\\times2 = {g(need(mixA))}\\ \\text{{dm}}^3$، والهواء ${g(aA)}\\ \\text{{dm}}^3$.',
   f'الثاني: $\\bar{{M}} = 2.000\\times24.5 = {g(Mb)}\\ \\text{{g/mol}}$ ⇒ $x(\\text{{C}}_4\\text{{H}}_{{10}}) = ({g(Mb)} - 44)/14 = {g(xb)}$.',
   f'$V(\\text{{O}}_2) = 5\\times{g(1 - xb)} + 6.5\\times{g(xb)} = {g(need(mixB))}\\ \\text{{dm}}^3$، والهواء ${g(aB)}\\ \\text{{dm}}^3$.'],
  order='asc'))

# ---- 207 (A+B): الهواء الحسابي لـ CH₄ وCO ----
dA, dB = burn({'CH4': 1}), burn({'CO': 1})
L.append(XQ('207',
  (f'يعاير فني جهاز تحليل غازات العادم بحرق الميثان، ثم أول أكسيد الكربون، كلٌّ بالكمية الحسابية تمامًا من الهواء ({AIR}). يُكثَّف بخار الماء قبل التحليل.',
   f'A technician calibrates an exhaust-gas analyser by burning methane and then carbon monoxide, each in exactly the stoichiometric amount of air ({AIR_EN}). Water vapour is condensed before analysis.'),
  ('ما النسبة الحجمية لـ CO₂ في الغاز الجاف الناتج في كل حالة؟', 'What is the percentage by volume of CO₂ in the dry gas formed in each case?'),
  P(f'CH₄: CO₂ {g(dA["CO₂"]/(dA["CO₂"] + dA["N₂"])*100)}%', f'CO: CO₂ {g(dB["CO₂"]/(dB["CO₂"] + dB["N₂"])*100)}%'),
  [(P(f'CH₄: CO₂ {g(1/(3 + dA["N₂"])*100)}%', f'CO: CO₂ {g(dB["CO₂"]/(dB["CO₂"] + dB["N₂"])*100)}%'), 'لم يُكثَّف بخار الماء (حُسب 2 mol H₂O في الغاز).'),
   (P(f'CH₄: CO₂ {g(1/(1 + 8)*100)}%', f'CO: CO₂ {g(1/(1 + 2)*100)}%'), 'قُرّب الهواء إلى 20% O₂ و80% N₂ (4 mol N₂ لكل mol O₂).'),
   (P(f'CH₄: CO₂ {g(1/(1 + 2*0.79/0.21 + 2)*100)}%', f'CO: CO₂ {g(1/(1 + 0.5*0.79/0.21 + 0.5)*100)}%'), 'عومل الأكسجين المستهلك كأنه باقٍ في الغاز الناتج.')],
  [f'CH₄ + 2 O₂ → CO₂ + 2 H₂O: مع 2 mol O₂ يدخل $2\\times79/21 = {g(dA["N₂"], 4)}\\ \\text{{mol}}$ N₂.',
   f'الغاز الجاف: 1 mol CO₂ + {g(dA["N₂"], 4)} mol N₂، فـ CO₂ $= {g(1/(1 + dA["N₂"])*100)}\\%$.',
   f'CO + 0.5 O₂ → CO₂: N₂ $= 0.5\\times79/21 = {g(dB["N₂"], 4)}$، فـ CO₂ $= 1/{g(1 + dB["N₂"], 4)} = {g(1/(1 + dB["N₂"])*100)}\\%$.'],
  diff='متوسط', order='asc'))

# ---- 208-A: 30% C₂H₆ + 70% C₃H₈ بالهواء الحسابي ----
mix = {'C2H6': 0.3, 'C3H8': 0.7}; d = burn(mix); n = need(mix)
L.append(XQ('208-A',
  (f'يُحرق غاز صناعي يحتوي 30% إيثان و70% بروبان بالحجم في كمية حسابية تمامًا من الهواء ({AIR})، ثم يُكثَّف الماء.',
   f'An industrial gas containing 30% ethane and 70% propane by volume is burned in exactly the stoichiometric amount of air ({AIR_EN}), and the water is then condensed.'),
  ('ما التركيب بالنسبة المئوية الحجمية للغاز الجاف الناتج؟', 'What is the percentage by volume composition of the dry gas formed?'),
  comp(d, keys=['CO₂', 'N₂']),
  [(comp(burn(mix, water=True), keys=['CO₂', 'N₂']).split(' · ')[0] + ' · ' + f'N₂ {g(d["N₂"]/(d["CO₂"] + d["N₂"] + h2o(mix))*100)}% · H₂O {g(h2o(mix)/(d["CO₂"] + d["N₂"] + h2o(mix))*100)}%', 'لم يُكثَّف بخار الماء.'),
   (P(f'CO₂ {g(1.7/(1.7 + d["N₂"])*100)}%', f'N₂ {g(d["N₂"]/(1.7 + d["N₂"])*100)}%'), 'حُسب CO₂ بمعامل 1 لكل غاز (عدد مولات الغاز لا ذرات الكربون).'),
   (P(f'CO₂ {g(d["CO₂"]/(d["CO₂"] + 4*n)*100)}%', f'N₂ {g(4*n/(d["CO₂"] + 4*n)*100)}%'), 'قُرّب الهواء إلى 20% O₂ و80% N₂.')],
  [eqs(mix) + '.',
   f'لكل 1 mol من الغاز: $n(\\text{{O}}_2) = 0.3\\times3.5 + 0.7\\times5 = {g(n)}$، و$n(\\text{{CO}}_2) = 0.3\\times2 + 0.7\\times3 = {g(d["CO₂"])}$.',
   f'$n(\\text{{N}}_2) = {g(n)}\\times79/21 = {g(d["N₂"], 4)}\\ \\text{{mol}}$.',
   f'الغاز الجاف: CO₂ $= {g(d["CO₂"])}/{g(d["CO₂"] + d["N₂"], 4)} = {g(d["CO₂"]/(d["CO₂"] + d["N₂"])*100)}\\%$ والباقي N₂.'],
  order='asc'))

# ---- 208-B: CH₄ + CO، 100.0 cm³ كتلتها 0.0702 g ----
Mb = 0.0702/0.1*VS; xco = (Mb - 16)/12; mix = {'CH4': 1 - xco, 'CO': xco}; d = burn(mix)
L.append(XQ('208-B',
  (f'غاز مخلّفات في مصفاة يحتوي الميثان وأول أكسيد الكربون. كتلة 100.0 cm³ منه في الظروف القياسية 0.0702 g. يُحرق الغاز بكمية حسابية من الهواء ({AIR}) ويُكثَّف الماء.',
   f'A refinery off-gas contains methane and carbon monoxide. 100.0 cm³ of it has a mass of 0.0702 g in standard state. The gas is burned in the stoichiometric amount of air ({AIR_EN}) and the water is condensed.'),
  ('ما نسبة CO في الغاز الأصلي، وما نسبة CO₂ في الغاز الجاف الناتج؟', 'What is the percentage of CO in the original gas, and the percentage of CO₂ in the dry gas formed?'),
  P(f'CO {g(xco*100)}%', f'CO₂ {g(d["CO₂"]/(d["CO₂"] + d["N₂"])*100)}%'),
  [(P(f'CO {g((1 - xco)*100)}%', f'CO₂ {g(burn({"CH4": xco, "CO": 1 - xco})["CO₂"]/sum(burn({"CH4": xco, "CO": 1 - xco}).values())*100)}%'), 'بُدّلت نسبتا الميثان وCO.'),
   (P(f'CO {g(xco*100)}%', f'CO₂ {g(1/(1 + 4*need(mix))*100)}%'), 'قُرّب الهواء إلى 20% O₂ و80% N₂ (4 mol N₂ لكل mol O₂).'),
   (P(f'CO {g(xco*100)}%', f'CO₂ {g(d["CO₂"]/(d["CO₂"] + d["N₂"] + h2o(mix))*100)}%'), 'لم يُكثَّف بخار الماء.')],
  [f'$\\bar{{M}} = (0.0702/0.1000)\\times24.5 = {g(Mb, 4)}\\ \\text{{g/mol}}$ ⇒ $16(1 - x) + 28x = {g(Mb, 4)}$ ⇒ $x(\\text{{CO}}) = {g(xco)}$.',
   f'لكل 1 mol: $n(\\text{{O}}_2) = {g(1 - xco)}\\times2 + {g(xco)}\\times0.5 = {g(need(mix))}$، و$n(\\text{{CO}}_2) = 1$ (ذرة C في كل جزيء).',
   f'$n(\\text{{N}}_2) = {g(need(mix))}\\times79/21 = {g(d["N₂"], 4)}$، فـ CO₂ $= 1/{g(1 + d["N₂"], 4)} = {g(1/(1 + d["N₂"])*100)}\\%$.'],
  order='asc'))

# ---- 209-A: 1.0 dm³ C₂H₆ + 20.0 dm³ هواء ----
mix = {'C2H6': 1}; d = burn(mix, supply=4.2); st = 3.5/0.21; ex = (20/st - 1)*100
L.append(XQ('209-A',
  ('في تجربة احتراق داخل مسعر، خُلط 1.0 dm³ من الإيثان مع 20.0 dm³ من الهواء في الظروف نفسها وأُشعل الخليط، ثم كُثّف الماء.',
   'In a combustion experiment in a calorimeter, 1.0 dm³ of ethane was mixed with 20.0 dm³ of air in the same state and ignited; the water was then condensed.'),
  ('ما النسبة المئوية لفائض الهواء، وما تركيب الغاز الجاف الناتج؟', 'What was the percentage of air excess, and what is the composition of the dry gas formed?'),
  P(f'{g(ex)}%', comp(d)),
  [(P(f'{g((1 - st/20)*100)}%', comp(d)), 'نُسب الفائض إلى الهواء المستعمل (20.0) بدل الهواء اللازم.'),
   (P(f'{g(ex)}%', comp(burn(mix, supply=4.2, water=True))), 'لم يُكثَّف بخار الماء.'),
   (P(f'{g(ex)}%', comp({'CO₂': 2, 'O₂': 0.7, 'N₂': 15.8 - 3.5*0.79/0.21})), 'طُرح نيتروجين الهواء اللازم من الغاز الناتج كأنه استُهلك.')],
  [f'C₂H₆ + 3.5 O₂ → 2 CO₂ + 3 H₂O: الهواء اللازم $3.5/0.21 = {g(st)}\\ \\text{{dm}}^3$، والفائض $(20.0 - {g(st)})/{g(st)} = {g(ex)}\\%$.',
   'في 20.0 dm³ هواء: O₂ 4.20 وN₂ 15.8 dm³؛ يبقى O₂ $4.20 - 3.5 = 0.70\\ \\text{dm}^3$ وينتج 2.0 dm³ CO₂.',
   f'الغاز الجاف $2.0 + 0.70 + 15.8 = 18.5\\ \\text{{dm}}^3$: {comp(d)}.'],
  order='asc'))

# ---- 209-B: 1.0 dm³ CO + 3.0 dm³ هواء ----
mix = {'CO': 1}; d = burn(mix, supply=0.63); st = 0.5/0.21; ex = (3/st - 1)*100; T = sum(d.values())
L.append(XQ('209-B',
  ('في تجربة لإزالة أول أكسيد الكربون من غاز عادم، خُلط 1.0 dm³ من CO مع 3.0 dm³ من الهواء في الظروف نفسها وأُحرق.',
   'In an experiment to remove carbon monoxide from an exhaust gas, 1.0 dm³ of CO was mixed with 3.0 dm³ of air in the same state and burned.'),
  ('ما النسبة المئوية لفائض الهواء، وما حجم الغاز الناتج في الظروف نفسها وتركيبه؟', 'What was the percentage of air excess, and what are the volume of the gas formed (same state) and its composition?'),
  P(f'{g(ex)}%', f'{g(T)} dm³', comp(d)),
  [(P(f'{g(ex)}%', '4.0 dm³', comp({'CO₂': 1, 'O₂': 0.63 - 0.5, 'N₂': 2.37}).replace(comp(d), comp(d))), 'افتُرض أن الحجم لا يتغير بالاحتراق، مع أن 1.5 حجم من المتفاعلات يعطي حجمًا واحدًا من CO₂.'),
   (P(f'{g((0.63/1 - 1)*100) if False else g((1 - st/3)*100)}%', f'{g(T)} dm³', comp(d)), 'نُسب الفائض إلى الهواء المستعمل بدل الهواء اللازم.'),
   (P(f'{g(d["O₂"]/T*100)}%', f'{g(T)} dm³', comp(d)), 'قُرئت نسبة الأكسجين المتبقي في الغاز الناتج على أنها نسبة فائض الهواء.')],
  [f'CO + 0.5 O₂ → CO₂: الهواء اللازم $0.5/0.21 = {g(st)}\\ \\text{{dm}}^3$، والفائض $(3.0 - {g(st)})/{g(st)} = {g(ex)}\\%$.',
   'في 3.0 dm³ هواء: O₂ 0.63 وN₂ 2.37؛ يُستهلك 0.50 O₂ ويبقى 0.13، وينتج 1.0 dm³ CO₂.',
   f'الحجم الناتج $1.0 + 0.13 + 2.37 = {g(T)}\\ \\text{{dm}}^3$ (نقص 0.5 dm³)، والتركيب: {comp(d)}.'],
  order='asc'))

# ---- 210-A: 100.0 cm³ (40% CH₄ + 60% C₂H₆) + 2.000 dm³ هواء ----
mix = {'CH4': 40, 'C2H6': 60}; n = need(mix); d = burn(mix, supply=420); T = sum(d.values()); ex = (2000/(n/0.21) - 1)*100
L.append(XQ('210-A',
  ('في مختبر لاختبار المواقد خُلط 100.0 cm³ من غاز يحتوي 40% ميثان و60% إيثان بالحجم مع 2.000 dm³ من الهواء في الظروف نفسها وأُحرق، ثم كُثّف الماء.',
   'In a burner-testing laboratory 100.0 cm³ of a gas containing 40% methane and 60% ethane by volume was mixed with 2.000 dm³ of air in the same state and burned; the water was then condensed.'),
  ('ما النسبة المئوية لفائض الهواء، وما حجم الغاز الجاف الناتج في الظروف نفسها؟', 'What was the percentage of air excess, and what is the volume of the dry gas formed in the same state?'),
  P(f'{g(ex)}%', f'{g(T, 4)} cm³'),
  [(P(f'{g(ex)}%', '2100 cm³'), 'افتُرض أن الحجم الكلي لا يتغير، مع أن الماء يُكثَّف والأكسجين يُستهلك.'),
   (P(f'{g((420/n - 1)*100*0 + (1 - n/0.21/2000)*100)}%', f'{g(T, 4)} cm³'), 'نُسب الفائض إلى الهواء المستعمل بدل الهواء اللازم.'),
   (P(f'{g(ex)}%', f'{g(T + h2o(mix), 4)} cm³'), 'لم يُكثَّف بخار الماء.')],
  [f'O₂ اللازم $= 40\\times2 + 60\\times3.5 = {g(n)}\\ \\text{{cm}}^3$، والهواء اللازم ${g(n/0.21, 4)}\\ \\text{{cm}}^3$، فالفائض ${g(ex)}\\%$.',
   f'النواتج الجافة: CO₂ $40 + 120 = 160$، وO₂ المتبقي $420 - {g(n)} = {g(420 - n)}$، وN₂ $1580\\ \\text{{cm}}^3$.',
   f'الحجم الجاف $= {g(T, 4)}\\ \\text{{cm}}^3$، وتركيبه: {comp(d)}.'],
  order='asc'))

# ---- 210-B: بروبان–بيوتان (الكثافة النسبية 1.621) + 30 ضعف حجمه هواء ----
Mb = 1.621*29; xb = (Mb - 44)/14; mix = {'C3H8': 1 - xb, 'C4H10': xb}; n = need(mix); d = burn(mix, supply=6.3); ex = (30/(n/0.21) - 1)*100
L.append(XQ('210-B',
  ('في سخان ماء يعمل بغاز بروبان–بيوتان كثافته النسبية إلى الهواء ($M_\\text{air} = 29$ g/mol) 1.621، يُخلط الغاز بثلاثين ضعف حجمه من الهواء في الظروف نفسها ويُحرق، ثم يُكثَّف الماء.',
   'In a water heater running on a propane–butane gas whose relative density referred to air ($M_\\text{air} = 29$ g/mol) is 1.621, the gas is mixed with 30 times its volume of air in the same state and burned; the water is then condensed.'),
  ('ما النسبة المئوية لفائض الهواء، وما نسبة CO₂ في الغاز الجاف الناتج؟', 'What was the percentage of air excess, and what is the percentage of CO₂ in the dry gas formed?'),
  P(f'{g(ex)}%', f'CO₂ {g(d["CO₂"]/sum(d.values())*100)}%'),
  [(P(f'{g((30/(need({"C3H8": xb, "C4H10": 1 - xb})/0.21) - 1)*100)}%', f'CO₂ {g((lambda e: e["CO₂"]/sum(e.values()))(burn({"C3H8": xb, "C4H10": 1 - xb}, supply=6.3))*100)}%'), 'بُدّلت نسبتا البروبان والبيوتان.'),
   (P(f'{g(ex)}%', f'CO₂ {g(d["CO₂"]/(sum(d.values()) + h2o(mix))*100)}%'), 'لم يُكثَّف بخار الماء.'),
   (P(f'{g((1 - n/0.21/30)*100)}%', f'CO₂ {g(d["CO₂"]/sum(d.values())*100)}%'), 'نُسب الفائض إلى الهواء المستعمل بدل الهواء اللازم.')],
  [f'$\\bar{{M}} = 1.621\\times29 = {g(Mb, 4)}$ ⇒ $x(\\text{{C}}_4\\text{{H}}_{{10}}) = ({g(Mb, 4)} - 44)/14 = {g(xb)}$.',
   f'لكل 1 dm³ من الغاز: O₂ اللازم $5\\times{g(1 - xb)} + 6.5\\times{g(xb)} = {g(n, 4)}$، والهواء اللازم ${g(n/0.21, 4)}$، فالفائض $30/{g(n/0.21, 4)} - 1 = {g(ex)}\\%$.',
   f'النواتج الجافة: CO₂ $3\\times{g(1 - xb)} + 4\\times{g(xb)} = {g(d["CO₂"], 4)}$، وO₂ ${g(d["O₂"], 3)}$، وN₂ 23.7 dm³.',
   f'التركيب: {comp(d)}.'],
  order='asc'))

# ---- 211 (A+B): CH₄ بفائض 10% وCO بفائض 5% ----
dA, dB = burn({'CH4': 1}, exc=0.10), burn({'CO': 1}, exc=0.05)
L.append(XQ('211',
  ('يضبط مشغّل غلاية نسبة الهواء: يُحرق الميثان بفائض هواء 10%، ويُحرق أول أكسيد الكربون في وحدة أخرى بفائض هواء 5%. يُكثَّف الماء قبل التحليل.',
   'A boiler operator sets the air ratio: methane is burned with 10% air excess, and carbon monoxide in another unit with 5% air excess. Water is condensed before analysis.'),
  ('ما تركيب الغاز الجاف الناتج من الميثان، وما نسبة CO₂ في الغاز الناتج من CO؟', 'What is the composition of the dry gas from methane, and the percentage of CO₂ in the gas from CO?'),
  P(comp(dA), f'CO: CO₂ {g(dB["CO₂"]/sum(dB.values())*100)}%'),
  [(P(comp(burn({'CH4': 1}, exc=0.10, water=True), keys=['CO₂', 'O₂', 'N₂']), f'CO: CO₂ {g(dB["CO₂"]/sum(dB.values())*100)}%'), 'لم يُكثَّف بخار الماء في غاز الميثان.'),
   (P(comp({'CO₂': 1, 'O₂': 0.1, 'N₂': 2*0.79/0.21 + 0.1*0.79/0.21}), f'CO: CO₂ {g(1/(1 + 0.025 + 0.025*0.79/0.21 + 0.5*0.79/0.21)*100)}%'), 'حُسب الفائض 10% (و5%) من الأكسجين اللازم لجزيء واحد خطأً: أُضيف 0.1 mol O₂ بدل 10% من 2 mol.'),
   (P(comp({'CO₂': 1, 'O₂': 0.2, 'N₂': 2*0.79/0.21}), f'CO: CO₂ {g(1/(1 + 0.025 + 0.5*0.79/0.21)*100)}%'), 'أُضيف الأكسجين الفائض وحده دون النيتروجين المصاحب له في الهواء الفائض.')],
  [f'الميثان: O₂ المُدخل $2\\times1.10 = 2.20$، وN₂ $2.20\\times79/21 = {g(dA["N₂"], 4)}$، ويبقى O₂ 0.20 وينتج CO₂ 1.',
   f'الغاز الجاف: {comp(dA)}.',
   f'CO: O₂ المُدخل $0.5\\times1.05 = 0.525$، وN₂ ${g(dB["N₂"], 4)}$، ويبقى O₂ 0.025؛ المجموع ${g(sum(dB.values()), 4)}$ فـ CO₂ $= {g(dB["CO₂"]/sum(dB.values())*100)}\\%$.'],
  order='shuffle'))

# ---- 212-A: 10% C₂H₆ + 90% CH₄، فائض 10%، 1.000 dm³ ----
mix = {'C2H6': 0.1, 'CH4': 0.9}; d = burn(mix, exc=0.10); T = sum(d.values())
L.append(XQ('212-A',
  ('في محطة كهرباء يُحرق 1.000 dm³ من غاز طبيعي (10% إيثان و90% ميثان بالحجم) بفائض هواء 10%، ثم يُكثَّف الماء ويعاد الغاز إلى الظروف الأصلية.',
   'In a power station 1.000 dm³ of natural gas (10% ethane, 90% methane by volume) is burned with 10% air excess; the water is condensed and the gas returned to the original state.'),
  ('ما حجم الغاز الجاف الناتج وما نسبة الأكسجين فيه؟', 'What is the volume of the dry gas formed and its percentage of oxygen?'),
  P(f'{g(T, 4)} dm³', f'O₂ {g(d["O₂"]/T*100)}%'),
  [(P(f'{g(T + h2o(mix), 4)} dm³', f'O₂ {g(d["O₂"]/(T + h2o(mix))*100)}%'), 'لم يُكثَّف بخار الماء.'),
   (P(f'{g(1 + need(mix)*1.1/0.21, 4)} dm³', f'O₂ {g(d["O₂"]/(1 + need(mix)*1.1/0.21)*100)}%'), 'افتُرض أن الحجم الكلي (الغاز + الهواء) لا يتغير بالاحتراق.'),
   (P(f'{g(T, 4)} dm³', f'O₂ {g(10.0)}%'), 'عُدّ الفائض 10% نسبةَ الأكسجين في الغاز الناتج.')],
  [f'O₂ اللازم $0.1\\times3.5 + 0.9\\times2 = {g(need(mix))}\\ \\text{{dm}}^3$، والمُدخل $\\times1.10 = {g(need(mix)*1.1, 4)}$، وN₂ ${g(d["N₂"], 4)}\\ \\text{{dm}}^3$.',
   f'CO₂ $0.1\\times2 + 0.9 = {g(d["CO₂"])}$، وO₂ المتبقي ${g(d["O₂"])}\\ \\text{{dm}}^3$.',
   f'الحجم الجاف $= {g(T, 4)}\\ \\text{{dm}}^3$، والتركيب: {comp(d)}.'],
  order='asc'))

# ---- 212-B: CH₄ + C₂H₆ (0.8925 g/dm³ عادية)، فائض 20%، 500.0 dm³ ----
Mb = 0.8925*VN; xe = (Mb - 16)/14; mix = {'C2H6': xe, 'CH4': 1 - xe}; d = burn(mix, exc=0.20); T = sum(d.values())
L.append(XQ('212-B',
  ('غاز من بئر يحتوي الإيثان والميثان، كثافته 0.8925 g/dm³ في الظروف العادية. يُحرق 500.0 dm³ منه بفائض هواء 20%، ثم يُكثَّف الماء ويعاد الغاز إلى الظروف الأصلية.',
   'A well gas containing ethane and methane has a density of 0.8925 g/dm³ in normal state. 500.0 dm³ of it is burned with 20% air excess; the water is condensed and the gas returned to the original state.'),
  ('ما نسبة الإيثان في الغاز، وما حجم الغاز الجاف الناتج؟', 'What is the percentage of ethane in the gas, and what is the volume of the dry gas formed?'),
  P(f'C₂H₆ {g(xe*100)}%', f'{g(500*T)} dm³'),
  [(P(f'C₂H₆ {g(xe*100)}%', f'{g(500*(T + h2o(mix)))} dm³'), 'لم يُكثَّف بخار الماء.'),
   (P(f'C₂H₆ {g((0.8925*VS - 16)/14*100)}%', f'{g(500*sum(burn({"C2H6": (0.8925*VS - 16)/14, "CH4": 1 - (0.8925*VS - 16)/14}, exc=0.2).values()))} dm³'), 'حُسبت الكتلة المولية بالحجم المولاري القياسي 24.5 dm³/mol.'),
   (P(f'C₂H₆ {g(xe*100)}%', f'{g(500*sum(burn(mix, exc=0.0).values()))} dm³'), 'أُهمل فائض الهواء (حُسب بالكمية الحسابية).')],
  [f'$\\bar{{M}} = 0.8925\\times22.41 = {g(Mb, 4)}$ ⇒ $16(1 - x) + 30x = {g(Mb, 4)}$ ⇒ $x(\\text{{C}}_2\\text{{H}}_6) = {g(xe)}$.',
   f'لكل 1 dm³: O₂ اللازم ${g(need(mix), 4)}$ والمُدخل ${g(need(mix)*1.2, 4)}$؛ النواتج الجافة: CO₂ ${g(d["CO₂"], 4)}$، O₂ ${g(d["O₂"], 4)}$، N₂ ${g(d["N₂"], 4)}$.',
   f'المجموع ${g(T, 4)}\\ \\text{{dm}}^3$ لكل 1 dm³، فلـ 500.0 dm³: ${g(500*T)}\\ \\text{{dm}}^3$ ({comp(d)}).'],
  order='asc'))

# ---- 213 (A+B): فائض الهواء من تحليل غاز الاحتراق ----
def exc_from(mix_frac, cCO2, cN2, fO=0.21):
    nm = cCO2/co2(mix_frac); req = nm*need(mix_frac); sup = cN2*fO/(1 - fO)
    return (sup/req - 1)*100, req, sup, nm
eA = exc_from({'C2H6': 1}, 11.40, 85.75); eB = exc_from({'CH4': 0.3, 'CO': 0.7}, 20.78, 78.18)
L.append(XQ('213',
  ('يتابع مختبر بيئي غازَي مدخنتين بعد الاحتراق في فائض من الهواء: الأولى تحرق الإيثان، والثانية تحرق خليطًا من 30% ميثان و70% أول أكسيد الكربون بالحجم. يبيّن الجدول تحليل الغاز الجاف لكل منهما.',
   'An environmental laboratory monitors the gases of two stacks after combustion in excess air: the first burns ethane, the second a mixture of 30% methane and 70% carbon monoxide by volume. The table gives the dry-gas analysis of each.'),
  ('ما النسبة المئوية لفائض الهواء في كل مدخنة؟', 'What was the percentage of air excess in each stack?'),
  P(f'(1) {g(eA[0])}%', f'(2) {g(eB[0])}%'),
  [(P('(1) 2.85%', '(2) 1.04%'), 'قُرئت نسبة الأكسجين المتبقي في الجدول على أنها نسبة الفائض.'),
   (P(f'(1) {g((1 - eA[1]/eA[2])*100)}%', f'(2) {g((1 - eB[1]/eB[2])*100)}%'), 'نُسب الأكسجين الفائض إلى الأكسجين المُدخل بدل الأكسجين اللازم.'),
   (P(f'(1) {g((21/eA[1] - 1)*100)}%', f'(2) {g((21/eB[1] - 1)*100)}%'), 'عُدّ الأكسجين المُدخل 21 mol لكل 100 mol من الغاز الناتج (كأن الغاز الناتج هو الهواء نفسه) بدل حسابه من N₂.')],
  ['نأخذ 100 mol من الغاز الجاف. الأكسجين المُدخل يُعرف من N₂: $n(\\text{O}_2) = n(\\text{N}_2)\\times21/79$.',
   f'المدخنة 1: الإيثان $= 11.40/2 = 5.70$، والأكسجين اللازم $5.70\\times3.5 = {g(eA[1], 4)}$، والمُدخل $85.75\\times21/79 = {g(eA[2], 4)}$؛ الفائض ${g(eA[0])}\\%$.',
   f'المدخنة 2: كل جزيء من الخليط يعطي CO₂ واحدًا، فالخليط $20.78$؛ اللازم $20.78\\times(0.3\\times2 + 0.7\\times0.5) = {g(eB[1], 4)}$، والمُدخل ${g(eB[2], 4)}$؛ الفائض ${g(eB[0])}\\%$.',
   'تحقُّق: المُدخل − اللازم يساوي تقريبًا O₂ المتبقي في الجدول.'],
  stimulus={'headers': ['المدخنة · Stack', 'الوقود · Fuel', 'CO₂ (V/V%)', 'O₂ (V/V%)', 'N₂ (V/V%)'],
            'rows': [['1', 'C₂H₆', '11.40', '2.85', '85.75'], ['2', '30% CH₄ + 70% CO', '20.78', '1.04', '78.18']]}, order='asc'))

# ---- 214-A: H₂ في فائض هواء، كثافة الغاز الجاف 1.1612 g/dm³ ----
Mb = 1.1612*VS; y = (Mb - 28)/4; left = 79*y/(1 - y); used = 21 - left; ex = left/used*100
L.append(XQ('214-A',
  ('في خلية وقود تجريبية يتفاعل الهيدروجين مع فائض من الهواء، ويبقى بعد تكثيف الماء غاز جاف كثافته 1.1612 g/dm³ في الظروف القياسية (افترض أن التفاعل الوحيد المهم هو بين H₂ وO₂).',
   'In an experimental fuel cell hydrogen reacts with excess air; after condensing the water a dry gas of density 1.1612 g/dm³ in standard state remains (assume the only significant reaction is between H₂ and O₂).'),
  ('ما النسبة المئوية لفائض الهواء؟', 'What was the percentage of air excess?'),
  f'{g(ex)}%',
  [(f'{g(y*100)}%', 'هذه نسبة الأكسجين في الغاز الجاف لا فائض الهواء.'),
   (f'{g(left/21*100)}%', 'نُسب الأكسجين الفائض إلى الأكسجين المُدخل (21) بدل المستهلك.'),
   (f'{g(y*100/(21 - y*100)*100)}%', 'نُسبت نسبة O₂ في الغاز المتبقي إلى 100 mol من الهواء الأصلي بدل الغاز المتبقي (الذي نقص حجمه).')],
  [f'$\\bar{{M}} = 1.1612\\times24.5 = {g(Mb, 4)}$، والغاز الجاف O₂ وN₂: $32y + 28(1 - y) = {g(Mb, 4)}$ ⇒ $y(\\text{{O}}_2) = {g(y)}$.',
   f'لكل 100 mol هواء (21 O₂ و79 N₂): O₂ المتبقي $= 79\\times{g(y)}/{g(1 - y)} = {g(left)}$.',
   f'O₂ المستهلك $= 21 - {g(left)} = {g(used)}$، فالفائض $= {g(left)}/{g(used)} = {g(ex)}\\%$.'],
  order='asc'))

# ---- 214-B: H₂ + Cl₂، الكثافة النسبية للهواء 0.5448 ----
Mb = 0.5448*29; yH = (36.5 - Mb)/34.5; hcl = 1 - yH; H0, C0 = yH + hcl/2, hcl/2; exH = yH/C0*100
L.append(XQ('214-B',
  ('في مصنع لحمض الهيدروكلوريك أُشعل خليط من الهيدروجين والكلور. الكثافة النسبية للغاز الناتج إلى الهواء ($M_\\text{air} = 29$ g/mol) 0.5448.',
   'In a hydrochloric acid plant a mixture of hydrogen and chlorine was ignited. The relative density of the gas formed referred to air ($M_\\text{air} = 29$ g/mol) is 0.5448.'),
  ('أي المكوّنين كان فائضًا، وما نسبة الفائض؟', 'Which component was in excess, and by what percentage?'),
  P('H₂', f'{g(exH)}%'),
  [(P('Cl₂', f'{g(exH)}%'), 'الكتلة المولية للناتج (15.8) أقل من HCl (36.5)، فالفائض لا بد أن يكون الغاز الأخف H₂.'),
   (P('H₂', f'{g(yH*100)}%'), 'هذه نسبة H₂ في الغاز الناتج لا نسبة الفائض.'),
   (P('H₂', f'{g((H0 - C0)/H0*100)}%'), 'نُسب الهيدروجين الفائض إلى الهيدروجين الكلي بدل اللازم للتفاعل.')],
  [f'$\\bar{{M}} = 0.5448\\times29 = {g(Mb, 4)}\\ \\text{{g/mol}}$ < 36.5، فالناتج HCl مع فائض H₂ (لو كان الفائض Cl₂ لزاد $\\bar{{M}}$ عن 36.5).',
   f'$2y + 36.5(1 - y) = {g(Mb, 4)}$ ⇒ $y(\\text{{H}}_2) = {g(yH)}$ و$x(\\text{{HCl}}) = {g(hcl)}$.',
   f'H₂ + Cl₂ → 2 HCl: في الخليط الأصلي Cl₂ $= {g(hcl)}/2 = {g(C0)}$ وH₂ $= {g(yH)} + {g(C0)} = {g(H0)}$ (أي 80% H₂ و20% Cl₂).',
   f'H₂ الفائض $= {g(yH)}/{g(C0)} = {g(exH)}\\%$ من اللازم.'],
  kind='استنتاج', order='shuffle'))

# ---- 215 (A+B) ----
eA = exc_from({'CH4': 0.8, 'C2H2': 0.2}, 10.9, 85.5); eB = exc_from({'C3H8': 0.25, 'C4H10': 0.75}, 10.50, 84.25)
L.append(XQ('215',
  ('في ورشة لحام يُحرق خليط من 80% ميثان و20% أسيتيلين بالحجم، وفي مطعم يُحرق غاز من 25% بروبان و75% بيوتان، كلاهما في فائض من الهواء. يبيّن الجدول تحليل الغاز الناتج.',
   'In a welding workshop a mixture of 80% methane and 20% acetylene by volume is burned, and in a restaurant a gas of 25% propane and 75% butane, both in excess air. The table gives the analysis of the gas formed.'),
  ('ما النسبة المئوية لفائض الهواء في الورشة وفي المطعم؟', 'What was the percentage of air excess in the workshop and in the restaurant?'),
  P(f'{g(eA[0])}%', f'{g(eB[0])}%'),
  [(P(f'{g((1 - eA[1]/eA[2])*100)}%', f'{g((1 - eB[1]/eB[2])*100)}%'), 'نُسب الفائض إلى الأكسجين المُدخل بدل اللازم.'),
   (P(f'{g((21/eA[1] - 1)*100)}%', f'{g((21/eB[1] - 1)*100)}%'), 'عُدّ الأكسجين المُدخل 21 mol لكل 100 mol من الغاز الناتج بدل حسابه من N₂.'),
   (P('3.6%', '5.25%'), 'قُرئت نسبة الأكسجين المتبقي على أنها نسبة الفائض.')],
  [f'الورشة: كل 1 mol من الخليط يعطي $0.8 + 0.4 = 1.2$ mol CO₂، فالخليط $10.9/1.2 = {g(eA[3])}$؛ اللازم $\\times(0.8\\times2 + 0.2\\times2.5) = {g(eA[1], 4)}$؛ المُدخل $85.5\\times21/79 = {g(eA[2], 4)}$؛ الفائض ${g(eA[0])}\\%$.',
   f'المطعم: CO₂ لكل mol $= 0.75 + 3 = 3.75$، فالخليط $10.50/3.75 = {g(eB[3])}$؛ اللازم $\\times(0.25\\times5 + 0.75\\times6.5) = {g(eB[1], 4)}$؛ المُدخل ${g(eB[2], 4)}$؛ الفائض ${g(eB[0])}\\%$.',
   'تحقُّق: المُدخل − اللازم ≈ O₂ المتبقي في الجدول.'],
  stimulus={'headers': ['الموقع · Site', 'الوقود · Fuel', 'CO₂ (V/V%)', 'O₂ (V/V%)', 'N₂ (V/V%)'],
            'rows': [['ورشة · workshop', '80% CH₄ + 20% C₂H₂', '10.9', '3.6', '85.5'], ['مطعم · restaurant', '25% C₃H₈ + 75% C₄H₁₀', '10.50', '5.25', '84.25']]}, order='asc'))

# ---- 216-A: C₂H₆، n(CO₂) = 4 n(O₂ المتبقي) ----
S = 3.5 + 0.5; d = burn({'C2H6': 1}, supply=S); exA = (S/3.5 - 1)*100
L.append(XQ('216-A',
  ('في اختبار لموقد يعمل بالإيثان في فائض من الهواء، أظهر المحلل أن كمية CO₂ في الغاز الناتج أربعة أضعاف كمية الأكسجين المتبقي.',
   'In a test of an ethane burner in excess air, the analyser showed that the amount of CO₂ in the gas formed is four times that of the remaining oxygen.'),
  ('ما النسبة المئوية لفائض الهواء، وما نسبة النيتروجين في الغاز الجاف؟', 'What was the percentage of air excess, and the percentage of nitrogen in the dry gas?'),
  P(f'{g(exA)}%', f'N₂ {g(d["N₂"]/sum(d.values())*100)}%'),
  [(P('25.0%', f'N₂ {g(d["N₂"]/sum(d.values())*100)}%'), 'عُدّت نسبة CO₂ : O₂ = 4 : 1 فائضًا قدره 1/4 مباشرة.'),
   (P(f'{g(((3.5 + 0.25)/3.5 - 1)*100)}%', f'N₂ {g((lambda e: e["N₂"]/sum(e.values()))(burn({"C2H6": 1}, supply=3.75))*100)}%'), 'أُخذ CO₂ الناتج 1 mol لكل mol إيثان (والصحيح 2).'),
   (P(f'{g(exA)}%', f'N₂ {g(d["N₂"]/(sum(d.values()) + 3)*100)}%'), 'لم يُكثَّف بخار الماء.')],
  ['لكل 1 mol إيثان: CO₂ = 2 mol، فالأكسجين المتبقي $2/4 = 0.5\\ \\text{mol}$.',
   f'المُدخل $3.5 + 0.5 = 4.0\\ \\text{{mol}}$، فالفائض $0.5/3.5 = {g(exA)}\\%$.',
   f'N₂ $= 4.0\\times79/21 = {g(d["N₂"], 4)}$، والغاز الجاف $2 + 0.5 + {g(d["N₂"], 4)} = {g(sum(d.values()), 4)}$، فـ N₂ $= {g(d["N₂"]/sum(d.values())*100)}\\%$.'],
  order='asc'))

# ---- 216-B: CH₄ + C₂H₆ (الكثافة النسبية للهيليوم 6.1)، CO₂ : O₂ = 20 : 1 ----
Mb = 6.1*4; xe = (Mb - 16)/14; mix = {'CH4': 1 - xe, 'C2H6': xe}; c = co2(mix); S = need(mix) + c/20; d = burn(mix, supply=S); exB = (S/need(mix) - 1)*100
L.append(XQ('216-B',
  ('غاز من خليط الميثان والإيثان كثافته النسبية إلى الهيليوم 6.1، يُحرق في فائض من الهواء، فتكون نسبة CO₂ إلى O₂ في الغاز الناتج 20 : 1.',
   'A gas mixture of methane and ethane with a relative density referred to helium of 6.1 is burned in excess air; the ratio of CO₂ to O₂ in the gas formed is 20 : 1.'),
  ('ما النسبة المئوية لفائض الهواء، وما نسبة النيتروجين في الغاز الجاف؟', 'What was the percentage of air excess, and the percentage of nitrogen in the dry gas?'),
  P(f'{g(exB)}%', f'N₂ {g(d["N₂"]/sum(d.values())*100)}%'),
  [(P('5.00%', f'N₂ {g(d["N₂"]/sum(d.values())*100)}%'), 'عُدّت النسبة 20 : 1 فائضًا قدره 1/20 مباشرة.'),
   (P(f'{g((1/20)/need(mix)*100)}%', f'N₂ {g((need(mix) + 0.05)*79/21/(1 + 0.05 + (need(mix) + 0.05)*79/21)*100)}%'), 'أُخذ CO₂ الناتج 1 mol لكل mol من الخليط (والإيثان يعطي 2 CO₂).'),
   (P(f'{g(exB)}%', f'N₂ {g(d["N₂"]/(sum(d.values()) + h2o(mix))*100)}%'), 'لم يُكثَّف بخار الماء.')],
  [f'$\\bar{{M}} = 6.1\\times4 = {g(Mb)}$ ⇒ $16(1 - x) + 30x = {g(Mb)}$ ⇒ $x(\\text{{C}}_2\\text{{H}}_6) = {g(xe)}$.',
   f'لكل 1 mol: CO₂ $= {g(1 - xe)} + 2\\times{g(xe)} = {g(c)}$، فـ O₂ المتبقي $= {g(c)}/20 = {g(c/20)}$؛ اللازم $= {g(need(mix))}$.',
   f'الفائض $= {g(c/20)}/{g(need(mix))} = {g(exB)}\\%$.',
   f'N₂ $= {g(S, 4)}\\times79/21 = {g(d["N₂"], 4)}$، والغاز الجاف ${g(sum(d.values()), 4)}$، فـ N₂ $= {g(d["N₂"]/sum(d.values())*100)}\\%$.'],
  order='asc'))

# ---- 217 (A+B): هواء مُغنى بالأكسجين ----
def enriched(mix_frac, cCO2, cO2, cN2):
    nm = cCO2/co2(mix_frac); req = nm*need(mix_frac); sup = req + cO2
    return (sup/req - 1)*100, sup/(sup + cN2)*100, req, sup
eA = enriched({'CH4': 1}, 11.11, 5.55, 83.33); eB = enriched({'CO': 1}, 33.3, 8.33, 58.33)
L.append(XQ('217',
  ('لرفع حرارة لهب في مصنع زجاج يُستعمل هواء مُغنى بالأكسجين. أُحرق الميثان في فرن، وأول أكسيد الكربون في فرن آخر، بهذا الهواء. يبيّن الجدول تحليل الغاز الجاف الناتج.',
   'To raise the flame temperature in a glass factory, oxygen-enriched air is used. Methane is burned in one furnace and carbon monoxide in another with this air. The table gives the analysis of the dry gas formed.'),
  ('ما فائض الهواء، وما النسبة الحجمية للأكسجين في الهواء المُغنى، في كل فرن؟', 'In each furnace, what was the air excess, and what is the percentage by volume of oxygen in the enriched air?'),
  P(f'CH₄: {g(eA[0])}% · O₂ {g(eA[1])}%', f'CO: {g(eB[0])}% · O₂ {g(eB[1])}%'),
  [(P(f'CH₄: {g(eA[0])}% · O₂ 21.0%', f'CO: {g(eB[0])}% · O₂ 21.0%'), 'افتُرض أن الهواء عادي (21% O₂) مع أن نسبة N₂ إلى O₂ المُدخل تدل على إغناء.'),
   (P(f'CH₄: {g(5.55/eA[3]*100)}% · O₂ {g(eA[1])}%', f'CO: {g(8.33/eB[3]*100)}% · O₂ {g(eB[1])}%'), 'نُسب الأكسجين الفائض إلى الأكسجين المُدخل بدل اللازم.'),
   (P(f'CH₄: {g(eA[0])}% · O₂ {g(eA[3]/100*100)}%', f'CO: {g(eB[0])}% · O₂ {g(eB[3])}%'), 'عُدّ الأكسجين المُدخل لكل 100 mol من الغاز الناتج نسبةَ الأكسجين في الهواء، دون قسمته على (O₂ + N₂) المُدخلين.')],
  ['نأخذ 100 mol من الغاز الجاف؛ N₂ لا يتفاعل، والأكسجين المُدخل = اللازم + المتبقي.',
   f'الميثان: CH₄ $= 11.11$ ⇒ اللازم $22.22$، والمُدخل $22.22 + 5.55 = {g(eA[3], 4)}$؛ الفائض ${g(eA[0])}\\%$، وO₂ في الهواء $= {g(eA[3], 4)}/({g(eA[3], 4)} + 83.33) = {g(eA[1])}\\%$.',
   f'CO: اللازم $33.3/2 = {g(eB[2], 4)}$، والمُدخل ${g(eB[3], 4)}$؛ الفائض ${g(eB[0])}\\%$، وO₂ في الهواء $= {g(eB[1])}\\%$.'],
  stimulus={'headers': ['الفرن · Furnace', 'CO₂ (V/V%)', 'O₂ (V/V%)', 'N₂ (V/V%)'],
            'rows': [['CH₄', '11.11', '5.55', '83.33'], ['CO', '33.3', '8.33', '58.33']]}))

# ---- 218-A: 40% CH₄ + 60% C₃H₈، هواء مُغنى ----
e = enriched({'CH4': 0.4, 'C3H8': 0.6}, 15.28, 1.39, 83.33)
L.append(XQ('218-A',
  ('في فرن صهر يُحرق غاز من 40% ميثان و60% بروبان بالحجم في هواء مُغنى بالأكسجين. تحليل الغاز الجاف الناتج: 15.28% CO₂ و1.39% O₂ و83.33% N₂.',
   'In a smelting furnace a gas of 40% methane and 60% propane by volume is burned in oxygen-enriched air. The dry gas formed is 15.28% CO₂, 1.39% O₂ and 83.33% N₂.'),
  ('ما فائض الهواء، وما نسبة الأكسجين في الهواء المُغنى؟', 'What was the air excess, and the percentage of oxygen in the enriched air?'),
  P(f'{g(e[0])}%', f'O₂ {g(e[1])}%'),
  [(P(f'{g((lambda nm: 1.39/(nm*need({"CH4": 0.4, "C3H8": 0.6}))*100)(15.28))}%', f'O₂ {g((lambda nm: (nm*need({"CH4": 0.4, "C3H8": 0.6}) + 1.39)/((nm*need({"CH4": 0.4, "C3H8": 0.6}) + 1.39) + 83.33)*100)(15.28))}%'), 'عُدّ عدد مولات الخليط مساويًا لعدد مولات CO₂ (أُهمل أن C₃H₈ يعطي 3 CO₂).'),
   (P(f'{g(e[0])}%', 'O₂ 21.0%'), 'افتُرض أن الهواء عادي.'),
   (P('1.39%', f'O₂ {g(e[1])}%'), 'قُرئت نسبة الأكسجين المتبقي على أنها الفائض.')],
  [f'لكل 1 mol من الخليط: CO₂ $= 0.4 + 1.8 = 2.2$، فالخليط $15.28/2.2 = {g(15.28/2.2, 4)}\\ \\text{{mol}}$ (في 100 mol غاز جاف).',
   f'اللازم $= {g(15.28/2.2, 4)}\\times(0.4\\times2 + 0.6\\times5) = {g(e[2], 4)}$، والمُدخل $+1.39 = {g(e[3], 4)}$؛ الفائض ${g(e[0])}\\%$.',
   f'O₂ في الهواء $= {g(e[3], 4)}/({g(e[3], 4)} + 83.33) = {g(e[1])}\\%$.'],
  order='asc'))

# ---- 218-B: بروبان–بيوتان (1.8876 g/dm³ قياسية)، هواء مُغنى ----
Mb = 1.8876*VS; xb = (Mb - 44)/14; mix = {'C3H8': 1 - xb, 'C4H10': xb}; e = enriched(mix, 17.53, 4.38, 78.08)
L.append(XQ('218-B',
  ('غاز بروبان–بيوتان كثافته 1.8876 g/dm³ في الظروف القياسية يُحرق في هواء مُغنى بالأكسجين. تحليل الغاز الجاف الناتج: 17.53% CO₂ و4.38% O₂ و78.08% N₂.',
   'A propane–butane gas of density 1.8876 g/dm³ in standard state is burned in oxygen-enriched air. The dry gas formed is 17.53% CO₂, 4.38% O₂ and 78.08% N₂.'),
  ('ما فائض الهواء، وما نسبة الأكسجين في الهواء المُغنى؟', 'What was the air excess, and the percentage of oxygen in the enriched air?'),
  P(f'{g(e[0])}%', f'O₂ {g(e[1])}%'),
  [(P(f'{g(e[0])}%', f'O₂ {g(e[3]/(e[3] + 78.08 + 17.53)*100)}%'), 'أُضيف CO₂ إلى مقام نسبة الأكسجين في الهواء.'),
   (P(f'{g(e[0])}%', 'O₂ 21.0%'), 'افتُرض أن الهواء عادي (21% O₂) مع أن نسبة N₂ إلى O₂ المُدخل تدل على إغناء.'),
   (P(f'{g((e[3]/e[2] - 1)*100*0 + (1 - e[2]/e[3])*100)}%', f'O₂ {g(e[1])}%'), 'نُسب الفائض إلى الأكسجين المُدخل بدل اللازم.')],
  [f'$\\bar{{M}} = 1.8876\\times24.5 = {g(Mb, 4)}$ ⇒ $x(\\text{{C}}_4\\text{{H}}_{{10}}) = ({g(Mb, 4)} - 44)/14 = {g(xb)}$.',
   f'CO₂ لكل mol $= 3 + {g(xb)} = {g(co2(mix), 4)}$، فالخليط $17.53/{g(co2(mix), 4)} = {g(17.53/co2(mix), 4)}$؛ اللازم $\\times{g(need(mix), 4)} = {g(e[2], 4)}$.',
   f'المُدخل $= {g(e[2], 4)} + 4.38 = {g(e[3], 4)}$؛ الفائض ${g(e[0])}\\%$، وO₂ في الهواء $= {g(e[3], 4)}/({g(e[3], 4)} + 78.08) = {g(e[1])}\\%$.'],
  order='asc'))

write('../questions/2-3.json', 'مسائل مخاليط الغازات 2', L)
