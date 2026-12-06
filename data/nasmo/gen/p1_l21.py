# الجزء 1، الدرس 21: النقاوة والمردود — السؤال النموذجي الذي أرسله مالك المشروع (سبيكة ألومنيوم–نحاس)
from qlib import *
V, d, wAl, m_act = 0.691, 2.85, 0.937, 0.186
m_alloy = V*d; m_Al = wAl*m_alloy; n_Al = m_Al/27; n_H2 = 1.5*n_Al; m_th = n_H2*2; y = m_act/m_th*100
q = Q('في إطار توجه المملكة العربية السعودية نحو رفع كفاءة العمليات الصناعية، أُجري فحص مخبري دقيق لسبيكة من الألومنيوم–النحاس تُستخدم في تصنيع هياكل الطائرات. تتكون كتلة السبيكة من 93.7% ألومنيوم (Al) و6.3% نحاس (Cu)، وتبلغ كثافتها 2.85 g/cm³. استخدم مهندس الجودة قطعة من هذه السبيكة حجمها 0.691 cm³، وأُدخلت في تفاعل مع كمية فائضة من حمض الهيدروكلوريك (HCl) داخل الجهاز الموضح بالشكل أدناه. بافتراض أن الألومنيوم وحده يتفاعل تفاعلًا كاملًا لإنتاج غاز الهيدروجين (H₂)، بينما يبقى النحاس خاملًا ولا يشارك في التفاعل، أظهرت النتائج العملية أن كتلة غاز الهيدروجين التي جُمعت فعليًا بلغت 0.186 g. ما المردود المئوي لهذا التفاعل؟',
  'As part of the Kingdom of Saudi Arabia’s efforts to improve the efficiency of industrial processes, a careful laboratory test was carried out on an aluminum–copper alloy used in the manufacture of aircraft structures. The alloy contains 93.7% aluminum (Al) and 6.3% copper (Cu) by mass, and its density is 2.85 g/cm³. A quality engineer used a piece of the alloy with a volume of 0.691 cm³, which was reacted with an excess amount of hydrochloric acid (HCl) in the apparatus shown below. If only aluminum reacts completely to produce hydrogen gas (H₂), while copper remains unreactive, the experimental results showed that the actual mass of hydrogen gas collected was 0.186 g. What is the percent yield of this reaction?',
  '91 %', [('80 %', 'لا ينتج عن الحساب الصحيح؛ تحقّق من نسبة المولات بين Al وH₂ في المعادلة الموزونة (2 : 3).'),
           ('84 %', 'قريب مما ينتج (≈ 85%) إذا عوملت كتلة السبيكة كلها كأنها ألومنيوم وأُهمل أن النحاس 6.3% لا يتفاعل.'),
           ('95 %', 'أكبر من الناتج الصحيح؛ تحقّق من حساب الكتلة النظرية للهيدروجين (0.205 g).')],
  f'المعادلة الموزونة: 2Al + 6HCl → 2AlCl₃ + 3H₂. كتلة السبيكة $= \\rho V = 2.85\\times0.691 = {sig(m_alloy, 3)}\\ \\text{{g}}$، وكتلة الألومنيوم $= 0.937\\times{sig(m_alloy, 3)} = {sig(m_Al, 3)}\\ \\text{{g}}$، '
  f'فـ $n(\\text{{Al}}) = {sig(m_Al, 3)}/27 = {sig(n_Al, 3)}\\ \\text{{mol}}$. من المعادلة $n(\\text{{H}}_2) = \\tfrac{{3}}{{2}}n(\\text{{Al}}) = {sig(n_H2, 3)}\\ \\text{{mol}}$، والكتلة النظرية $= {sig(n_H2, 3)}\\times2 = {sig(m_th, 3)}\\ \\text{{g}}$. '
  f'المردود المئوي $= \\dfrac{{\\text{{الفعلي}}}}{{\\text{{النظري}}}}\\times100 = \\dfrac{{0.186}}{{{sig(m_th, 3)}}}\\times100 \\approx {round(y)}\\%$.',
  level='تحليل', diff='صعب', ref='سؤال نموذجي (مالك المشروع)',
  images=[{'src': 'qimg/nasmo/al-hcl-h2-collection.jpg', 'alt': 'جهاز جمع غاز الهيدروجين: حمض HCl يُصب على الألومنيوم في دورق، والغاز يُجمع بإزاحة الماء في مخبار مقلوب'}])
q['source_ref'] = 'سؤال نموذجي من مالك المشروع (صياغة نسمو)'
write('../questions/1-21.json', 'النقاوة والمردود', [q], source='سؤال نموذجي من مالك المشروع')
print(round(y, 1))
