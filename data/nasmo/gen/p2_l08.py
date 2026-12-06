# الجزء 2، الدرس 8: مخاليط الغازات العضوية 3 — الإضافة مع الاحتراق (245–249) بأسلوب السؤال المطوَّر
from qlib import *
from figlib import flow_png
L = []
g = sig
P = lambda *xs: ' · '.join(xs)
pc = lambda x: f'{g(x*100)}%'
IMGDIR = '../../../public/qimg/nasmo/'
ADD = 'الألكان لا يضيف شيئًا، والألكين يضيف جزيئًا واحدًا (H₂ أو Cl₂ أو HCl)، والألكاين جزيئين.'

# ---- 245-A ----
a = 3/8; b = (2 - 2*a - (1 - a))/3; m = 1 - a - b
L.append(XQ('245-A',
  ('في مختبر لتحليل غاز مخلّفات مصنع بتروكيميائي، خليط من الإيثاين والميثان والبيوتان يحتاج إشباعه إلى ثلاثة أرباع حجمه من الهيدروجين، ويعطي احتراقه حجمًا من CO₂ ضعف حجم الخليط (الحجوم في الظروف نفسها).',
   'In a laboratory analysing petrochemical off-gas, a mixture of ethyne, methane and butane needs three-quarters of its volume of hydrogen for saturation, and its combustion gives a volume of CO₂ twice that of the mixture (volumes in the same state).'),
  ('ما التركيب الحجمي للخليط؟', 'What is the percentage by volume composition of the mixture?'),
  P(f'C₂H₂ {pc(a)}', f'CH₄ {pc(m)}', f'C₄H₁₀ {pc(b)}'),
  [(P('C₂H₂ 75.0%', f'CH₄ {pc(1 - 0.75 - (2 - 1.5 - 0.25)/3)}', f'C₄H₁₀ {pc((2 - 1.5 - 0.25)/3)}'), 'أُخذ الإيثاين يضيف جزيء H₂ واحدًا.'),
   (P(f'C₂H₂ {pc(a)}', f'CH₄ {pc(b)}', f'C₄H₁₀ {pc(m)}'), 'بُدّل الميثان والبيوتان عند الحل.'),
   (P(f'C₂H₂ {pc(a)}', f'CH₄ {pc(1 - a - (2 - a - (1 - a))/3)}', f'C₄H₁₀ {pc((2 - a - (1 - a))/3)}'), 'أُخذ الإيثاين يعطي جزيء CO₂ واحدًا (وفيه ذرتا كربون).')],
  [ADD + ' فـ $2a = 0.75$ ⇒ $a(\\text{C}_2\\text{H}_2) = 0.375$.',
   'CO₂: $2a + m + 4b = 2$ ⇒ $m + 4b = 1.25$، والحجم: $m + b = 0.625$.',
   f'بالطرح: $3b = 0.625$ ⇒ $b(\\text{{C}}_4\\text{{H}}_{{10}}) = {g(b)}$ و$m(\\text{{CH}}_4) = {g(m)}$.'],
  order='shuffle'))

# ---- 245-B ----
L.append(XQ('245-B',
  ('غاز لحام يحتوي الأسيتيلين والبروبيلين. وُجد أن حجم CO₂ الناتج من احتراقه ضعف حجم الهيدروجين اللازم لإشباعه (الحجوم في الظروف نفسها).',
   'A welding gas contains acetylene and propylene. The volume of CO₂ from its combustion was found to be twice the volume of hydrogen needed to saturate it (volumes in the same state).'),
  ('ما نسبة الأسيتيلين في الغاز، وكم حجمًا من H₂ يلزم لإشباع 1.0 dm³ منه؟', 'What is the percentage of acetylene in the gas, and what volume of H₂ saturates 1.0 dm³ of it?'),
  P('C₂H₂ 33.3%', f'{g(2/3 + 2/3)} dm³'),
  [(P('C₂H₂ 66.7%', f'{g(4/3 + 1/3)} dm³'), 'بُدّل المكوّنان (حُسبت نسبة البروبيلين).'),
   (P('C₂H₂ 50.0%', '1.00 dm³'), 'أُخذ الأسيتيلين يضيف جزيء H₂ واحدًا فتساوى المكوّنان.'),
   (P('C₂H₂ 33.3%', f'{g(1/3 + 2/3)} dm³'), 'حُسب H₂ بجزيء واحد لكل جزيء (أُهمل أن C₂H₂ يضيف اثنين).')],
  ['CO₂: $2a + 3p$، وH₂: $2a + p$.',
   '$2a + 3p = 2(2a + p)$ ⇒ $p = 2a$ ⇒ $a = 1/3$ أي 33.3% وC₃H₆ 66.7%.',
   f'H₂ لـ 1.0 dm³: $2\\times0.333 + 0.667 = {g(4/3)}\\ \\text{{dm}}^3$.'],
  order='asc'))

# ---- 246 (A+B) ----
L.append(XQ('246',
  ('يقارن مختبر غازين: (أ) 10.0 cm³ من خليط الميثان والإيثان والإيثين تضيف 1.0 cm³ من الكلور، (ب) 15.0 cm³ من خليط الميثان والإيثان والإيثاين تضيف 3.0 cm³ من الهيدروجين. واحتراق 10.0 cm³ من كل منهما يعطي 14.0 cm³ من CO₂ (الحجوم في الظروف نفسها).',
   'A laboratory compares two gases: (a) 10.0 cm³ of methane–ethane–ethene adds 1.0 cm³ chlorine; (b) 15.0 cm³ of methane–ethane–ethyne adds 3.0 cm³ hydrogen. Burning 10.0 cm³ of each gives 14.0 cm³ CO₂ (volumes in the same state).'),
  ('ما نسبة الميثان في كل خليط، وما نسبة المركّب غير المشبع؟', 'What is the percentage of methane in each mixture, and of the unsaturated compound?'),
  P('(أ) CH₄ 60.0% · C₂H₄ 10.0%', '(ب) CH₄ 60.0% · C₂H₂ 10.0%'),
  [(P('(أ) CH₄ 60.0% · C₂H₄ 10.0%', '(ب) CH₄ 60.0% · C₂H₂ 20.0%'), 'في (ب) أُخذ الإيثاين يضيف جزيء H₂ واحدًا (والصحيح اثنان).'),
   (P('(أ) CH₄ 30.0% · C₂H₄ 10.0%', '(ب) CH₄ 30.0% · C₂H₂ 10.0%'), 'بُدّل الميثان والإيثان عند الحل.'),
   (P('(أ) CH₄ 60.0% · C₂H₄ 10.0%', '(ب) CH₄ 60.0% · C₂H₂ 15.0%'), 'في (ب) عُدّ حجم H₂ (3.0) لـ 10.0 cm³ بدل 15.0 cm³.')],
  [ADD,
   '(أ) C₂H₄ $= 1.0$ في 10.0؛ $m + 2e + 2\\times1.0 = 14.0$ و$m + e = 9.0$ ⇒ $e(\\text{C}_2\\text{H}_6) = 3.0$ و$m = 6.0$.',
   '(ب) C₂H₂ $= 3.0/2 = 1.5$ في 15.0، أي 1.0 في 10.0؛ ثم بالطريقة نفسها $e = 3.0$ و$m = 6.0$.',
   'الخليطان لهما التركيب نفسه: CH₄ 60.0%، C₂H₆ 30.0%، والمركّب غير المشبع 10.0%.'],
  kind='استنتاج'))

# ---- 247-A ----
L.append(XQ('247-A',
  ('في مصنع لـ PVC يُحلَّل غاز فيه الميثان والإيثين والبروبين: 50.0 cm³ منه تضيف 40.0 cm³ من كلوريد الهيدروجين، واحتراق 20.0 cm³ منه يعطي 43.0 cm³ من CO₂ (الحجوم في الظروف نفسها).',
   'In a PVC plant a gas of methane, ethene and propene is analysed: 50.0 cm³ of it adds 40.0 cm³ hydrogen chloride, and burning 20.0 cm³ gives 43.0 cm³ CO₂ (volumes in the same state).'),
  ('ما التركيب الحجمي للغاز؟', 'What is the percentage by volume composition of the gas?'),
  P('CH₄ 20.0%', 'C₂H₄ 45.0%', 'C₃H₆ 35.0%'),
  [(P('CH₄ 20.0%', 'C₂H₄ 35.0%', 'C₃H₆ 45.0%'), 'بُدّل الإيثين والبروبين.'),
   (P('CH₄ 80.0%', 'C₂H₄ 5.0%', 'C₃H₆ 15.0%'), 'عُدّت نسبة HCl المضاف (80%) نسبةَ الميثان بدل الألكينات.'),
   (P('CH₄ 20.0%', 'C₂H₄ 26.7%', 'C₃H₆ 53.3%'), 'استُعملت الحجوم كما هي (40.0 من 50.0 و43.0 من 20.0) دون توحيد الأساس، فحُسب CO₂ لـ 50 cm³ خطأً.')],
  [ADD + ' فالألكينات $40.0/50.0 = 80\\%$، أي 16.0 في 20.0 cm³، والميثان 4.0.',
   'CO₂: $4.0 + 2e + 3p = 43.0$ ⇒ $2e + 3p = 39.0$ مع $e + p = 16.0$.',
   '$p(\\text{C}_3\\text{H}_6) = 7.0$ و$e(\\text{C}_2\\text{H}_4) = 9.0$ ⇒ CH₄ 20.0%، C₂H₄ 45.0%، C₃H₆ 35.0%.'],
  order='shuffle'))

# ---- 247-B ----
L.append(XQ('247-B',
  ('20.00 cm³ من خليط الميثان والإيثين والبروبين تضيف 14.00 cm³ من الكلور، والاحتراق التام لـ 10.0 cm³ منه يحتاج 30.75 cm³ من الأكسجين (الحجوم في الظروف نفسها).',
   '20.00 cm³ of a methane–ethene–propene mixture adds 14.00 cm³ chlorine, and complete combustion of 10.0 cm³ of it needs 30.75 cm³ oxygen (volumes in the same state).'),
  ('ما التركيب الحجمي للخليط؟', 'What is the percentage by volume composition of the mixture?'),
  P('CH₄ 30.0%', 'C₂H₄ 45.0%', 'C₃H₆ 25.0%'),
  [(P('CH₄ 30.0%', 'C₂H₄ 25.0%', 'C₃H₆ 45.0%'), 'بُدّل الإيثين والبروبين.'),
   (P('CH₄ 30.0%', 'C₂H₄ 5.0%', 'C₃H₆ 65.0%'), 'أُهمل أكسجين احتراق الميثان (2 O₂ لكل جزيء)، فنُسب الأكسجين كله إلى الألكينات.'),
   (P('CH₄ 70.0%', 'C₂H₄ 15.0%', 'C₃H₆ 15.0%'), 'عُدّت نسبة الكلور (70%) نسبةَ الميثان.')],
  [ADD + ' فالألكينات $14.00/20.00 = 70\\%$: في 10.0 cm³، $e + p = 7.0$ والميثان 3.0.',
   'O₂: $3.0\\times2 + 3e + 4.5p = 30.75$ ⇒ $3e + 4.5p = 24.75$ (C₂H₄ + 3 O₂، C₃H₆ + 4.5 O₂).',
   '$21.0 + 1.5p = 24.75$ ⇒ $p = 2.5$ و$e = 4.5$ ⇒ CH₄ 30.0%، C₂H₄ 45.0%، C₃H₆ 25.0%.'],
  order='shuffle'))

# ---- 248-A (جدول) ----
L.append(XQ('248-A',
  ('في مختبر جامعي حلّل الطلاب غازًا يحتوي الميثان والأسيتيلين والبروبين، وسجّلوا النتائج في الجدول (الحجوم في الظروف نفسها). سجّل أحدهم أيضًا درجة حرارة الغرفة 23 °C.',
   'In a university laboratory students analysed a gas containing methane, acetylene and propene and recorded the results in the table (volumes in the same state). One also recorded the room temperature as 23 °C.'),
  ('ما التركيب الحجمي للغاز؟', 'What is the percentage by volume composition of the gas?'),
  P('CH₄ 50.0%', 'C₂H₂ 20.0%', 'C₃H₆ 30.0%'),
  [(P('CH₄ 50.0%', 'C₂H₂ 30.0%', 'C₃H₆ 20.0%'), 'بُدّل الأسيتيلين والبروبين.'),
   (P('CH₄ 30.0%', 'C₂H₂ 70.0%', 'C₃H₆ 0%'), 'أُخذ الأسيتيلين يضيف H₂ واحدًا وأُهملت معادلة CO₂.'),
   (P('CH₄ 30.0%', 'C₂H₂ 35.0%', 'C₃H₆ 35.0%'), 'عُدّ حجم H₂ (7.0) حجم المركّبات غير المشبعة كلها، فالميثان 3.0.')],
  [ADD + ' درجة الحرارة لا تلزم (الحجوم كلها في الظروف نفسها).',
   'H₂: $2a + p = 7.0$؛ CO₂: $m + 2a + 3p = 18.0$؛ الحجم: $m + a + p = 10.0$.',
   'بطرح معادلة الحجم من CO₂: $a + 2p = 8.0$، ومع $2a + p = 7.0$ ⇒ $a = 2.0$ و$p = 3.0$ و$m = 5.0$.'],
  stimulus={'headers': ['التجربة · Test', 'حجم العينة · Sample', 'النتيجة · Result'],
            'rows': [['الإشباع بـ H₂ · saturation with H₂', '10.0 cm³', 'H₂ 7.0 cm³'], ['الاحتراق التام · complete combustion', '10.0 cm³', 'CO₂ 18.0 cm³']]}))

# ---- 248-B ----
p = 21.5 - 20; a = (5.5/1.5 - p)/2; e = 10 - a - p
L.append(XQ('248-B',
  ('15.0 cm³ من خليط الإيثان والأسيتيلين والبروبين تضيف 5.5 cm³ من الهيدروجين، والاحتراق التام لـ 10.0 cm³ منه يعطي 21.5 cm³ من CO₂ (الحجوم في الظروف نفسها).',
   '15.0 cm³ of an ethane–acetylene–propene mixture adds 5.5 cm³ hydrogen, and complete combustion of 10.0 cm³ of it gives 21.5 cm³ CO₂ (volumes in the same state).'),
  ('ما التركيب الحجمي للخليط؟', 'What is the percentage by volume composition of the mixture?'),
  P(f'C₂H₆ {pc(e/10)}', f'C₂H₂ {pc(a/10)}', f'C₃H₆ {pc(p/10)}'),
  [(P(f'C₂H₆ {pc((10 - (5.5/1.5 - p) - p)/10)}', f'C₂H₂ {pc((5.5/1.5 - p)/10)}', f'C₃H₆ {pc(p/10)}'), 'أُخذ الأسيتيلين يضيف H₂ واحدًا.'),
   (P(f'C₂H₆ {pc((10 - (5.5 - p)/2 - p)/10)}', f'C₂H₂ {pc((5.5 - p)/2/10)}', f'C₃H₆ {pc(p/10)}'), 'استُعمل حجم H₂ (5.5) لـ 10.0 cm³ دون تحويله من أساس 15.0 cm³.'),
   (P(f'C₂H₆ {pc(e/10)}', f'C₂H₂ {pc(p/10)}', f'C₃H₆ {pc(a/10)}'), 'بُدّل الأسيتيلين والبروبين.')],
  [ADD + f' H₂ لكل 10.0 cm³: $5.5\\times10.0/15.0 = {g(5.5/1.5)}$ ⇒ $2a + p = {g(5.5/1.5)}$.',
   'CO₂: $2e + 2a + 3p = 21.5$، و$2(e + a + p) = 20.0$ ⇒ $p(\\text{C}_3\\text{H}_6) = 1.5$.',
   f'$a = ({g(5.5/1.5)} - 1.5)/2 = {g(a)}$ و$e = {g(e)}$ (في 10.0 cm³).'],
  order='asc'))

# ---- 249-A (شكل) ----
FIG = '2-08-eudiometer-c2h6-c2h4-ch4.png'
flow_png(IMGDIR + FIG, [['Start', '10.0 cm³ (C₂H₆ + C₂H₄ + CH₄)', '+ 50.0 cm³ O₂'], ['After burning', 'water condensed', '37.0 cm³'], ['After KOH', '20.0 cm³']], ['spark', 'KOH'], H=440)
L.append(XQ('249-A',
  ('في مختبر تحليل الغاز الطبيعي أُجريت تجربة الاحتراق المبيّنة في الشكل على خليط من الإيثان والإيثين والميثان (الحجوم في الظروف الأصلية).',
   'In a natural-gas laboratory the combustion experiment shown in the figure was run on a mixture of ethane, ethene and methane (volumes in the original state).'),
  ('ما التركيب الحجمي للخليط؟', 'What is the percentage by volume composition of the mixture?'),
  P('C₂H₆ 60.0%', 'C₂H₄ 10.0%', 'CH₄ 30.0%'),
  [(P('C₂H₆ 10.0%', 'C₂H₄ 60.0%', 'CH₄ 30.0%'), 'بُدّل الإيثان والإيثين.'),
   (P('C₂H₆ 30.0%', 'C₂H₄ 0%', 'CH₄ 70.0%'), 'عُدّ المتبقي بعد KOH (20.0) حجم CO₂ بدل النقص (17.0).'),
   (P('C₂H₆ 60.0%', 'C₂H₄ 10.0%', 'CH₄ 30.0%', 'O₂ المستهلك 50.0 cm³'), 'الأكسجين لم يُستهلك كله: بقي منه 20.0 cm³.')],
  ['KOH يمتص CO₂: $V(\\text{CO}_2) = 37.0 - 20.0 = 17.0$، والأكسجين المتبقي 20.0، فالمستهلك 30.0 cm³.',
   'الحجم: $e + n + m = 10.0$؛ الكربون: $2e + 2n + m = 17.0$ ⇒ $e + n = 7.0$ و$m(\\text{CH}_4) = 3.0$.',
   'O₂: $3.5e + 3n + 2\\times3.0 = 30.0$ ⇒ $3.5e + 3(7.0 - e) = 24.0$ ⇒ $e = 6.0$ و$n = 1.0$.'],
  images=[{'src': f'qimg/nasmo/{FIG}', 'alt': 'مخطط ثلاث مراحل: 10.0 cm³ من خليط C₂H₆ وC₂H₄ وCH₄ مع 50.0 cm³ من O₂، ثم بعد الإشعال وتكثيف الماء 37.0 cm³، ثم بعد التمرير في KOH يبقى 20.0 cm³'}],
  order='shuffle'))

# ---- 249-B ----
L.append(XQ('249-B',
  ('خُلط 20 cm³ من خليط الإيثاين والإيثين والميثان مع 90 cm³ من الأكسجين وأُشعل. بعد تكثيف الماء كان حجم الغاز 74 cm³، ونقص بمقدار 35 cm³ عند تمريره في KOH (الحجوم في الظروف الأصلية).',
   '20 cm³ of an ethyne–ethene–methane mixture was mixed with 90 cm³ oxygen and ignited. After condensing the water the gas was 74 cm³, decreasing by 35 cm³ when passed through KOH (volumes in the original state).'),
  ('ما التركيب الحجمي للخليط، وما فائض الأكسجين؟', 'What is the percentage by volume composition of the mixture, and the oxygen excess?'),
  P('C₂H₂ 40%', 'C₂H₄ 35%', 'CH₄ 25%', f'{g(39/51*100, 2)}%'),
  [(P('C₂H₂ 35%', 'C₂H₄ 40%', 'CH₄ 25%', f'{g(39/51*100, 2)}%'), 'بُدّل الإيثاين والإيثين.'),
   (P('C₂H₂ 40%', 'C₂H₄ 35%', 'CH₄ 25%', f'{g(39/90*100, 2)}%'), 'نُسب الفائض إلى الأكسجين المُدخل بدل المستهلك.'),
   (P('C₂H₂ 40%', 'C₂H₄ 35%', 'CH₄ 25%', f'{g(39/74*100, 2)}%'), 'عُدّت نسبة الأكسجين في الغاز الجاف فائضًا.')],
  ['$V(\\text{CO}_2) = 35$، والأكسجين المتبقي $74 - 35 = 39$، فالمستهلك $51\\ \\text{cm}^3$.',
   'الحجم: $y + n + m = 20$؛ الكربون: $2y + 2n + m = 35$ ⇒ $y + n = 15$ و$m(\\text{CH}_4) = 5$.',
   'O₂: $2.5y + 3n + 2\\times5 = 51$ ⇒ $2.5y + 3(15 - y) = 41$ ⇒ $y(\\text{C}_2\\text{H}_2) = 8$ و$n = 7$.',
   f'الفائض $= 39/51 = {g(39/51*100, 2)}\\%$.'],
  order='shuffle'))

write('../questions/2-8.json', 'مخاليط الغازات العضوية 3', L)
