# سؤال مطوَّر نموذجي (السمات الثماني) يُلحق بآخر الدرس 1-17
from qlib import *
from figlib import curve_png
import json
KNO3 = [(0, 13.3), (20, 31.6), (40, 63.9), (60, 110), (80, 169), (100, 246)]
NACL = [(0, 35.7), (20, 36.0), (40, 36.6), (60, 37.3), (80, 38.4), (100, 39.8)]
curve_png('../../../public/qimg/nasmo/1-17-solubility-kno3-nacl.png', [('KNO₃', KNO3, '#c0392b', True), ('NaCl', NACL, '#1f6fb2')],
          (0, 100), (0, 260), 10, 20, 'Temperature (°C)', 'Solubility (g / 100 g H₂O)')
pure = 150.0*0.960; w = pure/1.69; left = 0.316*w; cr = pure - left
def opt(m, r): return f'{m} g · {r}%'
q = XQ('تطوير على المسألة 119 (سؤال مطوَّر)',
  ('في مختبر لتنقية المواد الكيميائية في أحد مصانع الأسمدة، أراد فني تنقية عينة خام من نترات البوتاسيوم KNO₃ بإعادة التبلور. أذاب العينة في أقل كتلة من الماء تكفي لإذابتها كلها عند 80 °C، ثم برّد المحلول إلى 20 °C ورشّح البلورات. يبيّن الجدول سجل التجربة، ويبيّن الشكل منحنيات الذائبية. بافتراض أن الشوائب تبقى ذائبة كلها، وإهمال تبخر الماء:',
   'In a chemical purification lab of a fertilizer plant, a technician wanted to purify a crude sample of potassium nitrate (KNO₃) by recrystallization. The technician dissolved the sample in the minimum mass of water that dissolves it completely at 80 °C, then cooled the solution to 20 °C and filtered the crystals. The table shows the experiment record and the figure shows the solubility curves. Assuming all impurities stay dissolved and neglecting evaporation:'),
  ('ما كتلة KNO₃ النقي المتبلور، وما النسبة المئوية لاسترجاعه؟', 'What mass of pure KNO₃ crystallizes, and what is its percent recovery?'),
  opt(g := sig(cr), sig(cr/pure*100)),
  [(opt(sig(150/1.69*1.69 - 0.316*150/1.69), sig((150 - 0.316*150/1.69)/150*100)), 'أُهملت النقاوة: حُسب الماء والبلورات من 150.0 g كاملة.'),
   (opt(sig(pure - 0.639*w), sig((pure - 0.639*w)/pure*100)), 'قُرئت ذائبية KNO₃ عند 40 °C (63.9 g) بدل 20 °C.'),
   (opt(g, sig(cr/150*100)), 'نُسب الاسترجاع إلى كتلة العينة الخام لا إلى KNO₃ النقي فيها.')],
  [f'KNO₃ النقي $= 0.960\\times150.0 = {sig(pure, 4)}\\ \\text{{g}}$ (كثافة المحلول في الجدول معلومة زائدة لا تلزم).',
   f'من المنحنى: ذائبية KNO₃ عند 80 °C هي 169 g لكل 100 g ماء، فأقل ماء $= {sig(pure, 4)}/1.69 = {sig(w)}\\ \\text{{g}}$.',
   f'عند 20 °C الذائبية 31.6 g، فيبقى ذائبًا $0.316\\times{sig(w)} = {sig(left)}\\ \\text{{g}}$.',
   f'المتبلور $= {sig(pure, 4)} - {sig(left)} = {sig(cr)}\\ \\text{{g}}$، والاسترجاع $= {sig(cr)}/{sig(pure, 4)}\\times100 = {sig(cr/pure*100)}\\%$ (ولا يتعلق بكتلة الماء: $137.4/169 = 81.3\\%$).'],
  order='asc', kind='تحليل بيانات',
  images=[{'src': 'qimg/nasmo/1-17-solubility-kno3-nacl.png', 'alt': 'منحنيا الذائبية (g لكل 100 g ماء) مقابل درجة الحرارة من 0 إلى 100 °C: نترات البوتاسيوم يرتفع بشدة من 13.3 عند 0 °C إلى 31.6 عند 20 °C و169 عند 80 °C و246 عند 100 °C، وكلوريد الصوديوم شبه ثابت حول 36–40'}],
  stimulus={'headers': ['البيان · Item', 'القيمة · Value'], 'rows': [['كتلة العينة الخام · Crude sample mass', '150.0 g'], ['نقاوة العينة · Purity', '96.0%'], ['درجة الإذابة · Dissolving temperature', '80 °C'], ['درجة التبريد · Cooling temperature', '20 °C'], ['كثافة المحلول عند 80 °C · Solution density at 80 °C', '1.52 g/cm³']]})
p = '../questions/1-17.json'; d = json.load(open(p, encoding='utf8'))
d['questions'] = [x for x in d['questions'] if 'سؤال مطوَّر' not in x.get('source_ref', '')] + [q]
json.dump(d, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(q['options'], q['correct_index']); print(q['explanation'])
