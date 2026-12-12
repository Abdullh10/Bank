# الجزء 2، الدرس 5: مخاليط الغازات العضوية 1 (224–230) بأسلوب السؤال المطوَّر
# تكييف: 226-B «نقص إلى 6.0 cm³» (عبارة المرجع «نقص بمقدار 6.0» لا حل لها)، و229-B ألكينان (معطيات المرجع لا تتسق مع ألكانين).
from qlib import *
from figlib import flow_png
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
IMGDIR = '../../../public/qimg/nasmo/'
KOH = 'محلول KOH يمتص CO₂ فقط، فالنقص في الحجم = حجم CO₂، والمتبقي بعده هو الأكسجين (أو الهواء) الفائض.'
pc = lambda x: f'{g(x*100)}%'

# ---- 224 (A+B): نسبة O₂ إلى الخليط ----
xp = (4 - 3.5)/1.5; ye = (3.5 - 3.2)/0.5
L.append(XQ('224-AB',
  ('يعاير مهندس موقدين: الأول يحرق خليط البروبان والإيثان ويحتاج احتراقه التام إلى أربعة أضعاف حجمه من الأكسجين، والثاني يحرق خليط الإيثين والإيثان ويحتاج إلى 3.2 ضعف حجمه من الأكسجين (الحجوم في الظروف نفسها).',
   'An engineer calibrates two burners: the first burns a propane–ethane mixture needing four times its volume of oxygen for complete combustion; the second burns an ethene–ethane mixture needing 3.2 times its volume of oxygen (volumes in the same state).'),
  ('ما نسبة البروبان في الخليط الأول، وما نسبة الإيثين في الخليط الثاني؟', 'What is the percentage of propane in the first mixture and of ethene in the second?'),
  P(f'C₃H₈ {pc(xp)}', f'C₂H₄ {pc(ye)}'),
  [(P(f'C₃H₈ {pc(1 - xp)}', f'C₂H₄ {pc(1 - ye)}'), 'بُدّل المكوّنان (حُسبت نسبة الإيثان في الحالتين).'),
   (P(f'C₃H₈ {pc((4 - 3.5)/(5 - 3.5))}', f'C₂H₄ {pc((3.5 - 3.2)/(3.5 - 2))}'), 'أُخذ الإيثين يحتاج 2 O₂ لكل جزيء (والصحيح C₂H₄ + 3 O₂ → 2 CO₂ + 2 H₂O).'),
   (P(f'C₃H₈ {pc((4 - 3)/(5 - 3))}', f'C₂H₄ {pc(ye)}'), 'أُخذ الإيثان يحتاج 3 O₂ (بدل 3.5).')],
  ['الحاجة إلى O₂ لكل جزيء: C₃H₈ 5، C₂H₆ 3.5، C₂H₄ 3.',
   f'الخليط 1: $5x + 3.5(1 - x) = 4$ ⇒ $x = 0.5/1.5 = {g(xp)}$.',
   f'الخليط 2: $3y + 3.5(1 - y) = 3.2$ ⇒ $y = 0.3/0.5 = {g(ye)}$.'],
  order='asc'))

# ---- 224-C: CO₂ = 1.8 × الخليط ----
x = (1.8 - 1)/2
L.append(XQ('224-C',
  ('يقيس جهاز تحليل في محطة غاز كمية CO₂ الناتجة من احتراق خليط البروبان والميثان، فيجدها 1.8 ضعف كمية الخليط المحترق. وفي سجلّ المحطة أن كثافة الخليط لم تُقَس ذلك اليوم.',
   'An analyser at a gas station measures the CO₂ formed by burning a propane–methane mixture and finds it is 1.8 times the amount of mixture burned. The station log notes that the density of the mixture was not measured that day.'),
  ('ما التركيب الحجمي للخليط، وما كتلته المولية المتوسطة؟', 'What is the percentage by volume composition of the mixture, and its average molar mass?'),
  P(f'C₃H₈ {pc(x)}', f'CH₄ {pc(1 - x)}', f'{g(44*x + 16*(1 - x))} g/mol'),
  [(P(f'C₃H₈ {pc(1 - x)}', f'CH₄ {pc(x)}', f'{g(44*(1 - x) + 16*x)} g/mol'), 'بُدّل المكوّنان.'),
   (P(f'C₃H₈ {pc(0.8/3)}', f'CH₄ {pc(1 - 0.8/3)}', f'{g(44*0.8/3 + 16*(1 - 0.8/3))} g/mol'), 'قُسم الفرق 0.8 على 3 (ذرات C في البروبان) بدل 3 − 1 = 2.'),
   (P(f'C₃H₈ {pc(x)}', f'CH₄ {pc(1 - x)}', '30.0 g/mol'), 'أُخذ المتوسط البسيط (44 + 16)/2.')],
  ['كل جزيء C₃H₈ يعطي 3 CO₂ وكل جزيء CH₄ يعطي 1 CO₂.',
   f'$3x + (1 - x) = 1.8$ ⇒ $x(\\text{{C}}_3\\text{{H}}_8) = 0.8/2 = {g(x)}$.',
   f'$\\bar{{M}} = {g(x)}\\times44 + {g(1 - x)}\\times16 = {g(44*x + 16*(1 - x))}\\ \\text{{g/mol}}$.'],
  diff='متوسط', order='asc'))

# ---- 225 (A+B): H₂O/CO₂ ----
e = 0.4/0.6; b = 0.1/0.3
L.append(XQ('225',
  ('في مختبر لمراقبة جودة الوقود يُقاس ناتجا الاحتراق لخليطين: (1) خليط الإيثان والميثان كانت فيه كمية الماء 1.6 ضعف كمية CO₂، (2) خليط البروبان والبيوتان كانت فيه كمية الماء 1.30 ضعف كمية CO₂.',
   'In a fuel quality-control laboratory the combustion products of two mixtures are measured: (1) for an ethane–methane mixture the amount of water was 1.6 times that of CO₂; (2) for a propane–butane mixture the amount of water was 1.30 times that of CO₂.'),
  ('ما نسبة الإيثان في الأول، ونسبة البيوتان في الثاني؟', 'What is the percentage of ethane in the first and of butane in the second?'),
  P(f'C₂H₆ {pc(e)}', f'C₄H₁₀ {pc(b)}'),
  [(P(f'C₂H₆ {pc(1 - e)}', f'C₄H₁₀ {pc(1 - b)}'), 'بُدّل المكوّنان في الخليطين.'),
   (P(f'C₂H₆ {pc(e*30/(e*30 + (1 - e)*16))}', f'C₄H₁₀ {pc(b*58/(b*58 + (1 - b)*44))}'), 'حُسبت النسبة بالكتلة بدل النسبة بالحجم المطلوبة.'),
   (P(f'C₂H₆ {pc(e)}', f'C₄H₁₀ {pc((4 - 3.9)/(1.3*4 - 5))}'), 'عومل البيوتان كأنه يعطي 4 CO₂ و5 H₂O والبروبان 3 و4، لكن كُتبت المعادلة $4b + 3(1 - b)$ للماء بدل CO₂.')],
  ['النواتج لكل جزيء: CH₄ (1 CO₂، 2 H₂O)، C₂H₆ (2، 3)، C₃H₈ (3، 4)، C₄H₁₀ (4، 5).',
   f'(1): $3e + 2(1 - e) = 1.6[2e + (1 - e)]$ ⇒ $2 + e = 1.6 + 1.6e$ ⇒ $e = {g(e)}$.',
   f'(2): $5b + 4(1 - b) = 1.30[4b + 3(1 - b)]$ ⇒ $4 + b = 3.9 + 1.3b$ ⇒ $b = {g(b)}$.'],
  order='asc'))

def burn_dry(mix, O2):
    """mix: {(C, O2need): vol} → (CO₂, O₂ المتبقي)."""
    c = sum(v*k[0] for k, v in mix.items()); n = sum(v*k[1] for k, v in mix.items())
    return c, O2 - n, n

# ---- 226-A ----
m, et = 4.0, 6.0; c, left, used = burn_dry({(1, 2): m, (2, 3.5): et}, 33.0)
L.append(XQ('226-A',
  ('في مختبر لتحليل الغاز الطبيعي خُلط 10.0 cm³ من خليط الميثان والإيثان مع فائض من الأكسجين وأُشعل. بعد تكثيف الماء والعودة إلى الظروف الأصلية كان حجم الغاز 20.0 cm³، ونقص بمقدار 16.0 cm³ عند تمريره في محلول KOH.',
   'In a natural-gas analysis laboratory 10.0 cm³ of a methane–ethane mixture was mixed with excess oxygen and ignited. After condensing the water and returning to the original state the gas was 20.0 cm³, and it decreased by 16.0 cm³ when passed through KOH solution.'),
  ('ما نسبة الإيثان في الخليط، وما النسبة المئوية لفائض الأكسجين؟', 'What is the percentage of ethane in the mixture, and the percentage of oxygen excess?'),
  P('C₂H₆ 60.0%', f'{g(left/used*100)}%'),
  [(P('C₂H₆ 40.0%', f'{g(left/(4*3.5 + 6*2)*100)}%'), 'بُدّل الميثان والإيثان.'),
   (P('C₂H₆ 60.0%', f'{g(left/(used + left)*100)}%'), 'نُسب الفائض إلى الأكسجين المُدخل بدل المستهلك.'),
   (P('C₂H₆ 60.0%', '20.0%'), 'عُدّ حجم الأكسجين المتبقي (4.0 cm³) نسبةً من الغاز الجاف (20.0 cm³) فائضًا.')],
  [KOH + ' $V(\\text{CO}_2) = 16.0$ والأكسجين المتبقي $4.0\\ \\text{cm}^3$.',
   '$a + b = 10.0$ و$a + 2b = 16.0$ ⇒ $b(\\text{C}_2\\text{H}_6) = 6.0$ و$a(\\text{CH}_4) = 4.0\\ \\text{cm}^3$.',
   f'O₂ المستهلك $= 4.0\\times2 + 6.0\\times3.5 = {g(used, 2)}\\ \\text{{cm}}^3$، فالفائض $= 4.0/{g(used, 2)} = {g(left/used*100)}\\%$.'],
  order='asc'))

# ---- 226-B (مكيَّفة) ----
b4 = 64 - 3*20; p3 = 20 - b4; used = 5*p3 + 6.5*b4
L.append(XQ('226-B',
  ('حُلّل 20.0 cm³ من غاز بروبان–بيوتان بمزجه مع فائض من الأكسجين وإشعاله. بعد تكثيف الماء والعودة إلى الظروف الأصلية كان حجم الغاز 70.0 cm³، وصار 6.0 cm³ بعد تمريره في محلول KOH.',
   '20.0 cm³ of a propane–butane gas was analysed by mixing with excess oxygen and igniting. After condensing the water and returning to the original state the gas was 70.0 cm³, and 6.0 cm³ after passing through KOH solution.'),
  ('ما التركيب الحجمي للخليط، وما النسبة المئوية لفائض الأكسجين؟', 'What is the percentage by volume composition of the mixture, and the percentage of oxygen excess?'),
  P(f'C₃H₈ {pc(p3/20)}', f'C₄H₁₀ {pc(b4/20)}', f'{g(6/used*100)}%'),
  [(P(f'C₃H₈ {pc(b4/20)}', f'C₄H₁₀ {pc(p3/20)}', f'{g(6/(5*b4 + 6.5*p3)*100)}%'), 'بُدّل البروبان والبيوتان.'),
   (P(f'C₃H₈ {pc(p3/20)}', f'C₄H₁₀ {pc(b4/20)}', f'{g(6/(used + 6)*100)}%'), 'نُسب الفائض إلى الأكسجين المُدخل بدل المستهلك.'),
   (P(f'C₃H₈ {pc(p3/20)}', f'C₄H₁₀ {pc(b4/20)}', f'{g(6/70*100)}%'), 'عُدّت نسبة الأكسجين في الغاز الجاف فائضًا.')],
  [KOH + ' $V(\\text{CO}_2) = 70.0 - 6.0 = 64.0\\ \\text{cm}^3$.',
   f'$p + b = 20.0$ و$3p + 4b = 64.0$ ⇒ $b = 4.0$ و$p = 16.0\\ \\text{{cm}}^3$.',
   f'O₂ المستهلك $= 16.0\\times5 + 4.0\\times6.5 = {g(used, 3)}\\ \\text{{cm}}^3$، فالفائض $= 6.0/{g(used, 3)} = {g(6/used*100)}\\%$.'],
  order='asc'))

# ---- 227-A ----
p = (49 - 45)/0.5; q = 10 - p
L.append(XQ('227-A',
  ('في مصنع للبوليمرات خُلط 10.0 cm³ من خليط البروبان والبروبين مع 60.0 cm³ من الأكسجين وأُشعل. بعد تكثيف الماء والعودة إلى الظروف الأصلية بقي 41.0 cm³ من الغاز.',
   'In a polymer plant 10.0 cm³ of a propane–propene mixture was mixed with 60.0 cm³ oxygen and ignited. After condensing the water and returning to the original state 41.0 cm³ of gas remained.'),
  ('ما نسبة البروبين في الخليط، وما النسبة المئوية لفائض الأكسجين؟', 'What is the percentage of propene in the mixture, and the percentage of oxygen excess?'),
  P(f'C₃H₆ {pc(q/10)}', f'{g(11/49*100)}%'),
  [(P(f'C₃H₆ {pc(p/10)}', f'{g(11/49*100)}%'), 'حُسبت نسبة البروبان بدل البروبين.'),
   (P(f'C₃H₆ {pc(q/10)}', f'{g(11/60*100)}%'), 'نُسب الفائض إلى الأكسجين المُدخل بدل المستهلك.'),
   (P('C₃H₆ 50.0%', f'{g((60 - 47.5)/47.5*100)}%'), 'افتُرض خليط متساوٍ دون استعمال حجم الغاز المتبقي.')],
  ['الغازان فيهما 3 ذرات C، فـ $V(\\text{CO}_2) = 3\\times10.0 = 30.0$، والأكسجين المتبقي $41.0 - 30.0 = 11.0\\ \\text{cm}^3$.',
   'O₂ المستهلك $= 60.0 - 11.0 = 49.0 = 5p + 4.5q$ مع $p + q = 10.0$ (C₃H₆ + 4.5 O₂ → 3 CO₂ + 3 H₂O).',
   f'$0.5p = 4.0$ ⇒ $p = 8.0$ و$q = 2.0\\ \\text{{cm}}^3$؛ الفائض $= 11.0/49.0 = {g(11/49*100)}\\%$.'],
  order='asc'))

# ---- 227-B ----
e = 6.0; a = 14.0
L.append(XQ('227-B',
  ('في ورشة لحام يُحلَّل غاز مكوّن من الإيثان والأسيتيلين: خُلط 20.0 cm³ منه مع 100.0 cm³ من الأكسجين وأُشعل، فبقي بعد تكثيف الماء 84.0 cm³ (في الظروف الأصلية).',
   'In a welding workshop a gas of ethane and acetylene is analysed: 20.0 cm³ of it was mixed with 100.0 cm³ oxygen and ignited; 84.0 cm³ remained after condensing the water (original state).'),
  ('ما نسبة الأسيتيلين في الخليط، وما النسبة المئوية لفائض الأكسجين؟', 'What is the percentage of acetylene in the mixture, and the percentage of oxygen excess?'),
  P('C₂H₂ 70.0%', f'{g(44/56*100)}%'),
  [(P('C₂H₂ 30.0%', f'{g(44/56*100)}%'), 'حُسبت نسبة الإيثان بدل الأسيتيلين.'),
   (P('C₂H₂ 70.0%', '44.0%'), 'نُسب الفائض إلى الأكسجين المُدخل (100.0) بدل المستهلك.'),
   (P(f'C₂H₂ {pc((20 - 16/1.5)/20)}', f'{g(44/56*100)}%'), 'أُخذ الأسيتيلين يحتاج 2 O₂ لكل جزيء (والصحيح 2.5).')],
  ['كل جزيء من الغازين فيه ذرتا C، فـ $V(\\text{CO}_2) = 40.0$، والأكسجين المتبقي $84.0 - 40.0 = 44.0\\ \\text{cm}^3$.',
   'O₂ المستهلك $= 56.0 = 3.5e + 2.5a$ مع $e + a = 20.0$ (C₂H₂ + 2.5 O₂ → 2 CO₂ + H₂O).',
   f'$e = 6.0$ و$a = 14.0\\ \\text{{cm}}^3$؛ الفائض $= 44.0/56.0 = {g(44/56*100)}\\%$.'],
  order='asc'))

# ---- 228-A: CO + CH₄ + C₂H₂ (شكل) ----
FIG = '2-05-eudiometer-co-ch4-c2h2.png'
flow_png(IMGDIR + FIG, [['Start', '20.0 cm³ (CO + CH₄ + C₂H₂)', '+ 60.0 cm³ O₂'], ['After burning', 'water condensed', '43.0 cm³'], ['After KOH', '−23 cm³']], ['spark', 'KOH'], H=440)
L.append(XQ('228-A',
  ('يحلّل مختبر غاز مخلّفات مصنع يحتوي CO والميثان والأسيتيلين. يبيّن الشكل خطوات التجربة ونتائجها (الحجوم في الظروف الأصلية).',
   'A laboratory analyses a plant off-gas containing CO, methane and acetylene. The figure shows the steps and results of the experiment (volumes in the original state).'),
  ('ما التركيب الحجمي للخليط، وما النسبة المئوية لفائض الأكسجين؟', 'What is the percentage by volume composition of the mixture, and the percentage of oxygen excess?'),
  P('CO 5.0%', 'CH₄ 80.0%', 'C₂H₂ 15.0%', '50.0%'),
  [(P('CO 5.0%', 'CH₄ 80.0%', 'C₂H₂ 15.0%', '33.3%'), 'نُسب الفائض إلى الأكسجين المُدخل (60.0) بدل المستهلك (40.0).'),
   (P('CO 80.0%', 'CH₄ 5.0%', 'C₂H₂ 15.0%', '50.0%'), 'بُدّل CO وCH₄ عند حل المعادلات.'),
   (P('CO 0%', 'CH₄ 85.0%', 'C₂H₂ 15.0%', f'{g(20/(17*2 + 3*2.5)*100)}%'), 'أُهملت معادلة الأكسجين، واكتُفي بمعادلتي الحجم والكربون مع إهمال CO.')],
  [KOH + ' $V(\\text{CO}_2) = 23\\ \\text{cm}^3$، والأكسجين المتبقي $43.0 - 23 = 20.0$، فالمستهلك $40.0\\ \\text{cm}^3$.',
   'الحجم: $a + b + c = 20.0$؛ الكربون: $a + b + 2c = 23$ ⇒ $c(\\text{C}_2\\text{H}_2) = 3.0$.',
   'الأكسجين: $0.5a + 2b + 2.5\\times3.0 = 40.0$ مع $a + b = 17.0$ ⇒ $1.5a = 1.5$ ⇒ $a(\\text{CO}) = 1.0$ و$b(\\text{CH}_4) = 16.0$.',
   'الفائض $= 20.0/40.0 = 50.0\\%$.'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'مخطط ثلاث مراحل: 20.0 cm³ من خليط CO وCH₄ وC₂H₂ مع 60.0 cm³ من O₂، ثم بعد الإشعال وتكثيف الماء 43.0 cm³، ثم نقص 23 cm³ بعد التمرير في KOH'}]))

# ---- 228-B: C₂H₆ + CH₄ + C₂H₂ (جدول) ----
L.append(XQ('228-B',
  ('حُلّل 15.0 cm³ من غاز يحتوي الإيثان والميثان والأسيتيلين بمزجه مع 60.0 cm³ من الأكسجين وإشعاله. يبيّن الجدول الحجوم المقيسة في الظروف الأصلية.',
   '15.0 cm³ of a gas containing ethane, methane and acetylene was analysed by mixing with 60.0 cm³ oxygen and igniting. The table gives the volumes measured in the original state.'),
  ('ما نسبة الميثان في الخليط، وما النسبة المئوية لفائض الأكسجين؟', 'What is the percentage of methane in the mixture, and the percentage of oxygen excess?'),
  P(f'CH₄ {pc(8/15)}', f'{g(20.5/39.5*100)}%'),
  [(P(f'CH₄ {pc(8/15)}', f'{g(20.5/60*100)}%'), 'نُسب الفائض إلى الأكسجين المُدخل.'),
   (P(f'CH₄ {pc(7/15)}', f'{g(20.5/39.5*100)}%'), 'عُدّ مجموع الإيثان والأسيتيلين (7.0) حجمَ الميثان.'),
   (P(f'CH₄ {pc(9.5/15)}', f'{g(22/38*100)}%'), 'بُدّل الحجمان: عُدّ المتبقي بعد KOH (20.5) حجمَ CO₂ والنقص (22.0) أكسجينًا فائضًا.')],
  [KOH + ' $V(\\text{CO}_2) = 42.5 - 20.5 = 22.0$، والأكسجين المتبقي 20.5، فالمستهلك $39.5\\ \\text{cm}^3$.',
   'الحجم: $e + m + a = 15.0$؛ الكربون: $2e + m + 2a = 22.0$ ⇒ $e + a = 7.0$ و$m(\\text{CH}_4) = 8.0\\ \\text{cm}^3$.',
   'الأكسجين: $3.5e + 2\\times8.0 + 2.5a = 39.5$ ⇒ $e(\\text{C}_2\\text{H}_6) = 6.0$ و$a(\\text{C}_2\\text{H}_2) = 1.0$.',
   f'CH₄ $= 8.0/15.0 = {pc(8/15)}$، والفائض $= 20.5/39.5 = {g(20.5/39.5*100)}\\%$.'],
  stimulus={'headers': ['المرحلة · Stage', 'الحجم · Volume (cm³)'],
            'rows': [['الخليط · mixture', '15.0'], ['O₂ المضاف · O₂ added', '60.0'], ['بعد الإشعال وتكثيف الماء · dry gas', '42.5'], ['بعد KOH · after KOH', '20.5']]}, order='asc'))

# ---- 229-A: ألكانان متتاليان ----
L.append(XQ('229-A',
  ('في مختبر بتروكيميائي خُلط 10.0 cm³ من خليط ألكانين متتاليين في السلسلة المتجانسة مع 50.0 cm³ من الأكسجين وأُشعل. بعد تكثيف الماء كان حجم الغاز 31.5 cm³، ونقص بمقدار 27.0 cm³ عند تمريره في KOH. يبيّن الجدول بيانات أول أربعة ألكانات.',
   'In a petrochemical laboratory 10.0 cm³ of a mixture of two consecutive alkanes of the homologous series was mixed with 50.0 cm³ oxygen and ignited. After condensing the water the gas was 31.5 cm³, decreasing by 27.0 cm³ when passed through KOH. The table gives data for the first four alkanes.'),
  ('ما الغازان، وما تركيب الخليط؟', 'Which two gases are they, and what is the composition of the mixture?'),
  'C₂H₆ 30.0% · C₃H₈ 70.0%',
  [('C₂H₆ 70.0% · C₃H₈ 30.0%', 'بُدّل الغازان عند حل المعادلتين.'),
   ('C₃H₈ 30.0% · C₄H₁₀ 70.0%', 'استُعمل حجم الغاز الجاف (31.5) بدل نقص KOH (27.0) لحساب متوسط ذرات C.'),
   ('CH₄ 15.0% · C₂H₆ 85.0%', 'قُسم حجم CO₂ على 2×10.0 فحُسب متوسط ذرات الكربون 1.35 بدل 2.7.')],
  ['$V(\\text{CO}_2) = 27.0\\ \\text{cm}^3$، فمتوسط ذرات C $= 27.0/10.0 = 2.7$ ⇒ الغازان C₂H₆ وC₃H₈.',
   '$2e + 3p = 27.0$ و$e + p = 10.0$ ⇒ $p = 7.0$ و$e = 3.0\\ \\text{cm}^3$.',
   f'تحقُّق بالأكسجين: المستهلك $3.0\\times3.5 + 7.0\\times5 = 45.5$، والمتبقي $50.0 - 45.5 = 4.5 = 31.5 - 27.0$ ✓ (والفائض {g(4.5/45.5*100)}%).'],
  stimulus={'headers': ['الألكان · Alkane', 'CH₄', 'C₂H₆', 'C₃H₈', 'C₄H₁₀'],
            'rows': [['O₂ لكل جزيء · O₂ per molecule', '2', '3.5', '5', '6.5'], ['CO₂ لكل جزيء · CO₂ per molecule', '1', '2', '3', '4'], ['درجة الغليان · b.p. (°C)', '−162', '−89', '−42', '−0.5']]},
  kind='استنتاج'))

# ---- 229-B (مكيَّفة: ألكينان بفارق ذرتي كربون) ----
L.append(XQ('229-B',
  ('خُلط 25.0 cm³ من خليط ألكينين يحتوي أحدهما $n$ ذرة كربون والآخر $(n + 2)$ مع 150.0 cm³ من الأكسجين وأُشعل. بعد تكثيف الماء كان حجم الغاز 120.0 cm³، ونقص إلى النصف عند تمريره في KOH.',
   'A 25.0 cm³ mixture of two alkenes containing $n$ and $(n + 2)$ carbon atoms was mixed with 150.0 cm³ oxygen and ignited. After condensing the water the gas was 120.0 cm³, and it fell to half when passed through KOH.'),
  ('ما الألكينان وتركيب الخليط، وما فائض الأكسجين؟', 'Which alkenes are they, what is the composition, and what is the oxygen excess?'),
  P('C₂H₄ 80.0%', 'C₄H₈ 20.0%', '66.7%'),
  [(P('C₂H₄ 20.0%', 'C₄H₈ 80.0%', '66.7%'), 'بُدّل الألكينان.'),
   (P('C₂H₄ 80.0%', 'C₄H₈ 20.0%', '40.0%'), 'نُسب الفائض إلى الأكسجين المُدخل (150.0) بدل المستهلك (90.0).'),
   (P('C₃H₆ 80.0%', 'C₅H₁₀ 20.0%', '66.7%'), 'افتُرض أن أصغر ألكين يبدأ بـ $n = 3$ دون حساب متوسط ذرات الكربون.')],
  ['$V(\\text{CO}_2) = 60.0$ والأكسجين المتبقي 60.0، فالمستهلك $90.0\\ \\text{cm}^3$.',
   'متوسط ذرات C $= 60.0/25.0 = 2.4$، ولأن أصغر ألكين C₂H₄ فالغازان C₂H₄ وC₄H₈. (تحقُّق: الألكين يحتاج $1.5n$ من O₂ و$1.5\\times2.4\\times25.0 = 90.0$ ✓)',
   '$2x + 4(1 - x) = 2.4$ ⇒ $x(\\text{C}_2\\text{H}_4) = 0.80$.',
   'الفائض $= 60.0/90.0 = 66.7\\%$.'],
  kind='استنتاج'))

# ---- 230-A: بالهواء ----
need = 9*3.5 + 1*2; sup = 0.21*190
L.append(XQ('230-A',
  ('خُلط 10.0 cm³ من خليط الإيثان والميثان مع 190.0 cm³ من الهواء (21% O₂) في الظروف نفسها وأُشعل. بعد تكثيف الماء كان حجم الغاز 175.5 cm³، ونقص بمقدار 19.0 cm³ عند تمريره في KOH.',
   '10.0 cm³ of an ethane–methane mixture was mixed with 190.0 cm³ air (21% O₂) in the same state and ignited. After condensing the water the gas was 175.5 cm³, decreasing by 19.0 cm³ when passed through KOH.'),
  ('ما نسبة الإيثان في الخليط، وما النسبة المئوية لفائض الهواء؟', 'What is the percentage of ethane in the mixture, and the percentage of air excess?'),
  P('C₂H₆ 90.0%', f'{g((sup/need - 1)*100)}%'),
  [(P('C₂H₆ 10.0%', f'{g((sup/(1*3.5 + 9*2) - 1)*100)}%'), 'بُدّل الإيثان والميثان.'),
   (P('C₂H₆ 90.0%', f'{g((sup - need)/sup*100)}%'), 'نُسب الفائض إلى الهواء المُدخل بدل الهواء اللازم.'),
   (P('C₂H₆ 90.0%', f'{g((sup - need)/175.5*100)}%'), 'عُدّت نسبة الأكسجين المتبقي في الغاز الجاف فائضًا للهواء.')],
  ['$V(\\text{CO}_2) = 19.0$: $2e + m = 19.0$ و$e + m = 10.0$ ⇒ $e(\\text{C}_2\\text{H}_6) = 9.0$ و$m = 1.0\\ \\text{cm}^3$.',
   f'O₂ اللازم $= 9.0\\times3.5 + 1.0\\times2 = {g(need, 3)}$، والمُدخل $0.21\\times190.0 = {g(sup, 3)}\\ \\text{{cm}}^3$.',
   f'فائض الهواء $= {g(sup, 3)}/{g(need, 3)} - 1 = {g((sup/need - 1)*100)}\\%$. تحقُّق: $19.0 + {g(sup - need, 2)} + 150.1 = 175.5$ ✓.'],
  order='asc'))

# ---- 230-B ----
dry = 0.896*31; c = 0.123*dry; bu = c - 3; pr = 1 - bu; need = 5*pr + 6.5*bu
L.append(XQ('230-B',
  ('في سخان منزلي يُخلط غاز بروبان–بيوتان مع ثلاثين ضعف حجمه من الهواء ويُحرق. بعد تكثيف الماء والعودة إلى الظروف الأصلية كان حجم الغاز 89.6% من حجم الخليط الأصلي (الغاز + الهواء)، ونقص بنسبة 12.3% عند تمريره في KOH.',
   'In a domestic heater a propane–butane gas is mixed with 30 times its volume of air and burned. After condensing the water and returning to the original state the gas volume was 89.6% of the original mixture (gas + air), and it decreased by 12.3% when passed through KOH.'),
  ('ما التركيب الحجمي للغاز، وما النسبة المئوية لفائض الهواء؟', 'What is the percentage by volume composition of the gas, and the percentage of air excess?'),
  P(f'C₃H₈ {pc(pr)}', f'C₄H₁₀ {pc(bu)}', f'{g((6.3/need - 1)*100)}%'),
  [(P(f'C₃H₈ {pc(1 - (0.123*0.896*30 - 3))}', f'C₄H₁₀ {pc(0.123*0.896*30 - 3)}', f'{g((6.3/(5*(1 - (0.123*0.896*30 - 3)) + 6.5*(0.123*0.896*30 - 3)) - 1)*100)}%'), 'أُخذ الخليط الأصلي 30 حجمًا (الهواء وحده) بدل 31 (الغاز + الهواء).'),
   (P(f'C₃H₈ {pc(bu)}', f'C₄H₁₀ {pc(pr)}', f'{g((6.3/(5*bu + 6.5*pr) - 1)*100)}%'), 'بُدّل البروبان والبيوتان.'),
   (P(f'C₃H₈ {pc(pr)}', f'C₄H₁₀ {pc(bu)}', f'{g((6.3 - need)/6.3*100)}%'), 'نُسب الفائض إلى الهواء المُدخل بدل اللازم.')],
  [f'نأخذ 1 حجم غاز و30 هواء (المجموع 31): الغاز الجاف $0.896\\times31 = {g(dry, 4)}$، وCO₂ $= 0.123\\times{g(dry, 4)} = {g(c, 4)}$.',
   f'$3p + 4b = {g(c, 4)}$ و$p + b = 1$ ⇒ $b(\\text{{C}}_4\\text{{H}}_{{10}}) = {g(bu)}$ و$p = {g(pr)}$.',
   f'O₂ اللازم $= 5\\times{g(pr)} + 6.5\\times{g(bu)} = {g(need, 4)}$، والمُدخل $0.21\\times30 = 6.30$؛ فائض الهواء $= 6.30/{g(need, 4)} - 1 = {g((6.3/need - 1)*100)}\\%$.'],
  order='asc'))

write('../questions/2-5.json', 'مخاليط الغازات العضوية 1', L)
