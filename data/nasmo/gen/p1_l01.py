# الجزء 1، الدرس 1: كمية المادة (المول) — المسائل 1–14 من المرجع
from qlib import *
H, C, N, O, S, Cl = M['H'], M['C'], M['N'], M['O'], M['S'], M['Cl']
CH4, HCl, H2SO4, CO2, SO2, SO3, H2O, NH3 = C + 4*H, H + Cl, 2*H + S + 4*O, C + 2*O, S + 2*O, S + 3*O, 2*H + O, N + 3*H
qs = []
def latex(x, n=3):
    s = sci(x, n)
    if '×10' in s:
        m, e = s.split('×10'); e = e.translate(str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-'))
        return f'{m}\\times10^{{{e}}}'
    return s

R = lambda n: f'المسألة {n}'

# ---- 1: الكتلة المولية
for sub, ar, en, val, wrongs, how in [
  ('A', 'الميثان CH₄', 'methane (CH₄)', CH4, [(C + H, 'جُمعت كتلة ذرة هيدروجين واحدة بدل أربع (C + H).'), (C*4 + H, 'ضُرب العدد 4 في كتلة الكربون بدل الهيدروجين.'), (2*CH4, 'ضوعفت الكتلة المولية دون سبب.')], '$M(\\text{CH}_4) = 12 + 4\\times1 = 16\\ \\text{g/mol}$'),
  ('B', 'كلوريد الهيدروجين HCl', 'hydrogen chloride (HCl)', HCl, [(2*H + 2*Cl, 'حُسبت الكتلة لجزيء Cl₂ وH₂ معًا لا لـ HCl.'), (Cl, 'أُهملت كتلة الهيدروجين.'), (H + 35, 'استُعملت 35 للكلور بدل 35.5 (الكتلة الذرية المتوسطة للكلور 35.5).')], '$M(\\text{HCl}) = 1 + 35.5 = 36.5\\ \\text{g/mol}$'),
  ('C', 'حمض الكبريتيك H₂SO₄', 'sulfuric acid (H₂SO₄)', H2SO4, [(H + S + 4*O, 'حُسبت ذرة هيدروجين واحدة بدل ذرتين.'), (2*H + S + O, 'حُسبت ذرة أكسجين واحدة بدل أربع.'), (2*H + S + 3*O, 'حُسبت ثلاث ذرات أكسجين بدل أربع.')], '$M(\\text{H}_2\\text{SO}_4) = 2\\times1 + 32 + 4\\times16 = 98\\ \\text{g/mol}$')]:
  qs.append(Q(f'ما الكتلة المولية لـ {ar}؟', f'What is the molar mass of {en}?', f'{sig(val, 3) if val % 1 else int(val)} g/mol',
    [(f'{w:g} g/mol', note) for w, note in wrongs],
    f'الكتلة المولية لمركب = مجموع الكتل المولية لذراته مضروبة في أعدادها في الصيغة: {how}.', level='تذكر' if sub == 'A' else 'تطبيق', diff='سهل', ref=f'1.1-{sub}'))

# ---- 2: الكتلة من كمية المادة
def mass_q(sub, n_txt, n, unit_in, ar_sp, en_sp, Mx, out_unit, factor_note):
    m = n * Mx
    return Q(f'ما كتلة {n_txt} من {ar_sp}؟', f'What is the mass of {n_txt} {en_sp}?', u(m, out_unit),
      [(u(n / Mx, out_unit), 'قُسمت كمية المادة على الكتلة المولية بدل الضرب ($m = n\\times M$).'),
       (u(m * 1000, out_unit), 'خطأ في تحويل البادئة (' + factor_note + ').'),
       (u(Mx, out_unit), 'كُتبت الكتلة المولية نفسها، وهي كتلة 1 mol فقط.')],
      f'$m = n\\times M = {n:g}\\ \\text{{{unit_in}}}\\times {Mx:g}\\ \\text{{g/mol}} = {sig(m, 3)}\\ \\text{{{out_unit}}}$. البادئة تنتقل من كمية المادة إلى الكتلة: mol ← g، وmmol ← mg، وkmol ← kg.', ref=f'1.2-{sub}', diff='سهل')
qs.append(mass_q('A', '0.25 mol', 0.25, 'mol', 'جزيئات الميثان CH₄', 'methane molecules (CH₄)', CH4, 'g', 'الناتج بالجرام لا بالمليجرام'))
qs.append(mass_q('B', '4.5 mol', 4.5, 'mol', 'جزيئات كلوريد الهيدروجين HCl', 'hydrogen chloride molecules (HCl)', HCl, 'g', 'الناتج بالجرام'))
qs.append(mass_q('C', '1.5 mmol', 1.5, 'mmol', 'جزيئات حمض الكبريتيك H₂SO₄', 'sulfuric acid molecules (H₂SO₄)', H2SO4, 'mg', 'mmol × g/mol = mg'))
qs.append(mass_q('D', '3.2 kmol', 3.2, 'kmol', 'أيونات الكلوريد Cl⁻', 'chloride ions (Cl⁻)', Cl, 'kg', 'kmol × g/mol = kg'))

# ---- 3: كمية المادة من الكتلة
def n_q(sub, ar, en, m, m_unit, Mx, n_unit, extra=''):
    n = m / Mx
    return Q(f'ما كمية المادة (عدد المولات) في {ar}؟', f'What is the amount of substance {en}?', u(n, n_unit),
      [(u(m * Mx, n_unit), 'ضُربت الكتلة في الكتلة المولية بدل القسمة ($n = m/M$).'),
       (u(n * 1000, n_unit), 'لم تُحوَّل البادئة تحويلًا صحيحًا بين وحدة الكتلة ووحدة كمية المادة.'),
       (u(n / 1000, n_unit), 'قُسم الناتج على 1000 مرة إضافية عند تحويل الوحدة.')],
      f'نقسم الكتلة على الكتلة المولية: $n = \\dfrac{{m}}{{M}} = \\dfrac{{{m:g}\\ \\text{{{m_unit}}}}}{{{Mx:g}\\ \\text{{g/mol}}}} = {sig(n, 3)}\\ \\text{{{n_unit}}}$.{extra}', ref=f'1.3-{sub}', diff='سهل')
qs.append(n_q('A', 'جزيئات حمض الكبريتيك الموجودة في 1.00 kg منه', 'of sulfuric acid molecules in 1.00 kg sulfuric acid', 1000, 'g', H2SO4, 'mol', ' (حُوّلت 1.00 kg إلى 1000 g أولًا.)'))
qs.append(n_q('B', 'ذرات الكربون الموجودة في 500 g كربون', 'of atoms in 500 g carbon', 500, 'g', C, 'mol'))
qs.append(n_q('C', 'جزيئات الميثان الموجودة في 500 g ميثان', 'of molecules in 500 g methane', 500, 'g', CH4, 'mol'))
qs.append(n_q('D', '48 mg من أيونات الكالسيوم Ca²⁺', 'of 48 mg calcium ions (Ca²⁺)', 48, 'mg', M['Ca'], 'mmol', ' كتلة الأيون تساوي عمليًا كتلة الذرة لأن كتلة الإلكترونين مهملة.'))

# ---- 4 و5: عدد الجسيمات وكمية المادة
def N_q2(sub, ar, en, n_mol, shown_n, ref):
    N = n_mol * NA
    return Q(f'كم {ar}؟', f'How many {en}?', sci(N),
      [(sci(N / 1000), 'لم تُحوَّل البادئة إلى mol قبل الضرب في عدد أفوجادرو.' if shown_n != n_mol else 'قُسم الناتج على 1000 دون سبب.'),
       (sci(N * 1000), 'حُوّلت البادئة في الاتجاه المعاكس.' if shown_n != n_mol else 'ضُرب الناتج في 1000 دون سبب.'),
       (sci(n_mol / NA), 'قُسمت كمية المادة على عدد أفوجادرو بدل الضرب ($N = n\\times N_A$).')],
      f'نحوّل إلى mol إن لزم ثم نضرب في عدد أفوجادرو: $N = n\\times N_A = {sig(n_mol, 4)}\\ \\text{{mol}}\\times 6\\times10^{{23}}\\ \\text{{mol}}^{{-1}} = {latex(N)}$.', ref=ref, diff='سهل')



qs.append(N_q2('A', 'جزيئًا في 0.25 mol ميثان', 'molecules does 0.25 mol methane contain', 0.25, 0.25, '1.4-A'))
qs.append(N_q2('B', 'ذرة في 1.5 mmol كبريت', 'atoms does 1.5 mmol sulfur contain', 1.5e-3, 1.5, '1.4-B'))
qs.append(N_q2('C', 'جزيئًا في 3.5 kmol حمض كبريتيك', 'molecules does 3.5 kmol sulfuric acid contain', 3.5e3, 3.5, '1.4-C'))

def n_from_N(sub, Ntxt, N, ar, en, unit='mol'):
    n = N / NA
    return Q(f'ما كمية المادة في {Ntxt} {ar}؟', f'What is the amount of substance of {Ntxt} {en}?', u(n, 'mol'),
      [(sci(N * NA) + ' mol', 'ضُرب عدد الجسيمات في عدد أفوجادرو بدل القسمة عليه ($n = N/N_A$).'),
       (u(n * 1000, 'mol'), 'خطأ في القوة العشرية عند القسمة (طُرح الأسّان خطأً).'),
       (u(n / 10, 'mol'), 'خطأ في القوة العشرية عند القسمة.')],
      f'نقسم عدد الجسيمات على عدد أفوجادرو: $n = \\dfrac{{N}}{{N_A}} = \\dfrac{{{latex(N, 2)}}}{{6\\times10^{{23}}\\ \\text{{mol}}^{{-1}}}} = {sig(n, 3)}\\ \\text{{mol}}$' + (f' (أي {sig(n / 1000, 3)} kmol).' if n >= 1000 else '.'), ref=f'1.5-{sub}', diff='سهل')
qs.append(n_from_N('A', '3×10²³', 3e23, 'جزيء ميثان', 'methane molecules'))
qs.append(n_from_N('B', '4×10²³', 4e23, 'ذرة كربون', 'carbon atoms'))
qs.append(n_from_N('C', '8.2×10²⁶', 8.2e26, 'جزيء حمض كبريتيك', 'sulfuric acid molecules'))

# ---- 6: عدد الجسيمات من الكتلة
def N_from_m(sub, ar, en, m, m_unit, Mx, to_g):
    n = m * to_g / Mx; N = n * NA
    return Q(f'كم {ar}؟', f'How many {en}?', sci(N),
      [(sci(m / Mx * NA), 'لم تُحوَّل الكتلة إلى جرام قبل القسمة على الكتلة المولية.') if to_g != 1 else (sci(m * Mx * NA), 'ضُربت الكتلة في الكتلة المولية بدل القسمة.'),
       (sci(n), 'توقف الحل عند كمية المادة (mol) ولم يُضرب في عدد أفوجادرو.'),
       (sci(m * to_g * NA), 'ضُربت الكتلة مباشرة في عدد أفوجادرو دون حساب كمية المادة.')],
      f'نحسب كمية المادة ثم عدد الجسيمات: $n = \\dfrac{{m}}{{M}} = \\dfrac{{{sig(m * to_g, 3)}\\ \\text{{g}}}}{{{Mx:g}\\ \\text{{g/mol}}}} = {sig(n, 3)}\\ \\text{{mol}}$، ثم $N = n\\times N_A = {latex(N)}$.', ref=f'1.6-{sub}')
qs.append(N_from_m('A', 'جزيئًا في 6.0 g ميثان', 'molecules does 6.0 g methane contain', 6.0, 'g', CH4, 1))
qs.append(N_from_m('B', 'ذرة في 6.0 g كربون', 'atoms does 6.0 g carbon contain', 6.0, 'g', C, 1))
qs.append(N_from_m('C', 'جزيئًا في 15.5 mg حمض كبريتيك', 'molecules does 15.5 mg sulfuric acid contain', 15.5, 'mg', H2SO4, 1e-3))

# ---- 7: الكتلة من عدد الجسيمات
def m_from_N(sub, Ntxt, N, ar, en, Mx, ans, ans_unit, scale):
    n = N / NA; m = n * Mx
    return Q(f'ما كتلة {Ntxt} {ar}؟', f'What is the mass of {Ntxt} {en}?', u(m * scale, ans_unit),
      [(u(m * scale * 1000, ans_unit), 'خطأ في تحويل الوحدة (الفرق 1000 مرة).'),
       (u(n * scale if n * scale > 0 else n, ans_unit), 'توقف الحل عند كمية المادة ولم يُضرب في الكتلة المولية.'),
       (u(n / Mx * scale, ans_unit), 'قُسمت كمية المادة على الكتلة المولية بدل الضرب.')],
      f'نحسب كمية المادة ثم الكتلة: $n = \\dfrac{{N}}{{N_A}} = \\dfrac{{{latex(N, 2)}}}{{6\\times10^{{23}}}} = {latex(n)}\\ \\text{{mol}}$، ثم $m = n\\times M = {latex(n)}\\times {Mx:g} = {latex(m)}\\ \\text{{g}}$' + (f' $= {sig(m * scale, 3)}\\ \\text{{{ans_unit}}}$.' if scale != 1 else '.'), ref=f'1.7-{sub}')
qs.append(m_from_N('A', '3.5×10²³', 3.5e23, 'جزيء ميثان', 'methane molecules', CH4, 0, 'g', 1))
qs.append(m_from_N('B', '5.5×10²⁰', 5.5e20, 'ذرة كربون', 'carbon atoms', C, 0, 'mg', 1000))
qs.append(m_from_N('C', '9.3×10²⁵', 9.3e25, 'جزيء حمض كبريتيك', 'sulfuric acid molecules', H2SO4, 0, 'kg', 1e-3))

# ---- 8 و9 و10: المقارنة
def cmp_q(ref, ar, en, a_name, b_name, a_lbl, b_lbl, a_val, b_val, unit, quantity_ar, expl, level='تحليل'):
    eq = abs(a_val - b_val) < 1e-9 * max(a_val, b_val)
    E, X = 'متساويان (Equal)', 'لا يمكن التحديد (Cannot be determined)'
    corr = E if eq else a_lbl if a_val > b_val else b_lbl
    vals = f'{quantity_ar} في {a_name}: {sig(a_val, 3)} {unit}، وفي {b_name}: {sig(b_val, 3)} {unit}'
    notes = {a_lbl: (vals + '؛ فهما متساويان.') if eq else vals + '.', b_lbl: (vals + '؛ فهما متساويان.') if eq else vals + '.',
             E: f'القيمتان غير متساويتين: {vals}.', X: 'الكتلة وعدد الجسيمات لا يعتمدان على الضغط ودرجة الحرارة، فالمقارنة ممكنة بالحساب.'}
    wrong = [(o, notes[o]) for o in (a_lbl, b_lbl, E, X) if o != corr]
    return Q(ar, en, corr, wrong, expl, level=level, ref=ref, kind='مقارنة')

qs.append(cmp_q('1.8-A', 'أيهما أثقل: 5.0 mol من ثاني أكسيد الكربون CO₂ أم 5.0 mol من الميثان CH₄؟', 'Which weighs more: 5.0 mol carbon dioxide (CO₂) or 5.0 mol methane (CH₄)?',
  'CO₂', 'CH₄', '5.0 mol CO₂', '5.0 mol CH₄', 5*CO2, 5*CH4, 'g', 'الكتلة', 'عند تساوي كمية المادة تكون الكتلة الأكبر للمادة ذات الكتلة المولية الأكبر: $m(\\text{CO}_2) = 5.0\\times44 = 220\\ \\text{g}$، و$m(\\text{CH}_4) = 5.0\\times16 = 80\\ \\text{g}$.', level='فهم'))
qs.append(cmp_q('1.8-C', 'أيهما أثقل: 5 kmol من ثاني أكسيد الكبريت SO₂ أم 4 kmol من ثالث أكسيد الكبريت SO₃؟', 'Which weighs more: 5 kmol sulfur dioxide (SO₂) or 4 kmol sulfur trioxide (SO₃)?',
  'SO₂', 'SO₃', '5 kmol SO₂', '4 kmol SO₃', 5*SO2, 4*SO3, 'kg', 'الكتلة', '$m(\\text{SO}_2) = 5\\times64 = 320\\ \\text{kg}$، و$m(\\text{SO}_3) = 4\\times80 = 320\\ \\text{kg}$؛ فالكتلتان متساويتان رغم اختلاف كمية المادة.'))
qs.append(cmp_q('1.9-C', 'أيهما أثقل: 3.00×10²³ جزيء من CO₂ أم 8.25×10²³ جزيء من CH₄؟', 'Which weighs more: 3.00×10²³ carbon dioxide molecules or 8.25×10²³ methane molecules?',
  'CO₂', 'CH₄', '3.00×10²³ CO₂', '8.25×10²³ CH₄', 3e23/NA*CO2, 8.25e23/NA*CH4, 'g', 'الكتلة', '$n(\\text{CO}_2) = 0.500\\ \\text{mol}$ فكتلته $0.500\\times44 = 22.0\\ \\text{g}$؛ و$n(\\text{CH}_4) = 1.375\\ \\text{mol}$ فكتلته $1.375\\times16 = 22.0\\ \\text{g}$. الكتلتان متساويتان.'))
qs.append(cmp_q('1.10-A', 'أيهما يحتوي جزيئات أكثر: 10.0 g من CO₂ أم 10.0 g من CH₄؟', 'Which contains more molecules: 10.0 g carbon dioxide or 10.0 g methane?',
  'CO₂', 'CH₄', '10.0 g CO₂', '10.0 g CH₄', 10/CO2, 10/CH4, 'mol', 'كمية المادة', 'عند تساوي الكتلة يكون عدد الجزيئات أكبر للمادة ذات الكتلة المولية الأصغر: $n(\\text{CH}_4) = 10.0/16 = 0.625\\ \\text{mol}$ أكبر من $n(\\text{CO}_2) = 10.0/44 = 0.227\\ \\text{mol}$.', level='فهم'))
qs.append(cmp_q('1.10-C', 'أيهما يحتوي جزيئات أكثر: 6.00 g ماء H₂O أم 6.75 g أمونيا NH₃؟', 'Which contains more molecules: 6.00 g water (H₂O) or 6.75 g ammonia (NH₃)?',
  'H₂O', 'NH₃', '6.00 g H₂O', '6.75 g NH₃', 6/H2O, 6.75/NH3, 'mol', 'كمية المادة', '$n(\\text{H}_2\\text{O}) = 6.00/18 = 0.333\\ \\text{mol}$، و$n(\\text{NH}_3) = 6.75/17 = 0.397\\ \\text{mol}$؛ فالأمونيا تحتوي جزيئات أكثر.'))
qs.append(cmp_q('1.10-D', 'أيهما يحتوي جزيئات أكثر: 1.00 kg هيليوم He أم 0.50 kg هيدروجين H₂؟', 'Which contains more molecules: 1.00 kg helium or 0.50 kg hydrogen?',
  'He', 'H₂', '1.00 kg He', '0.50 kg H₂', 1000/M['He'], 500/(2*H), 'mol', 'كمية المادة', 'الهيليوم غاز أحادي الذرة ($M = 4\\ \\text{g/mol}$) والهيدروجين ثنائي الذرة ($M = 2\\ \\text{g/mol}$): $n(\\text{He}) = 1000/4 = 250\\ \\text{mol}$، و$n(\\text{H}_2) = 500/2 = 250\\ \\text{mol}$. العددان متساويان.'))

# ---- 11 و12: الكميات المتكافئة
def eq_q(ref, ar, en, ans, unit, wrong, expl):
    return Q(ar, en, u(ans, unit), wrong, expl, ref=ref)
n = 10/CH4
qs.append(eq_q('1.11-A', 'كم جرامًا من CO₂ تحتوي عدد الجزيئات نفسه الموجود في 10.0 g ميثان؟', 'How many grams of carbon dioxide contain the same number of molecules as 10.0 g methane?', n*CO2, 'g',
  [(u(10.0, 'g'), 'تساوي عدد الجزيئات لا يعني تساوي الكتلة.'), (u(10/CO2*CH4, 'g'), 'عُكست النسبة بين الكتلتين المولتين.'), (u(n, 'g'), 'كُتبت كمية المادة (mol) على أنها كتلة.')],
  f'عدد الجزيئات المتساوي يعني كمية مادة متساوية: $n = 10.0/16 = 0.625\\ \\text{{mol}}$، فكتلة CO₂: $0.625\\times44 = {sig(n*CO2, 3)}\\ \\text{{g}}$.'))
n = 14/M['Fe']
qs.append(eq_q('1.11-B', 'كم مليجرامًا من الكربون تحتوي عدد الذرات نفسه الموجود في 14.0 mg حديد؟', 'How many mg of carbon contain the same number of atoms as 14.0 mg iron?', n*C, 'mg',
  [(u(14.0, 'mg'), 'تساوي عدد الذرات لا يعني تساوي الكتلة.'), (u(14/C*M['Fe'], 'mg'), 'عُكست النسبة بين الكتلتين الموليتين.'), (u(n, 'mg'), 'كُتبت كمية المادة (mmol) على أنها كتلة.')],
  f'$n(\\text{{Fe}}) = 14.0/56 = 0.250\\ \\text{{mmol}}$، فكتلة الكربون بالعدد نفسه من الذرات: $0.250\\times12 = {sig(n*C, 3)}\\ \\text{{mg}}$.'))
n = 4000/SO2
qs.append(eq_q('1.11-C', 'كم كيلوجرامًا من CO₂ تحتوي عدد الجزيئات نفسه الموجود في 4.00 kg من SO₂؟', 'How many kg of carbon dioxide contain the same number of molecules as 4.00 kg sulfur dioxide?', n*CO2/1000, 'kg',
  [(u(4.00, 'kg'), 'تساوي عدد الجزيئات لا يعني تساوي الكتلة.'), (u(4/CO2*SO2, 'kg'), 'عُكست النسبة بين الكتلتين الموليتين.'), (u(n*CO2, 'kg'), 'لم تُحوَّل الجرامات إلى كيلوجرامات.')],
  f'$n(\\text{{SO}}_2) = 4000/64 = 62.5\\ \\text{{mol}}$، فكتلة CO₂: $62.5\\times44 = 2750\\ \\text{{g}} = {sig(n*CO2/1000, 3)}\\ \\text{{kg}}$.'))
m = 2*CH4
qs.append(eq_q('1.12-A', 'ما كمية مادة جزيئات CO₂ التي كتلتها تساوي كتلة 2.00 mol من جزيئات الميثان؟', 'What is the amount of substance of carbon dioxide molecules whose mass is the same as that of 2.00 mol methane molecules?', m/CO2, 'mol',
  [(u(2.00, 'mol'), 'تساوي الكتلة لا يعني تساوي كمية المادة.'), (u(2*CO2/CH4, 'mol'), 'عُكست النسبة بين الكتلتين الموليتين.'), (u(m, 'mol'), 'كُتبت الكتلة (g) على أنها كمية مادة.')],
  f'كتلة الميثان $2.00\\times16 = 32.0\\ \\text{{g}}$، ولـ CO₂ بالكتلة نفسها: $n = 32.0/44 = {sig(m/CO2, 3)}\\ \\text{{mol}}$.'))
m = 4*M['Fe']
qs.append(eq_q('1.12-B', 'ما كمية مادة ذرات الكربون التي كتلتها تساوي كتلة 4.00 mol من ذرات الحديد؟', 'What is the amount of substance of carbon atoms whose mass is the same as 4.00 mol iron atoms?', m/C, 'mol',
  [(u(4.00, 'mol'), 'تساوي الكتلة لا يعني تساوي كمية المادة.'), (u(4*C/M['Fe'], 'mol'), 'عُكست النسبة بين الكتلتين الموليتين.'), (u(m, 'mol'), 'كُتبت الكتلة (g) على أنها كمية مادة.')],
  f'كتلة الحديد $4.00\\times56 = 224\\ \\text{{g}}$، وكمية الكربون بالكتلة نفسها: $224/12 = {sig(m/C, 3)}\\ \\text{{mol}}$.'))
m = 3.5*SO2
qs.append(eq_q('1.12-C', 'ما كمية مادة جزيئات CO₂ التي كتلتها تساوي كتلة 3.5 kmol من جزيئات SO₂؟', 'What is the amount of substance of carbon dioxide molecules whose mass is the same as 3.5 kmol sulfur dioxide molecules?', m/CO2, 'kmol',
  [(u(3.5, 'kmol'), 'تساوي الكتلة لا يعني تساوي كمية المادة.'), (u(3.5*CO2/SO2, 'kmol'), 'عُكست النسبة بين الكتلتين الموليتين.'), (u(m, 'kmol'), 'كُتبت الكتلة (kg) على أنها كمية مادة.')],
  f'كتلة SO₂: $3.5\\times64 = 224\\ \\text{{kg}}$، وكمية CO₂ بالكتلة نفسها: $224/44 = {sig(m/CO2, 3)}\\ \\text{{kmol}}$.'))

# ---- 13 و14: البروتونات والنيوترونات والإلكترونات
def pair(a, b, la='p', lb='n'): return f'{sci(a)} {la} · {sci(b)} {lb}'
n = 3/7
qs.append(Q('كم بروتونًا وكم نيوترونًا في 3.00 g من ذرات الليثيوم ⁷₃Li؟', 'How many protons and neutrons does 3.00 g of ⁷₃Li atoms contain?', pair(3*n*NA, 4*n*NA),
  [(pair(4*n*NA, 3*n*NA), 'بُدّل العددان: العدد الذري 3 يساوي عدد البروتونات، والنيوترونات = 7 − 3 = 4.'),
   (pair(3*NA, 4*NA), 'عوملت 3.00 g على أنها 1 mol من الذرات.'),
   (pair(n*NA, n*NA), 'حُسب عدد الذرات فقط دون ضربه في عدد البروتونات والنيوترونات في كل ذرة.')],
  f'$n(\\text{{Li}}) = 3.00/7 = {sig(n, 3)}\\ \\text{{mol}}$، وفي كل ذرة 3 بروتونات و$7-3 = 4$ نيوترونات: عدد البروتونات $= 3\\times{sig(n, 3)}\\times6\\times10^{{23}} = {latex(3*n*NA)}$، وعدد النيوترونات $= 4\\times{sig(n, 3)}\\times6\\times10^{{23}} = {latex(4*n*NA)}$.', level='تحليل', diff='متوسط', ref='1.13-A'))
n = 11.6/58
qs.append(Q('كم نيوترونًا في 11.6 g من ذرات الحديد ⁵⁸₂₆Fe؟', 'How many neutrons does 11.6 g of ⁵⁸₂₆Fe atoms contain?', sci(32*n*NA),
  [(sci(26*n*NA), 'حُسب عدد البروتونات (26) بدل النيوترونات.'), (sci(58*n*NA), 'استُعمل العدد الكتلي 58 (بروتونات + نيوترونات) بدل عدد النيوترونات.'), (sci(n*NA), 'حُسب عدد الذرات فقط.')],
  f'$n = 11.6/58 = 0.200\\ \\text{{mol}}$، وفي كل ذرة $58-26 = 32$ نيوترونًا: $N = 32\\times0.200\\times6\\times10^{{23}} = {latex(32*n*NA)}$.', level='تطبيق', diff='متوسط', ref='1.13-B'))
n = 1000/3
qs.append(Q('كم بروتونًا وكم نيوترونًا في 1.00 kg من التريتيوم ³₁H؟', 'How many protons and neutrons does 1.00 kg tritium (³₁H) contain?', pair(n*NA, 2*n*NA),
  [(pair(2*n*NA, n*NA), 'بُدّل العددان: في نواة التريتيوم بروتون واحد ونيوترونان.'), (pair(1000*NA, 2000*NA), 'استُعملت الكتلة المولية 1 g/mol (للهيدروجين العادي) بدل 3 g/mol.'), (pair(n*NA/1000, 2*n*NA/1000), 'لم تُحوَّل 1.00 kg إلى 1000 g.')],
  f'التريتيوم ³H: بروتون واحد ونيوترونان، وكتلته المولية 3 g/mol. $n = 1000/3 = {sig(n, 4)}\\ \\text{{mol}}$؛ البروتونات $= {latex(n*NA)}$، والنيوترونات $= {latex(2*n*NA)}$.', level='تحليل', diff='متوسط', ref='1.13-C'))
n = 100/Cl
qs.append(Q('كم بروتونًا وكم إلكترونًا في 100.0 g من أيونات الكلوريد Cl⁻؟', 'How many protons and electrons does 100.0 g chloride ions (Cl⁻) contain?', pair(17*n*NA, 18*n*NA, 'p', 'e⁻'),
  [(pair(17*n*NA, 17*n*NA, 'p', 'e⁻'), 'عومل الأيون Cl⁻ معاملة الذرة المتعادلة؛ اكتسب الأيون إلكترونًا فصار عدد إلكتروناته 18.'),
   (pair(17*n*NA, 16*n*NA, 'p', 'e⁻'), 'طُرح الإلكترون بدل إضافته؛ الشحنة السالبة تعني إلكترونًا زائدًا.'),
   (pair(n*NA, n*NA, 'p', 'e⁻'), 'حُسب عدد الأيونات فقط.')],
  f'$n = 100.0/35.5 = {sig(n, 3)}\\ \\text{{mol}}$. في Cl⁻ 17 بروتونًا و$17+1 = 18$ إلكترونًا: البروتونات $= {latex(17*n*NA)}$، والإلكترونات $= {latex(18*n*NA)}$.', level='تحليل', diff='متوسط', ref='1.13-D'))
n = 1000/M['Mg']
qs.append(Q('كم بروتونًا وكم إلكترونًا في 1.00 kg من أيونات المغنيسيوم Mg²⁺؟', 'How many protons and electrons does 1.00 kg magnesium ions (Mg²⁺) contain?', pair(12*n*NA, 10*n*NA, 'p', 'e⁻'),
  [(pair(12*n*NA, 12*n*NA, 'p', 'e⁻'), 'عومل الأيون Mg²⁺ معاملة الذرة المتعادلة؛ فقد الأيون إلكترونين.'),
   (pair(12*n*NA, 14*n*NA, 'p', 'e⁻'), 'أُضيف إلكترونان بدل طرحهما؛ الشحنة الموجبة تعني نقص الإلكترونات.'),
   (pair(12*n*NA/1000, 10*n*NA/1000, 'p', 'e⁻'), 'لم تُحوَّل 1.00 kg إلى 1000 g.')],
  f'$n = 1000/24 = {sig(n, 4)}\\ \\text{{mol}}$. في Mg²⁺ 12 بروتونًا و$12-2 = 10$ إلكترونات: البروتونات $= {latex(12*n*NA)}$، والإلكترونات $= {latex(10*n*NA)}$.', level='تحليل', diff='متوسط', ref='1.13-E'))
Na2O = 2*M['Na'] + O; n = 1000/Na2O
qs.append(Q('كم أيون صوديوم Na⁺ وكم أيون أكسيد O²⁻ في 1.00 kg من أكسيد الصوديوم Na₂O؟', 'How many sodium and oxide ions does 1.00 kg sodium oxide (Na₂O) contain?', pair(2*n*NA, n*NA, 'Na⁺', 'O²⁻'),
  [(pair(n*NA, n*NA, 'Na⁺', 'O²⁻'), 'أُهمل الرقم السفلي 2: في كل وحدة Na₂O أيونا صوديوم.'), (pair(n*NA, 2*n*NA, 'Na⁺', 'O²⁻'), 'بُدّلت النسبة بين الأيونين.'), (pair(1000/M['Na']*NA, 1000/O*NA, 'Na⁺', 'O²⁻'), 'قُسمت الكتلة كلها على كتلة كل أيون منفردًا بدل الكتلة المولية للمركب.')],
  f'$M(\\text{{Na}}_2\\text{{O}}) = 2\\times23+16 = 62\\ \\text{{g/mol}}$، و$n = 1000/62 = {sig(n, 3)}\\ \\text{{mol}}$. في كل وحدة أيونا Na⁺ وأيون O²⁻ واحد: $N(\\text{{Na}}^+) = {latex(2*n*NA)}$، و$N(\\text{{O}}^{{2-}}) = {latex(n*NA)}$.', level='تحليل', diff='متوسط', ref='1.13-F'))

def back_q(ref, ar, en, m, unit, wrong, expl, diff='صعب'):
    return Q(ar, en, u(m, unit), wrong, expl, level='تحليل', diff=diff, ref=ref)
atoms = 2e23/8; m = atoms/NA*16
qs.append(back_q('1.14-A', 'كم جرامًا من ذرات الأكسجين ¹⁶₈O تحتوي 2.0×10²³ بروتون؟', 'How many grams of ¹⁶₈O atoms contain 2.0×10²³ protons?', m, 'g',
  [(u(2e23/NA*16, 'g'), 'عومل عدد البروتونات على أنه عدد الذرات؛ في كل ذرة 8 بروتونات.'), (u(2e23/16/NA*16, 'g'), 'قُسم على العدد الكتلي 16 بدل العدد الذري 8.'), (u(m*8*8, 'g'), 'ضُرب في عدد البروتونات بدل القسمة عليه.')],
  f'عدد الذرات $= \\dfrac{{2.0\\times10^{{23}}}}{{8}} = 2.5\\times10^{{22}}$، فكمية المادة $= 2.5\\times10^{{22}}/6\\times10^{{23}} = 0.0417\\ \\text{{mol}}$، والكتلة $= 0.0417\\times16 = {sig(m, 3)}\\ \\text{{g}}$.'))
atoms = 1e23/2; m = atoms/NA*(137.3+71)
BaCl2 = M['Ba'] + 2*Cl
qs.append(back_q('1.14-D', 'كم جرامًا من كلوريد الباريوم BaCl₂ تحتوي 1.0×10²³ أيون كلوريد؟', 'How many grams of barium chloride (BaCl₂) contain 1.0×10²³ chloride ions?', 1e23/2/NA*BaCl2, 'g',
  [(u(1e23/NA*BaCl2, 'g'), 'أُهمل أن كل وحدة BaCl₂ تحتوي أيوني كلوريد.'), (u(2e23/NA*BaCl2, 'g'), 'ضُرب في 2 بدل القسمة عليه.'), (u(1e23/NA*Cl, 'g'), 'حُسبت كتلة أيونات الكلوريد وحدها لا كتلة المركب.')],
  f'كل وحدة BaCl₂ فيها أيونا Cl⁻، فعدد الوحدات $= 5.0\\times10^{{22}}$ و$n = 0.0833\\ \\text{{mol}}$. $M(\\text{{BaCl}}_2) = 137.3 + 2\\times35.5 = 208.3\\ \\text{{g/mol}}$، فالكتلة $= 0.0833\\times208.3 = {sig(1e23/2/NA*BaCl2, 3)}\\ \\text{{g}}$.'))
Al2O3 = 2*M['Al'] + 3*O
qs.append(back_q('1.14-E', 'كم جرامًا من أكسيد الألومنيوم Al₂O₃ تحتوي 2.0×10²⁴ أيون أكسيد O²⁻؟', 'How many grams of aluminum oxide (Al₂O₃) contain 2.0×10²⁴ oxide ions?', 2e24/3/NA*Al2O3, 'g',
  [(u(2e24/NA*Al2O3, 'g'), 'أُهمل أن كل وحدة Al₂O₃ تحتوي ثلاثة أيونات أكسيد.'), (u(2e24/2/NA*Al2O3, 'g'), 'قُسم على 2 (عدد أيونات الألومنيوم) بدل 3.'), (u(2e24/NA*O, 'g'), 'حُسبت كتلة أيونات الأكسيد وحدها.')],
  f'في كل وحدة Al₂O₃ ثلاثة أيونات O²⁻: عدد الوحدات $= 2.0\\times10^{{24}}/3 = 6.67\\times10^{{23}}$، و$n = 1.11\\ \\text{{mol}}$. $M(\\text{{Al}}_2\\text{{O}}_3) = 102\\ \\text{{g/mol}}$، فالكتلة $= 1.11\\times102 = {sig(2e24/3/NA*Al2O3, 3)}\\ \\text{{g}}$.'))
qs.append(back_q('1.14-F', 'كم مليجرامًا من أيونات الصوديوم Na⁺ تحتوي 3×10²¹ إلكترون؟', 'How many mg of sodium ions (Na⁺) contain 3×10²¹ electrons?', 3e21/10/NA*23*1000, 'mg',
  [(u(3e21/11/NA*23*1000, 'mg'), 'استُعمل عدد إلكترونات الذرة المتعادلة (11) بدل الأيون Na⁺ (10).'), (u(3e21/NA*23*1000, 'mg'), 'عومل عدد الإلكترونات على أنه عدد الأيونات.'), (u(3e21/10/NA*23, 'mg'), 'لم تُحوَّل الجرامات إلى مليجرامات.')],
  f'في Na⁺ $11-1 = 10$ إلكترونات، فعدد الأيونات $= 3\\times10^{{20}}$، و$n = 5.0\\times10^{{-4}}\\ \\text{{mol}}$، والكتلة $= 5.0\\times10^{{-4}}\\times23 = 0.0115\\ \\text{{g}} = 11.5\\ \\text{{mg}}$.'))
qs.append(back_q('1.14-G', 'كم مليجرامًا من أيونات الصوديوم Na⁺ تحتوي 3×10²¹ بروتون؟', 'How many mg of sodium ions (Na⁺) contain 3×10²¹ protons?', 3e21/11/NA*23*1000, 'mg',
  [(u(3e21/10/NA*23*1000, 'mg'), 'استُعمل عدد الإلكترونات في الأيون (10) بدل عدد البروتونات (11)؛ البروتونات لا تتغير بالتأين.'), (u(3e21/NA*23*1000, 'mg'), 'عومل عدد البروتونات على أنه عدد الأيونات.'), (u(3e21/23/NA*23*1000, 'mg'), 'قُسم على العدد الكتلي 23 بدل العدد الذري 11.')],
  f'في Na⁺ 11 بروتونًا (كالذرة)، فعدد الأيونات $= 3\\times10^{{21}}/11 = 2.73\\times10^{{20}}$، و$n = 4.55\\times10^{{-4}}\\ \\text{{mol}}$، والكتلة $= 4.55\\times10^{{-4}}\\times23 = 0.0105\\ \\text{{g}} = {sig(3e21/11/NA*23*1000, 3)}\\ \\text{{mg}}$.'))

write('../questions/1-1.json', 'كمية المادة (المول)', qs)
