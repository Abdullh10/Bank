# الجزء 1، الدروس 2–5: الكثافة، وقانون أفوجادرو، والحجم المولاري، والكثافة النسبية (المسائل 15–39)
from qlib import *
import math
H, He, C, N, O, S, Cl, Mg, Al, Br, Hg = (M[k] for k in ('H', 'He', 'C', 'N', 'O', 'S', 'Cl', 'Mg', 'Al', 'Br', 'Hg'))
CH4, H2, Cl2, Br2, N2, O2, CO2, SO2 = C + 4*H, 2*H, 2*Cl, 2*Br, 2*N, 2*O, C + 2*O, S + 2*O
VN, VS = 22.41, 24.5   # الحجم المولاري: الظروف العادية (0 °C) والقياسية (25 °C) عند 0.101 MPa

def latex(x, n=3):
    s = sci(x, n)
    if '×10' in s:
        m, e = s.split('×10'); e = e.translate(str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-'))
        return f'{m}\\times10^{{{e}}}'
    return s
def NQ(ref, ar, en, ans, unit, wrong, expl, level='تطبيق', diff='متوسط', kind='حساب'):
    return Q(ar, en, u(ans, unit) if unit is not None else ans, [(u(v, unit) if unit is not None else v, n) for v, n in wrong], expl, level=level, diff=diff, ref=ref, kind=kind)
def choice(ref, ar, en, correct, wrong, expl, level='تحليل', diff='متوسط', kind='مقارنة'):
    return Q(ar, en, correct, wrong, expl, level=level, diff=diff, ref=ref, kind=kind)

# ======================= الدرس 2: الكثافة =======================
L2 = []
for ref, ar, en, m, V in [('2.15-A', 'ما كثافة البروم السائل عند 25 °C و0.101 MPa إذا كانت كتلة 2.50 cm³ منه 7.80 g؟', 'What is the density of liquid bromine at 25 °C and 0.101 MPa if 2.50 cm³ of it weighs 7.80 g?', 7.80, 2.50),
                          ('2.15-B', 'ما كثافة المغنيسيوم عند 25 °C و0.101 MPa إذا كانت كتلة 3.50 cm³ منه 6.1250 g؟', 'What is the density of magnesium at 25 °C and 0.101 MPa if 3.50 cm³ of it weighs 6.1250 g?', 6.125, 3.50),
                          ('2.15-C', 'ما كثافة محلول مجهول إذا كانت كتلة 300.0 cm³ منه 375.0 g؟', 'What is the density of an unknown solution if 300.0 cm³ of it weighs 375.0 g?', 375.0, 300.0)]:
    d = m / V
    L2.append(NQ(ref, ar, en, d, 'g/cm³', [(V / m, 'قُسم الحجم على الكتلة؛ الكثافة = الكتلة ÷ الحجم.'), (m * V, 'ضُربت الكتلة في الحجم بدل القسمة.'), (d / 10, 'خطأ في موضع الفاصلة العشرية.')],
      f'$\\rho = \\dfrac{{m}}{{V}} = \\dfrac{{{m:g}\\ \\text{{g}}}}{{{V:g}\\ \\text{{cm}}^3}} = {sig(d, 3)}\\ \\text{{g/cm}}^3$.', diff='سهل'))
L2.append(NQ('2.16-A', 'ما كتلة 5.00 cm³ من الزئبق إذا كانت كثافته 13.6 g/cm³؟', 'What is the mass of 5.00 cm³ mercury if its density is 13.6 g/cm³?', 5*13.6, 'g',
  [(5/13.6, 'قُسم الحجم على الكثافة؛ الكتلة = الكثافة × الحجم.'), (13.6/5, 'قُسمت الكثافة على الحجم.'), (5*13.6/1000, 'حُوّلت الوحدة دون حاجة؛ الكثافة بوحدة g/cm³ والحجم بوحدة cm³.')],
  '$m = \\rho\\times V = 13.6\\ \\text{g/cm}^3\\times5.00\\ \\text{cm}^3 = 68.0\\ \\text{g}$.', diff='سهل'))
L2.append(NQ('2.16-B', 'ما كتلة 500.0 cm³ من محلول كثافته 1.05 kg/dm³؟', 'What is the mass of 500.0 cm³ of a solution if its density is 1.05 kg/dm³?', 525, 'g',
  [(525e3, 'لم يُنتبه إلى أن 1 kg/dm³ = 1 g/cm³، فضُرب في 1000.'), (0.525, 'حُسبت الكتلة بالكيلوجرام وكُتبت بالجرام.'), (500/1.05, 'قُسم الحجم على الكثافة.')],
  'الكثافة $1.05\\ \\text{kg/dm}^3 = 1.05\\ \\text{g/cm}^3$ (لأن 1 kg = 1000 g و1 dm³ = 1000 cm³)، فـ $m = 1.05\\times500.0 = 525\\ \\text{g}$.'))
L2.append(NQ('2.16-C', 'ما كتلة 8.00 dm³ من الألومنيوم إذا كانت كثافته 2.70 kg/dm³؟', 'What is the mass of 8.00 dm³ aluminum if its density is 2.70 kg/dm³?', 21.6, 'kg',
  [(21.6e3, 'كُتب الناتج بالجرام مع وحدة kg.'), (8/2.70, 'قُسم الحجم على الكثافة.'), (2.70, 'كُتبت كتلة 1 dm³ فقط.')],
  '$m = \\rho\\times V = 2.70\\ \\text{kg/dm}^3\\times8.00\\ \\text{dm}^3 = 21.6\\ \\text{kg}$.', diff='سهل'))
L2.append(NQ('2.17-A', 'ما حجم 5.00 g من الزئبق إذا كانت كثافته 13.6 kg/dm³؟', 'What is the volume of 5.00 g mercury if its density is 13.6 kg/dm³?', 5/13.6, 'cm³',
  [(5*13.6, 'ضُربت الكتلة في الكثافة؛ الحجم = الكتلة ÷ الكثافة.'), (5/13.6/1000, 'حُوّلت الوحدة مرة زائدة؛ 13.6 kg/dm³ = 13.6 g/cm³.'), (13.6/5, 'قُسمت الكثافة على الكتلة.')],
  '$13.6\\ \\text{kg/dm}^3 = 13.6\\ \\text{g/cm}^3$، فـ $V = \\dfrac{m}{\\rho} = \\dfrac{5.00}{13.6} = 0.368\\ \\text{cm}^3$.'))
L2.append(NQ('2.17-B', 'ما حجم 1.0000 g من غاز الهيدروجين إذا كانت كثافته 0.082 g/dm³؟', 'What is the volume of 1.0000 g hydrogen gas if its density is 0.082 g/dm³?', 1/0.082, 'dm³',
  [(0.082, 'ضُربت الكتلة في الكثافة.'), (1/0.082*1000, 'حُوّل الحجم إلى cm³ وكُتب بوحدة dm³.'), (1/0.82, 'خطأ في موضع الفاصلة العشرية للكثافة.')],
  '$V = \\dfrac{m}{\\rho} = \\dfrac{1.0000\\ \\text{g}}{0.082\\ \\text{g/dm}^3} = 12.2\\ \\text{dm}^3$. كثافة الغازات صغيرة جدًا، فكتلة صغيرة تشغل حجمًا كبيرًا.'))
L2.append(NQ('2.17-C', 'ما حجم 4.00 kg من محلول كثافته 1.36 kg/dm³؟', 'What is the volume of 4.00 kg of a solution if its density is 1.36 kg/dm³?', 4/1.36, 'dm³',
  [(4*1.36, 'ضُربت الكتلة في الكثافة.'), (1.36/4, 'قُسمت الكثافة على الكتلة.'), (4/1.36*1000, 'حُوّل الحجم إلى cm³ وكُتب بوحدة dm³.')],
  '$V = \\dfrac{m}{\\rho} = \\dfrac{4.00\\ \\text{kg}}{1.36\\ \\text{kg/dm}^3} = 2.94\\ \\text{dm}^3$.', diff='سهل'))
L2.append(NQ('2.18-A', 'ما كتلة مكعب من الجرافيت طول ضلعه 1.00 cm؟ (كثافة الجرافيت 2.26 g/cm³)', 'What is the mass of a graphite cube whose side length is 1.00 cm? ρ(graphite) = 2.26 g/cm³', 2.26, 'g',
  [(2.26*6, 'حُسبت مساحة الأوجه الستة بدل الحجم.'), (1/2.26, 'قُسم الحجم على الكثافة.'), (2.26*3, 'استُعمل 3 × طول الضلع بدل مكعبه.')],
  'حجم المكعب $= (1.00\\ \\text{cm})^3 = 1.00\\ \\text{cm}^3$، فالكتلة $= 2.26\\times1.00 = 2.26\\ \\text{g}$.', diff='سهل'))
V = 4/3*math.pi*0.5**3
L2.append(NQ('2.18-B', 'ما كتلة كرة من الحديد قطرها 1.00 cm؟ (كثافة الحديد 7.80 g/cm³)', 'What is the mass of an iron ball if its diameter is 1.00 cm? ρ(iron) = 7.80 g/cm³', V*7.8, 'g',
  [(4/3*math.pi*7.8, 'عومل القطر على أنه نصف القطر في قانون حجم الكرة.'), (7.8, 'عوملت الكرة كأن حجمها 1 cm³.'), (math.pi*0.25*7.8, 'استُعملت مساحة الدائرة $\\pi r^2$ بدل حجم الكرة.')],
  f'نصف القطر $r = 0.500\\ \\text{{cm}}$، فحجم الكرة $V = \\tfrac{{4}}{{3}}\\pi r^3 = {sig(V, 3)}\\ \\text{{cm}}^3$، والكتلة $= 7.80\\times{sig(V, 3)} = {sig(V*7.8, 3)}\\ \\text{{g}}$.', diff='متوسط'))
L2.append(choice('2.19-A', 'هل يتسع دورق حجمه 100 cm³ لـ 100.0 g من محلول كثافته 1.25 kg/dm³؟', 'Is there enough room for 100.0 g of a solution with a density of 1.25 kg/dm³ in a 100 cm³ flask?',
  'نعم، حجم المحلول 80.0 cm³ · Yes (80.0 cm³)', [('لا، حجم المحلول 125 cm³ · No (125 cm³)', 'ضُربت الكتلة في الكثافة بدل القسمة عليها.'), ('يتسع تمامًا، حجمه 100 cm³ · Exactly 100 cm³', 'عوملت كثافة المحلول كأنها 1 g/cm³ مثل الماء.'), ('لا يمكن الحكم دون معرفة درجة الحرارة · Cannot be decided', 'الكثافة معطاة، فالحجم يُحسب مباشرة.')],
  '$1.25\\ \\text{kg/dm}^3 = 1.25\\ \\text{g/cm}^3$، فـ $V = 100.0/1.25 = 80.0\\ \\text{cm}^3 < 100\\ \\text{cm}^3$؛ فالدورق يتسع.', level='تطبيق'))
L2.append(choice('2.19-B', 'هل يتسع أنبوب اختبار حجمه 20 cm³ لـ 0.25 kg من الزئبق عند 25 °C؟ (ρ(Hg) = 13.6 g/cm³)', 'Is there enough room for 0.25 kg mercury at 25 °C in a 20 cm³ test tube? ρ(Hg) = 13.6 g/cm³',
  'نعم، حجم الزئبق 18.4 cm³ · Yes (18.4 cm³)', [('لا، حجم الزئبق 250 cm³ · No (250 cm³)', 'عومل الزئبق كأن كثافته 1 g/cm³.'), ('لا، حجم الزئبق 34.0 cm³ · No (34.0 cm³)', 'ضُربت الكتلة بالكيلوجرام في الكثافة.'), ('نعم، حجم الزئبق 0.0184 cm³ · Yes (0.0184 cm³)', 'لم تُحوَّل 0.25 kg إلى 250 g.')],
  '$V = \\dfrac{250\\ \\text{g}}{13.6\\ \\text{g/cm}^3} = 18.4\\ \\text{cm}^3 < 20\\ \\text{cm}^3$؛ فالأنبوب يتسع.', level='تطبيق'))
m = 5e-3*0.082; n = m/H2
L2.append(NQ('2.20-A', 'كم جزيء هيدروجين في 5.00 cm³ من غاز الهيدروجين عند 25 °C و0.101 MPa إذا كانت كثافته في هذه الحالة 0.082 g/dm³؟', 'How many hydrogen molecules does 5.00 cm³ hydrogen gas contain at 25 °C, 0.101 MPa if in this state its density is 0.082 g/dm³?', sci(n*NA), None,
  [(sci(5*0.082/H2*NA), 'لم يُحوَّل الحجم من cm³ إلى dm³.'), (sci(m/1*NA), 'استُعملت الكتلة المولية 1 g/mol (ذرة H) بدل 2 g/mol لجزيء H₂.'), (sci(n), 'توقف الحل عند كمية المادة.')],
  f'$V = 5.00\\ \\text{{cm}}^3 = 0.00500\\ \\text{{dm}}^3$؛ $m = 0.082\\times0.00500 = 4.1\\times10^{{-4}}\\ \\text{{g}}$؛ $n = m/2 = 2.05\\times10^{{-4}}\\ \\text{{mol}}$؛ $N = n\\times N_A = {latex(n*NA)}$.', level='تطبيق', diff='صعب'))
for ref, ar, en, V, d, Mx, nm in [('2.20-B', 'كم جزيئًا في 4.00 cm³ من البروم Br₂؟ (ρ(Br₂) = 3.12 g/cm³)', 'How many molecules does 4.00 cm³ bromine contain? ρ(Br₂) = 3.12 g/cm³', 4, 3.12, Br2, 'Br₂'),
                                  ('2.21-A', 'كم جزيء بروم في 5.00 cm³ من البروم إذا كانت كثافته 3.12 kg/dm³؟', 'How many bromine molecules does 5.00 cm³ bromine contain if its density is 3.12 kg/dm³?', 5, 3.12, Br2, 'Br₂'),
                                  ('2.21-B', 'كم ذرة مغنيسيوم في 5.00 cm³ من المغنيسيوم إذا كانت كثافته 1.75 kg/dm³؟', 'How many magnesium atoms does 5.00 cm³ magnesium contain if its density is 1.75 kg/dm³?', 5, 1.75, Mg, 'Mg')]:
    m = V*d; n = m/Mx
    wrong = [(sci(m/(Mx/2)*NA), 'استُعملت الكتلة المولية لذرة Br (80 g/mol) بدل جزيء Br₂ (160 g/mol).') if nm == 'Br₂' else (sci(m/(2*Mx)*NA), 'عومل المغنيسيوم كأنه جزيء ثنائي الذرة Mg₂؛ الفلز يتكون من ذرات مفردة.'),
             (sci(V/d/Mx*NA), 'قُسم الحجم على الكثافة لحساب الكتلة بدل الضرب.'), (sci(n), 'توقف الحل عند كمية المادة.')]
    L2.append(NQ(ref, ar, en, sci(n*NA), None, wrong,
      f'$m = \\rho V = {d:g}\\times{V:g} = {sig(m, 3)}\\ \\text{{g}}$ (لأن {d:g} kg/dm³ = {d:g} g/cm³)؛ $n = m/M = {sig(m, 3)}/{Mx:g} = {sig(n, 3)}\\ \\text{{mol}}$؛ $N = n\\times N_A = {latex(n*NA)}$.', diff='متوسط'))
L2.append(choice('2.22-A', 'أيهما يحتوي ذرات فلز أكثر: 10.0 cm³ مغنيسيوم أم 10.0 cm³ ألومنيوم؟ (ρ(Al) = 2.70 g/cm³، ρ(Mg) = 1.75 g/cm³)', 'Which contains more metal atoms: 10.0 cm³ magnesium or 10.0 cm³ aluminum? ρ(Al) = 2.70 g/cm³; ρ(Mg) = 1.75 g/cm³',
  '10.0 cm³ Al', [('10.0 cm³ Mg', 'كمية Mg $= 17.5/24 = 0.729\\ \\text{mol}$ أقل من كمية Al $= 27.0/27 = 1.00\\ \\text{mol}$.'), ('متساويان (Equal)', 'تساوي الحجم لا يعني تساوي عدد الذرات؛ الكثافة والكتلة المولية مختلفتان.'), ('لا يمكن التحديد (Cannot be determined)', 'الكثافة والكتلة المولية معلومتان، فالمقارنة ممكنة بالحساب.')],
  '$n(\\text{Mg}) = \\dfrac{1.75\\times10.0}{24} = 0.729\\ \\text{mol}$، و$n(\\text{Al}) = \\dfrac{2.70\\times10.0}{27} = 1.00\\ \\text{mol}$؛ فالألومنيوم يحتوي ذرات أكثر.'))
L2.append(choice('2.22-B', 'أيهما يحتوي وحدات بنائية (جسيمات) أكثر: 4.0 cm³ بروم أم 4.0 cm³ زئبق؟ (ρ(Br₂) = 3.12 g/cm³، ρ(Hg) = 13.6 g/cm³)', 'Which contains more elementary entities: 4.0 cm³ bromine or 4.0 cm³ mercury? ρ(Br₂) = 3.12 g/cm³; ρ(Hg) = 13.6 g/cm³',
  '4.0 cm³ Hg', [('4.0 cm³ Br₂', 'جزيئات Br₂: $12.5/160 = 0.078\\ \\text{mol}$، أقل من ذرات Hg: $54.4/200.6 = 0.271\\ \\text{mol}$.'), ('متساويان (Equal)', 'تساوي الحجم لا يعني تساوي عدد الجسيمات.'), ('لا يمكن التحديد (Cannot be determined)', 'الكثافة والكتلة المولية معلومتان، فالمقارنة ممكنة.')],
  'الوحدة البنائية للبروم جزيء Br₂ (160 g/mol) وللزئبق ذرة Hg (200.6 g/mol): $n(\\text{Br}_2) = \\dfrac{3.12\\times4.0}{160} = 0.078\\ \\text{mol}$، و$n(\\text{Hg}) = \\dfrac{13.6\\times4.0}{200.6} = 0.271\\ \\text{mol}$؛ فالزئبق أكثر.'))
PRE = {'2.15': 'الكثافة = الكتلة ÷ الحجم: ', '2.16': 'الكتلة = الكثافة × الحجم: ', '2.17': 'الحجم = الكتلة ÷ الكثافة: '}
for q in L2:
    k = q['source_ref'].split('· ')[-1][:4]
    if q['explanation'].startswith('$') and k in PRE: q['explanation'] = PRE[k] + q['explanation']
write('../questions/1-2.json', 'الكثافة', L2)

# ======================= الدرس 3: قانون أفوجادرو =======================
L3 = []
L3.append(choice('3.23-A', 'خزانان حجم كل منهما 11.5 dm³، في أحدهما هيدروجين وفي الآخر كلور، عند 29 °C و0.458 MPa. إذا كانت كمية الهيدروجين 2.1 mol، فما كمية الكلور في الخزان الآخر؟', 'There are two tanks whose volume is 11.5 dm³, one containing hydrogen, the other chlorine gas, at 29 °C and 0.458 MPa. The amount of hydrogen is 2.1 mol. What is the amount of chlorine in the other tank?',
  '2.1 mol', [('74.6 mol', 'ضُربت في نسبة الكتل المولية (71/2)؛ قانون أفوجادرو يساوي بين أعداد الجزيئات لا الكتل.'), ('0.059 mol', 'قُسمت على نسبة الكتل المولية.'), ('4.2 mol', 'عوملت ذرات الكلور بدل جزيئاته.')],
  'وفق قانون أفوجادرو: الحجوم المتساوية من الغازات عند درجة الحرارة والضغط نفسيهما تحتوي العدد نفسه من الجزيئات، فكمية الكلور = كمية الهيدروجين = 2.1 mol.', level='فهم', diff='سهل', kind='مفهوم'))
L3.append(choice('3.23-B', 'خزانان حجم كل منهما 4.7 dm³، في أحدهما أكسجين وفي الآخر نيتروجين، عند 15 °C و0.615 MPa. ما العلاقة بين عدد جزيئات النيتروجين وعدد جزيئات الأكسجين؟', 'There are two tanks whose volume is 4.7 dm³, one containing oxygen, the other nitrogen gas, at 15 °C and 0.615 MPa. How does the number of nitrogen molecules compare with the number of oxygen molecules?',
  'متساويان · They are equal', [('جزيئات N₂ أكثر بنسبة 32 : 28 · N₂ more by 32 : 28', 'نسبة الكتل المولية تحدد الكتلة لا عدد الجزيئات عند تساوي الحجم والظروف.'), ('جزيئات O₂ أكثر بنسبة 32 : 28 · O₂ more by 32 : 28', 'عدد الجزيئات لا يعتمد على نوع الغاز عند تساوي الحجم والضغط ودرجة الحرارة.'), ('لا يمكن المقارنة دون معرفة الكتلتين · Cannot be compared', 'قانون أفوجادرو يكفي للمقارنة دون الكتل.')],
  'الغازان في الحجم نفسه وعند درجة الحرارة والضغط نفسيهما، فوفق قانون أفوجادرو يحتويان العدد نفسه من الجزيئات.', level='فهم', diff='سهل', kind='مفهوم'))
n = 42/H2
L3.append(NQ('3.24-A', 'خزانان حجم كل منهما 2.3 dm³، في أحدهما هيدروجين وفي الآخر كلور، عند 17 °C و22.67 MPa. ما كتلة الكلور إذا كانت كتلة الهيدروجين في الخزان الآخر 42.0 g؟', 'There are two tanks whose volume is 2.3 dm³, one containing hydrogen, the other chlorine gas, at 17 °C and 22.67 MPa. What is the mass of chlorine if the mass of hydrogen in the other tank is 42.0 g?', n*Cl2/1000, 'kg',
  [(42/1000, 'عُدّت الكتلتان متساويتين؛ قانون أفوجادرو يساوي بين أعداد الجزيئات.'), (n*Cl/1000, 'استُعملت الكتلة المولية لذرة Cl (35.5) بدل جزيء Cl₂ (71).'), (42/Cl2*H2/1000*1000, 'عُكست النسبة بين الكتلتين الموليتين.')],
  f'$n(\\text{{H}}_2) = 42.0/2 = 21.0\\ \\text{{mol}}$ = $n(\\text{{Cl}}_2)$ (قانون أفوجادرو)، فكتلة الكلور $= 21.0\\times71 = 1491\\ \\text{{g}} \\approx 1.49\\ \\text{{kg}}$.', diff='متوسط'))
n = (22.4 - 20.0)*1000/CH4
L3.append(NQ('3.24-B', 'ثلاثة خزانات متساوية الحجم فيها هيدروجين وميثان وهيليوم على الترتيب، عند درجة الحرارة والضغط نفسيهما. كتلة كل خزان فارغ 20.0 kg، وكتلة خزان الميثان 22.4 kg. كم كيلوجرامًا من الهيدروجين ومن الهيليوم في الخزانين الآخرين؟', 'There are three tanks of the same volume containing hydrogen, methane and helium gas respectively. The mass of the empty tanks is 20.0 kg; their temperature and pressure are the same. The mass of the tank containing methane is 22.4 kg. How many kg hydrogen and helium do the other tanks contain?', f'H₂: {sig(n*H2/1000, 3)} kg · He: {sig(n*He/1000, 3)} kg', None,
  [('H₂: 2.40 kg · He: 2.40 kg', 'عُدّت الكتل متساوية؛ المتساوي هو كمية المادة.'), (f'H₂: {sig(n*H/1000, 3)} kg · He: {sig(n*He/1000, 3)} kg', 'استُعملت الكتلة المولية لذرة H بدل جزيء H₂.'), (f'H₂: {sig(n*He/1000, 3)} kg · He: {sig(n*H2/1000, 3)} kg', 'بُدّلت الكتلتان؛ الكتلة المولية للهيليوم (4) ضعف الهيدروجين (2).')],
  f'كتلة الميثان $= 22.4 - 20.0 = 2.4\\ \\text{{kg}}$، فكمية المادة $= 2400/16 = 150\\ \\text{{mol}}$، وهي نفسها في كل خزان (قانون أفوجادرو): $m(\\text{{H}}_2) = 150\\times2 = 300\\ \\text{{g}} = 0.300\\ \\text{{kg}}$، و$m(\\text{{He}}) = 150\\times4 = 600\\ \\text{{g}} = 0.600\\ \\text{{kg}}$.', level='تحليل', diff='صعب'))
write('../questions/1-3.json', 'قانون أفوجادرو', L3)

# ======================= الدرس 4: الحجم المولاري =======================
L4 = []
NOTE = ' (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)'
def vol_q(ref, ar, en, n_mol, state, out_unit='dm³', scale=1, extra=''):
    Vm, other = (VN, VS) if state == 'N' else (VS, VN)
    V = n_mol*Vm*scale
    return NQ(ref, ar, en, V, out_unit, [(n_mol*other*scale, 'استُعمل الحجم المولاري للظروف الأخرى (' + ('القياسية 24.5' if state == 'N' else 'العادية 22.41') + ' dm³/mol).'),
      (n_mol/Vm*scale, 'قُسمت كمية المادة على الحجم المولاري بدل الضرب.'), (Vm*scale if abs(n_mol - 1) > 1e-9 else 2*Vm*scale, 'كُتب الحجم المولاري (حجم 1 mol) دون الضرب في كمية المادة.')],
      f'{extra}$V = n\\times V_m = {sig(n_mol, 4)}\\ \\text{{mol}}\\times{Vm:g}\\ \\text{{dm}}^3\\text{{/mol}} = {sig(n_mol*Vm, 3)}\\ \\text{{dm}}^3$' + (f' $= {sig(V, 3)}\\ \\text{{{out_unit}}}$' if scale != 1 else '') + '.' + NOTE, diff='سهل')
L4.append(vol_q('4.25-A', 'ما حجم 0.5 mol من الميثان في الظروف العادية؟', 'What is the volume of 0.5 mol methane in normal state?', 0.5, 'N'))
L4.append(choice('4.25-B', 'ما حجم 0.5 mol من غاز الكلور في الظروف العادية؟', 'What is the volume of 0.5 mol chlorine gas in normal state?', '11.2 dm³',
  [('35.5 dm³', 'كُتبت كتلة 0.5 mol من الكلور بالجرام على أنها حجم.'), ('5.60 dm³', 'قُسم على عدد ذرات الجزيء؛ الحجم المولاري للجزيئات لا يعتمد على عدد ذراتها.'), ('12.3 dm³', 'استُعمل الحجم المولاري للظروف القياسية (24.5 dm³/mol).')],
  'الحجم المولاري لا يعتمد على نوع الغاز: $V = 0.5\\times22.41 = 11.2\\ \\text{dm}^3$، وهو حجم 0.5 mol من الميثان نفسه.' + NOTE, level='فهم', diff='سهل', kind='حساب'))
L4.append(vol_q('4.25-C', 'ما حجم 0.5 mol من غاز الكلور في الظروف القياسية؟', 'What is the volume of 0.5 mol chlorine gas in standard state?', 0.5, 'S'))
L4.append(vol_q('4.25-D', 'ما حجم 0.5 kmol من غاز الكلور في الظروف القياسية؟', 'What is the volume of 0.5 kmol chlorine gas in standard state?', 500, 'S', 'm³', 1e-3, 'نحوّل 0.5 kmol إلى 500 mol: '))
L4.append(vol_q('4.26-A', 'ما حجم 6×10²² جزيء ميثان في الظروف العادية؟', 'What is the volume of 6×10²² methane molecules in normal state?', 0.1, 'N', extra='$n = 6\\times10^{22}/6\\times10^{23} = 0.100\\ \\text{mol}$؛ '))
L4.append(vol_q('4.26-C', 'ما حجم 6×10²² جزيء كلور في الظروف القياسية؟', 'What is the volume of 6×10²² chlorine molecules in standard state?', 0.1, 'S', extra='$n = 6\\times10^{22}/6\\times10^{23} = 0.100\\ \\text{mol}$؛ '))
L4.append(vol_q('4.26-D', 'ما حجم 3.6×10²⁴ جزيء ميثان في الظروف القياسية؟', 'What is the volume of 3.6×10²⁴ methane molecules in standard state?', 6, 'S', extra='$n = 3.6\\times10^{24}/6\\times10^{23} = 6.00\\ \\text{mol}$؛ '))
L4.append(vol_q('4.27-A', 'ما حجم 5.00 g من الهيدروجين في الظروف القياسية؟', 'What is the volume of 5.00 g hydrogen in standard state?', 2.5, 'S', extra='$n = 5.00/2 = 2.50\\ \\text{mol}$ (الهيدروجين جزيئات H₂)؛ '))
L4.append(vol_q('4.27-B', 'ما حجم 5.00 g من الميثان في الظروف القياسية؟', 'What is the volume of 5.00 g methane in standard state?', 5/16, 'S', extra='$n = 5.00/16 = 0.3125\\ \\text{mol}$؛ '))
def n_from_V(ref, ar, en, V_dm3, state, out='mol'):
    Vm, other = (VN, VS) if state == 'N' else (VS, VN)
    n = V_dm3/Vm
    return NQ(ref, ar, en, n, out, [(V_dm3/other, 'استُعمل الحجم المولاري للظروف الأخرى.'), (V_dm3*Vm, 'ضُرب الحجم في الحجم المولاري بدل القسمة.'), (n*1000 if V_dm3 > 100 else n/1000, 'خطأ في تحويل m³ إلى dm³.' if V_dm3 > 100 else 'حُوّل الحجم إلى m³ دون حاجة.')],
      f'$n = \\dfrac{{V}}{{V_m}} = \\dfrac{{{V_dm3:g}\\ \\text{{dm}}^3}}{{{Vm:g}\\ \\text{{dm}}^3\\text{{/mol}}}} = {sig(n, 3)}\\ \\text{{mol}}$.' + (' (حُوّل 3.5 m³ إلى 3500 dm³.)' if V_dm3 > 100 else '') + NOTE, diff='سهل')
L4.append(n_from_V('4.28-A', 'ما كمية المادة في 6.00 dm³ من الميثان في الظروف العادية؟', 'What is the amount of substance of 6.00 dm³ methane in normal state?', 6, 'N'))
L4.append(n_from_V('4.28-C', 'ما كمية المادة في 6.00 dm³ من الكلور في الظروف القياسية؟', 'What is the amount of substance of 6.00 dm³ chlorine in standard state?', 6, 'S'))
L4.append(n_from_V('4.28-D', 'ما كمية المادة في 3.5 m³ من الميثان في الظروف القياسية؟', 'What is the amount of substance of 3.5 m³ methane in standard state?', 3500, 'S'))
for ref, ar, en, V in [('4.29-A', 'كم جزيئًا في 6.00 dm³ من الميثان في الظروف القياسية؟', 'How many molecules does 6.00 dm³ methane contain in standard state?', 6),
                       ('4.29-B', 'كم جزيئًا في 6.00 m³ من الهيدروجين في الظروف القياسية؟', 'How many molecules does 6.00 m³ hydrogen contain in standard state?', 6000),
                       ('4.29-C', 'كم جزيئًا في 5.00 cm³ من الكلور في الظروف القياسية؟', 'How many molecules does 5.00 cm³ chlorine contain in standard state?', 5e-3)]:
    n = V/VS
    L4.append(NQ(ref, ar, en, sci(n*NA), None, [(sci(V/VN*NA), 'استُعمل الحجم المولاري للظروف العادية (22.41 dm³/mol).'), (sci(n*NA*1000) if V != 6 else sci(n*NA/1000), 'خطأ في تحويل وحدة الحجم إلى dm³.' if V != 6 else 'حُوّل الحجم إلى m³ دون حاجة.'), (sci(n), 'توقف الحل عند كمية المادة.')],
      f'$V = {sig(V, 3)}\\ \\text{{dm}}^3$؛ $n = V/V_m = {sig(V, 3)}/24.5 = {latex(n)}\\ \\text{{mol}}$؛ $N = n\\times N_A = {latex(n*NA)}$.' + NOTE, diff='متوسط'))
for ref, ar, en, V, Mx, unit, scale, nm in [('4.30-A', 'ما كتلة 4.00 dm³ من الميثان في الظروف القياسية؟', 'What is the mass of 4.00 dm³ methane in standard state?', 4, CH4, 'g', 1, 'CH₄'),
                                            ('4.30-B', 'ما كتلة 4.00 cm³ من الهيدروجين في الظروف القياسية؟', 'What is the mass of 4.00 cm³ hydrogen in standard state?', 4e-3, H2, 'mg', 1000, 'H₂'),
                                            ('4.30-C', 'ما كتلة 6.5 m³ من النيتروجين في الظروف القياسية؟', 'What is the mass of 6.5 m³ nitrogen in standard state?', 6500, N2, 'kg', 1e-3, 'N₂')]:
    n = V/VS; m = n*Mx
    L4.append(NQ(ref, ar, en, m*scale, unit, [(V/VN*Mx*scale, 'استُعمل الحجم المولاري للظروف العادية.'), (n*(Mx/2)*scale if nm != 'CH₄' else n*C*scale, 'استُعملت كتلة الذرة بدل الجزيء الثنائي.' if nm != 'CH₄' else 'استُعملت كتلة الكربون وحده (12) بدل CH₄ (16).'), (V*Mx/VS*scale*1000 if nm != 'CH₄' else V*Mx, 'خطأ في تحويل الوحدات بمقدار 1000 مرة.' if nm != 'CH₄' else 'ضُرب الحجم في الكتلة المولية دون القسمة على الحجم المولاري.')],
      f'$n = {sig(V, 3)}/24.5 = {latex(n)}\\ \\text{{mol}}$؛ $m = n\\times M = {latex(n)}\\times{Mx:g} = {latex(m)}\\ \\text{{g}}$' + (f' $= {sig(m*scale, 3)}\\ \\text{{{unit}}}$.' if scale != 1 else '.') + NOTE, diff='متوسط'))
def cmp2(ref, ar, en, a_lbl, b_lbl, a_val, b_val, unit, what, expl, level='تحليل'):
    eq = abs(a_val - b_val) < 1e-9*max(a_val, b_val)
    E, X = 'متساويان (Equal)', 'لا يمكن التحديد (Cannot be determined)'
    corr = E if eq else a_lbl if a_val > b_val else b_lbl
    vals = f'{what}: {sig(a_val, 3)} {unit}'.rstrip() + f' مقابل {sig(b_val, 3)} {unit}'.rstrip()
    notes = {a_lbl: vals + ('؛ فهما متساويان.' if eq else '.'), b_lbl: vals + ('؛ فهما متساويان.' if eq else '.'), E: f'القيمتان غير متساويتين ({vals}).', X: 'الغازان في الظروف نفسها، فالمقارنة ممكنة بقانون أفوجادرو دون معرفة الظروف بالضبط.'}
    return choice(ref, ar, en, corr, [(o, notes[o]) for o in (a_lbl, b_lbl, E, X) if o != corr], expl, level=level)
L4.append(cmp2('4.31-A', 'أيهما يشغل حجمًا أكبر في الظروف نفسها: 1.0 g ميثان أم 1.0 g غاز كلور؟', 'Which has the greater volume in the same state: 1.0 g methane or 1.0 g chlorine gas?', '1.0 g CH₄', '1.0 g Cl₂', 1/CH4, 1/Cl2, 'mol', 'كمية المادة',
  'في الظروف نفسها يتناسب الحجم مع كمية المادة: $n(\\text{CH}_4) = 1.0/16 = 0.0625\\ \\text{mol}$ أكبر من $n(\\text{Cl}_2) = 1.0/71 = 0.0141\\ \\text{mol}$؛ فالميثان يشغل حجمًا أكبر.', level='فهم'))
L4.append(cmp2('4.31-B', 'أيهما يشغل حجمًا أكبر في الظروف نفسها: 5.0 g ثاني أكسيد الكربون أم 5.0 g ثاني أكسيد الكبريت؟', 'Which has the greater volume in the same state: 5.0 g carbon dioxide or 5.0 g sulfur dioxide gas?', '5.0 g CO₂', '5.0 g SO₂', 5/CO2, 5/SO2, 'mol', 'كمية المادة',
  'عند تساوي الكتلة يكون الحجم أكبر للغاز ذي الكتلة المولية الأصغر: $M(\\text{CO}_2) = 44$ و$M(\\text{SO}_2) = 64\\ \\text{g/mol}$، فـ CO₂ أكبر حجمًا.', level='فهم'))
L4.append(cmp2('4.31-C', 'أيهما يشغل حجمًا أكبر في الظروف نفسها: 1.0 kg هيليوم أم 0.5 kg هيدروجين؟', 'Which has the greater volume in the same state: 1.0 kg helium or 0.5 kg hydrogen gas?', '1.0 kg He', '0.5 kg H₂', 1000/He, 500/H2, 'mol', 'كمية المادة',
  '$n(\\text{He}) = 1000/4 = 250\\ \\text{mol}$، و$n(\\text{H}_2) = 500/2 = 250\\ \\text{mol}$؛ كميتا المادة متساويتان فالحجمان متساويان.'))
L4.append(cmp2('4.32-A', 'أيهما أكبر كتلة في الظروف نفسها: 1.0 dm³ ميثان أم 1.0 dm³ غاز كلور؟', 'Which has the greater mass in the same state: 1.0 dm³ methane or 1.0 dm³ chlorine gas?', '1.0 dm³ CH₄', '1.0 dm³ Cl₂', CH4, Cl2, 'g/mol', 'الكتلة المولية',
  'الحجمان المتساويان في الظروف نفسها فيهما كمية المادة نفسها (أفوجادرو)، فالأثقل صاحب الكتلة المولية الأكبر: الكلور (71 g/mol) أثقل من الميثان (16 g/mol).', level='فهم'))
L4.append(cmp2('4.32-C', 'أيهما أكبر كتلة في الظروف نفسها: 15.0 cm³ أرجون أم 35.0 cm³ هيدروجين؟', 'Which has the greater mass in the same state: 15.0 cm³ argon or 35.0 cm³ hydrogen gas?', '15.0 cm³ Ar', '35.0 cm³ H₂', 15*40, 35*H2, '', 'الكتلة النسبية (الحجم × الكتلة المولية)',
  'في الظروف نفسها تتناسب الكتلة مع (الحجم × الكتلة المولية): الأرجون $15.0\\times40 = 600$ والهيدروجين $35.0\\times2 = 70$؛ فالأرجون أثقل رغم صغر حجمه.'))
L4.append(NQ('4.33-B', 'كم جرامًا من الميثان يشغل الحجم نفسه الذي يشغله 17.75 g من غاز الكلور في الظروف نفسها؟', 'How many grams of methane have the same volume as 17.75 g chlorine gas in the same state?', 17.75/Cl2*CH4, 'g',
  [(17.75, 'تساوي الحجم لا يعني تساوي الكتلة.'), (17.75/Cl*CH4, 'استُعملت الكتلة المولية لذرة Cl (35.5) بدل Cl₂ (71).'), (17.75*Cl2/CH4, 'عُكست النسبة بين الكتلتين الموليتين.')],
  'الحجم نفسه في الظروف نفسها ← كمية المادة نفسها: $n(\\text{Cl}_2) = 17.75/71 = 0.250\\ \\text{mol}$، فكتلة الميثان $= 0.250\\times16 = 4.00\\ \\text{g}$.'))
Mx = 0.653/(0.1/VS)
L4.append(choice('4.34-A', 'بخار عنصر يتكون من جزيئات ثنائية الذرة. كتلة 100.0 cm³ من هذا الغاز في الظروف القياسية 0.653 g. ما العنصر؟', 'The vapor of an element consists of diatomic molecules. The mass of 100.0 cm³ of the gas in standard state is 0.653 g. Which element is this?',
  'البروم (Br₂) · Bromine', [('الأكسجين (O₂) · Oxygen', 'الكتلة المولية لـ O₂ هي 32 g/mol لا 160 g/mol.'), ('الكلور (Cl₂) · Chlorine', 'الكتلة المولية لـ Cl₂ هي 71 g/mol لا 160 g/mol.'), ('اليود (I₂) · Iodine', 'الكتلة المولية لـ I₂ نحو 254 g/mol لا 160 g/mol.')],
  f'$n = 0.1000/24.5 = 4.08\\times10^{{-3}}\\ \\text{{mol}}$، فـ $M = 0.653/4.08\\times10^{{-3}} = {sig(Mx, 3)}\\ \\text{{g/mol}}$ للجزيء الثنائي، فالكتلة الذرية $= 80$: إنه البروم Br₂.', level='تحليل', diff='صعب', kind='استنتاج'))
L4.append(choice('4.34-B', 'كتلة 1.00 dm³ من غاز الهيليوم في الظروف القياسية 0.1630 g. كم ذرة يتكون منها جزيء الهيليوم؟', 'The mass of 1.00 dm³ helium gas in standard state is 0.1630 g. How many atoms build up a helium molecule?',
  '1', [('2', 'لو كان ثنائي الذرة لكانت كتلته المولية 8 g/mol، والمحسوب 4 g/mol.'), ('4', 'كُتبت الكتلة المولية (4 g/mol) على أنها عدد الذرات.'), ('3', 'لا يتفق مع الكتلة المولية المحسوبة.')],
  '$M = \\rho\\times V_m = 0.1630\\times24.5 = 3.99 \\approx 4\\ \\text{g/mol}$، وهي الكتلة المولية لذرة He؛ فجزيء الهيليوم ذرة واحدة (غاز نبيل أحادي الذرة).', level='تحليل', diff='متوسط', kind='استنتاج'))
write('../questions/1-4.json', 'الحجم المولاري للغازات', L4)

# ======================= الدرس 5: الكثافة النسبية للغازات =======================
L5 = []
for ref, ar, en, Mx, state, nm in [('5.35-A', 'ما كثافة غاز الكلور في الظروف القياسية؟', 'What is the density of chlorine gas in standard state?', Cl2, 'S', 'Cl₂'),
                                   ('5.35-B', 'ما كثافة غاز الهيدروجين في الظروف القياسية؟', 'What is the density of hydrogen gas in standard state?', H2, 'S', 'H₂'),
                                   ('5.35-C', 'ما كثافة غاز الكلور في الظروف العادية؟', 'What is the density of chlorine gas in normal state?', Cl2, 'N', 'Cl₂'),
                                   ('5.35-D', 'ما كثافة غاز الهيدروجين في الظروف العادية؟', 'What is the density of hydrogen gas in normal state?', H2, 'N', 'H₂')]:
    Vm, other = (VN, VS) if state == 'N' else (VS, VN)
    d = Mx/Vm
    L5.append(NQ(ref, ar, en, d, 'g/dm³', [(Mx/other, 'استُعمل الحجم المولاري للظروف الأخرى.'), (Vm/Mx, 'قُسم الحجم المولاري على الكتلة المولية (مقلوب الكثافة).'), (Mx/2/Vm, 'استُعملت كتلة الذرة بدل الجزيء الثنائي.')],
      f'كثافة الغاز = كتلة 1 mol ÷ حجم 1 mol: $\\rho = \\dfrac{{M}}{{V_m}} = \\dfrac{{{Mx:g}\\ \\text{{g/mol}}}}{{{Vm:g}\\ \\text{{dm}}^3\\text{{/mol}}}} = {sig(d, 3)}\\ \\text{{g/dm}}^3$.' + NOTE, diff='سهل'))
L5.append(choice('5.36', 'ما الكثافة النسبية للكلور بالنسبة إلى الهيدروجين في الظروف القياسية، وكيف تتغير في الظروف العادية؟', 'What is the relative density of chlorine referred to hydrogen in standard state, and how does it change in normal state?',
  '35.5 في الحالتين · 35.5 in both states', [('35.5 في القياسية و32.6 في العادية · 35.5 and 32.6', 'الكثافة النسبية = نسبة الكتلتين الموليتين، ولا تعتمد على الظروف.'), ('71 في الحالتين · 71 in both', 'قُسمت الكتلة المولية للكلور على الكتلة الذرية للهيدروجين (1) بدل H₂ (2).'), ('0.0282 في الحالتين · 0.0282 in both', 'عُكست النسبة: المطلوب كثافة الكلور بالنسبة إلى الهيدروجين.')],
  'الكثافة النسبية $\\rho_r = \\dfrac{\\rho_1}{\\rho_2} = \\dfrac{M_1/V_m}{M_2/V_m} = \\dfrac{M_1}{M_2} = \\dfrac{71}{2} = 35.5$. يُختصر $V_m$، فلا تعتمد الكثافة النسبية على الظروف، ولا وحدة لها.', level='فهم', diff='متوسط', kind='مفهوم'))
L5.append(choice('5.37', 'أي مجموعة من الغازات الآتية كلها تصلح لملء بالون يرتفع في الهواء؟ (متوسط الكتلة المولية للهواء 29 g/mol)', 'Which set of gases are all suitable for filling a balloon so that it flies upwards in the air? (The average molar mass of air is 29 g/mol.)',
  'H₂ و He و CH₄', [('H₂ و He و CO₂', 'CO₂ (44 g/mol) أثقل من الهواء.'), ('He و Ar و CH₄', 'Ar (40 g/mol) أثقل من الهواء.'), ('H₂ و O₂ و He', 'O₂ (32 g/mol) أثقل قليلًا من الهواء.')],
  'يرتفع البالون إذا كانت كثافة الغاز أقل من كثافة الهواء، أي كتلته المولية أقل من 29 g/mol: H₂ (2) وHe (4) وCH₄ (16) أخف من الهواء، أما CO₂ (44) وAr (40) وO₂ (32) فأثقل.', level='تطبيق', diff='سهل', kind='مفهوم'))
L5.append(NQ('5.38-A', 'ما الكثافة النسبية للنيتروجين بالنسبة إلى الأكسجين؟', 'What is the relative density of nitrogen referred to oxygen?', sig(N2/O2, 3), None,
  [(sig(O2/N2, 3), 'عُكست النسبة: المطلوب النيتروجين بالنسبة إلى الأكسجين.'), (sig(N/O*2, 3), 'استُعملت كتلتا ذرتين مختلفتين في البسط والمقام.'), ('0.875 g/dm³', 'الكثافة النسبية نسبة بلا وحدة.')],
  '$\\rho_r = \\dfrac{M(\\text{N}_2)}{M(\\text{O}_2)} = \\dfrac{28}{32} = 0.875$ (بلا وحدة).', diff='سهل'))
L5.append(NQ('5.38-B', 'ما الكثافة النسبية لغاز ثاني أكسيد الكربون بالنسبة إلى الهيليوم؟', 'What is the relative density of carbon dioxide gas referred to helium?', '11.0', None,
  [('0.0909', 'عُكست النسبة.'), ('5.50', 'عومل الهيليوم كأنه ثنائي الذرة (8 g/mol).'), ('3.00', 'استُعملت كتلة الكربون (12) بدل CO₂ (44).')],
  '$\\rho_r = \\dfrac{M(\\text{CO}_2)}{M(\\text{He})} = \\dfrac{44}{4} = 11.0$؛ الهيليوم غاز أحادي الذرة.', diff='سهل'))
L5.append(NQ('5.39-A', 'ما الكتلة المولية لغاز كثافته النسبية بالنسبة إلى النيتروجين 1.143؟', 'Determine the molar mass of the gas whose relative density referred to nitrogen is 1.143.', 1.143*N2, 'g/mol',
  [(1.143*N, 'استُعملت الكتلة الذرية للنيتروجين (14) بدل N₂ (28).'), (N2/1.143, 'قُسمت الكتلة المولية للنيتروجين على الكثافة النسبية بدل الضرب.'), (1.143*29, 'استُعمل متوسط الكتلة المولية للهواء بدل النيتروجين.')],
  '$M = \\rho_r\\times M(\\text{N}_2) = 1.143\\times28 = 32.0\\ \\text{g/mol}$ (قد يكون الأكسجين O₂).', diff='متوسط'))
L5.append(choice('5.39-B', 'كم ذرة في جزيء الكبريت عند درجة الحرارة التي تكون فيها الكثافة النسبية لبخار الكبريت بالنسبة إلى الهواء 2.21؟', 'How many atoms do sulfur molecules contain at the temperature where the relative density of sulfur vapor referred to air is 2.21?',
  '2 (S₂)', [('8 (S₈)', 'S₈ هي صيغة الكبريت الصلب؛ الكتلة المولية للبخار هنا 64 g/mol فقط.'), ('1 (S)', 'الكتلة المولية 64 g/mol ضعف الكتلة الذرية للكبريت (32).'), ('4 (S₄)', 'S₄ كتلته المولية 128 g/mol لا 64.')],
  '$M = 2.21\\times29 = 64.1\\ \\text{g/mol}$، وعدد الذرات $= 64.1/32 \\approx 2$؛ فالبخار عند هذه الدرجة جزيئات S₂.', level='تحليل', diff='صعب', kind='استنتاج'))
write('../questions/1-5.json', 'الكثافة النسبية للغازات', L5)
