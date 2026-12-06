# الجزء 1، الدرسان 6–7: الصيغة الأولية والصيغة الجزيئية (المسائل 40–56)
from qlib import *
H, C, N, O, Na, Mg, S, Cl, Fe, Cu = (M[k] for k in ('H', 'C', 'N', 'O', 'Na', 'Mg', 'S', 'Cl', 'Fe', 'Cu'))
L6, L7 = [], []

# ---- 40: نسبة الكتل
L6.append(choice('6.40-A', 'ما النسبة بين كتلتي مكوّني أكسيد الحديد(III) Fe₂O₃؟', 'What is the mass ratio of the components in iron(III) oxide (Fe₂O₃)?', 'Fe : O = 7 : 3',
  [('Fe : O = 2 : 3', 'هذه نسبة أعداد الذرات (المولات) لا نسبة الكتل.'), ('Fe : O = 7 : 6', 'حُسبت ذرة حديد واحدة: 56 : 48 = 7 : 6.'), ('Fe : O = 3 : 7', 'عُكست النسبة.')],
  'كتلة الحديد في 1 mol $= 2\\times56 = 112\\ \\text{g}$، وكتلة الأكسجين $= 3\\times16 = 48\\ \\text{g}$؛ والنسبة $112 : 48 = 7 : 3$.', level='تطبيق', kind='حساب'))
L6.append(choice('6.40-C', 'ما النسبة بين كتل مكوّنات كبريتات الأمونيوم (NH₄)₂SO₄ بالترتيب N : H : S : O؟', 'What is the mass ratio of the components in ammonium sulfate, (NH₄)₂SO₄, in the order N : H : S : O?', '7 : 2 : 8 : 16',
  [('2 : 8 : 1 : 4', 'هذه نسبة أعداد الذرات لا نسبة الكتل.'), ('7 : 1 : 8 : 16', 'حُسبت أربع ذرات هيدروجين بدل ثماني (أُهمل القوس).'), ('14 : 4 : 32 : 64', 'حُسبت ذرة نيتروجين واحدة بدل ذرتين، فاختلت النسبة.')],
  'في 1 mol: N $= 2\\times14 = 28$، وH $= 8\\times1 = 8$، وS $= 32$، وO $= 4\\times16 = 64\\ \\text{g}$؛ والنسبة $28 : 8 : 32 : 64 = 7 : 2 : 8 : 16$.', level='تطبيق', kind='حساب'))
# ---- 41 و42 و43
FeS2, CuFeS2 = Fe + 2*S, Cu + Fe + 2*S
L6.append(NQ('6.41-A', 'كم جرامًا من الحديد يحتوي 1.00 kg من البيريت FeS₂؟', 'How many grams of iron does 1.00 kg pyrite (FeS₂) contain?', 1000*Fe/FeS2, 'g',
  [(1000*Fe/CuFeS2, 'استُعملت الكتلة المولية للكالكوبيريت CuFeS₂ بدل البيريت.'), (1000*2*S/FeS2, 'حُسبت كتلة الكبريت بدل الحديد.'), (1000*Fe/(Fe+S), 'حُسبت ذرة كبريت واحدة في الصيغة بدل ذرتين.')],
  f'$M(\\text{{FeS}}_2) = 56 + 2\\times32 = 120\\ \\text{{g/mol}}$، ونسبة الحديد $56/120$: $m(\\text{{Fe}}) = 1000\\times\\dfrac{{56}}{{120}} = {sig(1000*Fe/FeS2, 3)}\\ \\text{{g}}$.'))
L6.append(NQ('6.41-B', 'كم جرامًا من الكبريت يحتوي 1.00 kg من الكالكوبيريت CuFeS₂؟', 'How many grams of sulfur does 1.00 kg chalcopyrite (CuFeS₂) contain?', 1000*2*S/CuFeS2, 'g',
  [(1000*S/CuFeS2, 'حُسبت ذرة كبريت واحدة بدل ذرتين.'), (1000*2*S/FeS2, 'استُعملت الكتلة المولية للبيريت بدل الكالكوبيريت.'), (1000*Fe/CuFeS2, 'حُسبت كتلة الحديد بدل الكبريت.')],
  f'نضرب الكتلة في نسبة الكبريت في المركب: $M(\\text{{CuFeS}}_2) = 63.5 + 56 + 64 = 183.5\\ \\text{{g/mol}}$: $m(\\text{{S}}) = 1000\\times\\dfrac{{64}}{{183.5}} = {sig(1000*2*S/CuFeS2, 3)}\\ \\text{{g}}$.'))
L6.append(NQ('6.42-A', 'ما أقل كتلة من البيريت FeS₂ يُنتج اختزالها 10.0 kg من الحديد؟', 'What is the least amount of pyrite (FeS₂) whose reduction leads to 10.0 kg iron?', 10*FeS2/Fe, 'kg',
  [(10*Fe/FeS2, 'عُكست النسبة: الخام أثقل من الحديد الذي يحتويه.'), (10.0, 'عومل البيريت كأنه حديد خالص.'), (10*(Fe+S)/Fe, 'حُسبت ذرة كبريت واحدة في الصيغة.')],
  f'كل 120 g من FeS₂ تحتوي 56 g حديد: $m = 10.0\\times\\dfrac{{120}}{{56}} = {sig(10*FeS2/Fe, 3)}\\ \\text{{kg}}$.'))
CuSO4 = Cu + S + 4*O; hyd = CuSO4 + 5*(2*H + O)
L6.append(NQ('6.42-B', 'كم جرامًا من كبريتات النحاس(II) المائية CuSO₄·5H₂O تلزم لتحضير 300.0 g من كبريتات النحاس(II) اللامائية النقية؟', 'How many grams of hydrated copper(II) sulfate (CuSO₄·5H₂O) should be used for the preparation of 300.0 g pure, dehydrated copper(II) sulfate?', 300*hyd/CuSO4, 'g',
  [(300*CuSO4/hyd, 'عُكست النسبة: الملح المائي أثقل من اللامائي.'), (300 + 5*18, 'أُضيفت كتلة 5 mol ماء إلى 300 g دون مراعاة كمية المادة.'), (300*(CuSO4 + 18)/CuSO4, 'حُسب جزيء ماء واحد بدل خمسة.')],
  f'$M(\\text{{CuSO}}_4) = 159.5$ و$M(\\text{{CuSO}}_4\\cdot5\\text{{H}}_2\\text{{O}}) = 249.5\\ \\text{{g/mol}}$: $m = 300.0\\times\\dfrac{{249.5}}{{159.5}} = {sig(300*hyd/CuSO4, 4)}\\ \\text{{g}}$.'))
urea, NaNO3, NH4NO3 = C + O + 2*(N + 2*H), Na + N + 3*O, 2*N + 4*H + 3*O
L6.append(NQ('6.43-A', 'كم جرامًا من اليوريا (NH₂–CO–NH₂) تعطي من النيتروجين ما يعطيه 1.00 kg من ملح تشيلي NaNO₃ سمادًا نيتروجينيًا؟', 'How many grams of carbamide (NH₂–CO–NH₂) can we use as a nitrogen fertilizer instead of 1.00 kg Chile saltpeter (NaNO₃)?', 1000/NaNO3/2*urea, 'g',
  [(1000/NaNO3*urea, 'أُهمل أن جزيء اليوريا يحتوي ذرتي نيتروجين.'), (1000*urea/NaNO3/4, 'قُسم على 4 دون سبب.'), (1000.0, 'عُدّت الكتلتان متساويتين؛ المطلوب تساوي كمية النيتروجين.')],
  f'$n(\\text{{N}})$ في الملح $= 1000/85 = 11.76\\ \\text{{mol}}$؛ وفي كل جزيء يوريا ($M = 60$) ذرتا N، فيلزم $11.76/2 = 5.88\\ \\text{{mol}}$ يوريا، كتلتها $5.88\\times60 = {sig(1000/NaNO3/2*urea, 3)}\\ \\text{{g}}$.', diff='صعب'))
L6.append(NQ('6.43-B', 'كم جرامًا من اليوريا تعطي من النيتروجين ما يعطيه 1.00 kg من نترات الأمونيوم NH₄NO₃؟', 'How many grams of carbamide can we use as a nitrogen fertilizer instead of 1.00 kg ammonium nitrate (NH₄NO₃)?', 1000/NH4NO3*urea, 'g',
  [(1000/NH4NO3/2*urea, 'حُسبت ذرة نيتروجين واحدة في نترات الأمونيوم؛ فيها ذرتان (في NH₄⁺ وNO₃⁻).'), (1000/NH4NO3*2*urea, 'ضُرب في 2 بدل مراعاة أن في كل من المادتين ذرتي N.'), (1000.0, 'عُدّت الكتلتان متساويتين.')],
  f'في كل من NH₄NO₃ ($M = 80$) واليوريا ($M = 60$) ذرتا نيتروجين، فتكفي كمية المادة نفسها: $n = 1000/80 = 12.5\\ \\text{{mol}}$، و$m = 12.5\\times60 = {sig(1000/NH4NO3*urea, 3)}\\ \\text{{g}}$.', diff='صعب'))
# ---- 44: النسب المئوية
Na2CO3 = 2*Na + C + 3*O
L6.append(choice('6.44-A', 'ما النسب المئوية بالكتلة لعناصر كربونات الصوديوم Na₂CO₃؟', 'What is the percentage by mass composition of sodium carbonate (Na₂CO₃)?', 'Na 43.4% · C 11.3% · O 45.3%',
  [('Na 33.3% · C 16.7% · O 50.0%', 'هذه نسب أعداد الذرات (2 : 1 : 3 من 6) لا نسب الكتل.'), ('Na 27.7% · C 14.5% · O 57.8%', 'حُسبت ذرة صوديوم واحدة بدل ذرتين.'), ('Na 45.3% · C 11.3% · O 43.4%', 'بُدّلت نسبتا الصوديوم والأكسجين.')],
  f'$M(\\text{{Na}}_2\\text{{CO}}_3) = 46 + 12 + 48 = 106\\ \\text{{g/mol}}$: Na $= 46/106 = 43.4\\%$، وC $= 12/106 = 11.3\\%$، وO $= 48/106 = 45.3\\%$.', level='تطبيق', kind='حساب'))
L6.append(choice('6.44-C', 'ما النسبة المئوية بالكتلة للماء في كبريتات النحاس(II) المائية CuSO₄·5H₂O؟', 'What is the percentage by mass of water in hydrated copper(II) sulfate (CuSO₄·5H₂O)?', '36.1%',
  [('10.1%', 'حُسب جزيء ماء واحد بدل خمسة.'), ('56.4%', 'قُسمت كتلة الماء على كتلة الملح اللامائي بدل المائي.'), ('63.9%', 'هذه نسبة CuSO₄ اللامائي لا نسبة الماء.')],
  '$M(\\text{CuSO}_4\\cdot5\\text{H}_2\\text{O}) = 159.5 + 5\\times18 = 249.5\\ \\text{g/mol}$، ونسبة الماء $= 90/249.5\\times100 = 36.1\\%$.', level='تطبيق', kind='حساب'))
# ---- 45–47: إيجاد الصيغة
L6.append(choice('6.45-A', 'ما صيغة المركب الذي تكون فيه النسبة بين كتلتي الكبريت والأكسجين 2 : 3؟', 'What is the formula of the compound which contains sulfur and oxygen atoms in the mass ratio of 2 : 3?', 'SO₃',
  [('S₂O₃', 'عوملت نسبة الكتل على أنها نسبة الذرات.'), ('SO₂', 'نسبة الكتل في SO₂ هي 32 : 32 = 1 : 1.'), ('S₃O₂', 'عُكست النسبة.')],
  'نحوّل الكتل إلى مولات: $n(\\text{S}) : n(\\text{O}) = \\dfrac{2}{32} : \\dfrac{3}{16} = 0.0625 : 0.1875 = 1 : 3$، فالصيغة SO₃.'))
L6.append(choice('6.45-B', 'ما صيغة أكسيد الحديد الذي تكون فيه النسبة بين كتلتي الحديد والأكسجين 21 : 8؟', 'What is the formula of the iron oxide which contains iron and oxygen in the mass ratio of 21 : 8?', 'Fe₃O₄',
  [('Fe₂O₃', 'نسبة الكتل في Fe₂O₃ هي 112 : 48 = 7 : 3 = 21 : 9.'), ('FeO', 'نسبة الكتل في FeO هي 56 : 16 = 21 : 6.'), ('Fe₂₁O₈', 'عوملت نسبة الكتل على أنها نسبة الذرات.')],
  '$n(\\text{Fe}) : n(\\text{O}) = \\dfrac{21}{56} : \\dfrac{8}{16} = 0.375 : 0.500 = 3 : 4$، فالصيغة Fe₃O₄.'))
L6.append(choice('6.46-A', 'ما صيغة أكسيد الكروم الذي يحتوي 1.64 g منه على 1.12 g كروم؟ (Cr = 52)', 'What is the formula of the chromium oxide whose 1.64 g contains 1.12 g chromium? (Cr = 52)', 'Cr₂O₃',
  [('CrO', 'لم تُطرح كتلة الكروم من كتلة الأكسيد لإيجاد كتلة الأكسجين، أو قُرّبت النسبة 1 : 1.5 إلى 1 : 1.'), ('CrO₃', 'النسبة المولية 1 : 1.5 لا 1 : 3.'), ('CrO₂', 'النسبة المولية 1 : 1.5 لا 1 : 2.')],
  'كتلة الأكسجين $= 1.64 - 1.12 = 0.52\\ \\text{g}$. $n(\\text{Cr}) = 1.12/52 = 0.0215$، و$n(\\text{O}) = 0.52/16 = 0.0325$؛ النسبة $1 : 1.5 = 2 : 3$، فالصيغة Cr₂O₃.'))
L6.append(choice('6.46-B', 'ما صيغة أكسيد النحاس الذي يحتوي 0.7150 g منه على 0.6350 g نحاس؟', 'What is the formula of the copper oxide whose 0.7150 g contains 0.6350 g copper?', 'Cu₂O',
  [('CuO', 'في CuO نسبة النحاس 79.8%، وهنا 88.8%.'), ('CuO₂', 'النسبة المولية Cu : O = 2 : 1 لا 1 : 2.'), ('Cu₈O', 'عوملت نسبة الكتل (0.635 : 0.080) على أنها نسبة الذرات.')],
  'كتلة الأكسجين $= 0.7150 - 0.6350 = 0.0800\\ \\text{g}$. $n(\\text{Cu}) = 0.6350/63.5 = 0.0100$، و$n(\\text{O}) = 0.0800/16 = 0.00500$؛ النسبة $2 : 1$، فالصيغة Cu₂O.'))
L6.append(choice('6.47-A', 'ما صيغة المركب الذي نسبه المئوية بالكتلة: 35.0% نيتروجين، و5.0% هيدروجين، و60.0% أكسجين؟', 'What is the formula of the compound whose percentage by mass composition is: 35.0% nitrogen, 5.0% hydrogen, 60.0% oxygen?', 'NH₄NO₃',
  [('NHO₂', 'النسبة المولية 2 : 4 : 3 لا 1 : 1 : 2.'), ('N₇HO₁₂', 'عوملت النسب المئوية كأنها نسب ذرات.'), ('NH₂OH', 'نسبة الأكسجين فيه 48% لا 60%، والنسبة المولية مختلفة.')],
  'في 100 g: $n(\\text{N}) = 35.0/14 = 2.5$، و$n(\\text{H}) = 5.0/1 = 5.0$، و$n(\\text{O}) = 60.0/16 = 3.75$؛ النسبة $2 : 4 : 3$، أي N₂H₄O₃، وهو نترات الأمونيوم NH₄NO₃.'))
L6.append(choice('6.47-C', 'ما صيغة المركب الذي نسبه المئوية بالكتلة: 21.21% N، و6.06% H، و48.48% O، و24.24% S؟', 'What is the formula of the compound whose percentage by mass composition is: 21.21% N, 6.06% H, 48.48% O, 24.24% S?', '(NH₄)₂SO₄',
  [('NH₄HSO₄', 'النسبة المولية N : S هنا 2 : 1 لا 1 : 1.'), ('(NH₄)₂SO₃', 'نسبة O : S هنا 4 : 1 لا 3 : 1.'), ('NH₄NO₃', 'المركب يحتوي كبريتًا.')],
  'في 100 g: N $= 21.21/14 = 1.515$، وH $= 6.06$، وO $= 48.48/16 = 3.03$، وS $= 24.24/32 = 0.758$؛ بالقسمة على 0.758: N : H : O : S $= 2 : 8 : 4 : 1$، فالصيغة (NH₄)₂SO₄.'))
L6.append(choice('6.47-D', 'ما صيغة الملح المائي الذي نسبه المئوية بالكتلة: 9.8% مغنيسيوم، و13.0% كبريت، و26.0% أكسجين، و51.2% ماء تبلور؟', 'What is the formula of the hydrated salt whose percentage by mass composition is: 9.8% magnesium, 13.0% sulfur, 26.0% oxygen, 51.2% crystal water?', 'MgSO₄·7H₂O',
  [('MgSO₄·5H₂O', 'كمية الماء 2.84 mol مقابل 0.406 mol من Mg، أي 7 لا 5.'), ('MgSO₄·H₂O', 'أُهملت كمية الماء الكبيرة (51.2%).'), ('MgSO₃·7H₂O', 'الأكسجين (خارج الماء) 4 ذرات لكل ذرة كبريت.')],
  'في 100 g: Mg $= 9.8/24 = 0.408$، وS $= 13.0/32 = 0.406$، وO $= 26.0/16 = 1.625$، وH₂O $= 51.2/18 = 2.84$؛ النسبة $1 : 1 : 4 : 7$، فالصيغة MgSO₄·7H₂O.'))
# ---- 48–50: الكتلة الذرية والعنصر
L6.append(choice('6.48-A', 'أكسيد عنصر خماسي التكافؤ يحتوي 56.33% أكسجين بالكتلة. ما العنصر؟', 'Determine the atomic mass of a five-valent element whose oxide contains 56.33% oxygen by mass. Which is the element?', 'الفوسفور P (31)',
  [('النيتروجين N (14)', 'في N₂O₅ نسبة الأكسجين 74.1%.'), ('الكبريت S (32)', 'الكبريت لا يكوّن أكسيدًا خماسي التكافؤ؛ وصيغة الأكسيد E₂O₅ تعطي 31.'), ('الزرنيخ As (75)', 'في As₂O₅ نسبة الأكسجين 34.8%.')],
  'صيغة الأكسيد E₂O₅، وكتلة الأكسجين في 1 mol $= 80\\ \\text{g}$، فـ $M = 80/0.5633 = 142\\ \\text{g/mol}$، و$2A = 142 - 80 = 62$، فـ $A = 31$: الفوسفور (P₂O₅).', diff='صعب'))
L6.append(choice('6.48-B', 'سُخّن أكسيد فلز ثنائي التكافؤ فتفكك إلى عنصريه، فكانت كتلة الفلز أقل بـ 7.39% من كتلة الأكسيد الأصلية. ما الفلز؟', 'The oxide of a divalent metal is decomposed to its elements under heat. After decomposition the mass of the metal was 7.39% less than the original. Which is the metal?', 'الزئبق Hg',
  [('الفضة Ag', 'الفضة أحادية التكافؤ، والكتلة المولية المحسوبة 200.5 g/mol.'), ('الباريوم Ba', 'نسبة الأكسجين في BaO 10.4% لا 7.39%.'), ('الرصاص Pb', 'نسبة الأكسجين في PbO 7.2%، والمحسوب يعطي 200.5 g/mol.')],
  'الأكسيد MO، والكتلة المفقودة هي الأكسجين: $\\dfrac{16}{A + 16} = 0.0739$، فـ $A + 16 = 216.5$، و$A = 200.5$: الزئبق (HgO).', diff='صعب'))
L6.append(choice('6.48-C', 'سُخّن 14.30 g من الصودا المائية Na₂CO₃·xH₂O حتى زال ماؤها كله، فنقصت الكتلة 9.00 g. ما الصيغة الدقيقة؟', '14.30 g of hydrated soda (Na₂CO₃·xH₂O) is heated until the removal of the water content. The mass loss is 9.00 g. What is the exact formula of the hydrated soda?', 'Na₂CO₃·10H₂O',
  [('Na₂CO₃·7H₂O', 'النسبة المولية للماء إلى الملح 0.500 : 0.0500 = 10.'), ('Na₂CO₃·H₂O', 'عومل الفقد كأنه 1 mol ماء.'), ('Na₂CO₃·5H₂O', 'قُسمت كمية الماء على 2 دون سبب.')],
  'كتلة Na₂CO₃ المتبقية $= 14.30 - 9.00 = 5.30\\ \\text{g}$، أي $5.30/106 = 0.0500\\ \\text{mol}$؛ والماء $9.00/18 = 0.500\\ \\text{mol}$؛ فـ $x = 0.500/0.0500 = 10$.', level='تطبيق'))
L6.append(choice('6.49-A', 'سُخّنت نترات فلز ثنائي التكافؤ M(NO₃)₂ فتفككت، فكانت كتلة أكسيد الفلز المتبقي أقل بـ 41.3% من كتلة المركب الأصلي. ما الفلز؟', 'The nitrate of a divalent metal is decomposed under heat. After decomposition the mass of the remaining metal oxide was 41.3% less than the original compound. Which is the metal?', 'الباريوم Ba',
  [('الكالسيوم Ca', 'لـ Ca(NO₃)₂ تبقى 34.1% فقط.'), ('النحاس Cu', 'لـ Cu(NO₃)₂ تبقى 42.4% (فقد 57.6%).'), ('الرصاص Pb', 'لـ Pb(NO₃)₂ يبقى 67.4% (فقد 32.6%).')],
  'M(NO₃)₂ ← MO، والمتبقي $58.7\\%$: $\\dfrac{A + 16}{A + 124} = 0.587$، فـ $0.413A = 56.8$ و$A = 137.5$: الباريوم.', diff='صعب'))
L6.append(choice('6.49-B', 'سُخّنت كربونات فلز ثنائي التكافؤ MCO₃ فتفككت إلى أكسيد الفلز، فكانت كتلة المتبقي 47.8% من الكتلة الأصلية. ما الفلز؟', 'The carbonate of a divalent metal is decomposed under heat. The mass of the remaining solid (a metal oxide) was 47.8% of the original. Determine the metal.', 'المغنيسيوم Mg',
  [('الكالسيوم Ca', 'لـ CaCO₃ يبقى 56.0%.'), ('الباريوم Ba', 'لـ BaCO₃ يبقى 77.7%.'), ('الخارصين Zn', 'لـ ZnCO₃ يبقى 64.9%.')],
  'MCO₃ ← MO + CO₂: $\\dfrac{A + 16}{A + 60} = 0.478$، فـ $0.522A = 12.7$ و$A = 24.3$: المغنيسيوم.', diff='صعب'))
L6.append(choice('6.49-C', 'ما الفلز القلوي الذي يكوّن 1.00 g منه عند احتراقه 2.14 g من أكسيده؟', 'Determine the alkali metal whose 1.00 g forms 2.14 g metal oxide by combustion.', 'الليثيوم Li',
  [('الصوديوم Na', '1.00 g صوديوم يعطي 1.35 g Na₂O فقط.'), ('البوتاسيوم K', '1.00 g بوتاسيوم يعطي 1.20 g K₂O.'), ('المغنيسيوم Mg', 'المغنيسيوم ليس فلزًا قلويًا.')],
  'الأكسيد M₂O؛ كتلة الأكسجين $= 1.14\\ \\text{g} = 0.0713\\ \\text{mol}$، فكمية الفلز $= 2\\times0.0713 = 0.143\\ \\text{mol}$، و$A = 1.00/0.143 = 7.0$: الليثيوم.', diff='صعب'))
L6.append(choice('6.49-D', 'تفاعل هالوجين مع الصوديوم، فكانت كتلة المركب الناتج أكبر بـ 82.6% من كتلة الفلز الأصلية. ما الهالوجين؟', 'A halogen reacts with sodium. The mass of the compound formed is 82.6% more than the original metal. Determine the halogen.', 'الفلور F',
  [('الكلور Cl', 'كتلة NaCl أكبر من كتلة الصوديوم بـ 154%.'), ('البروم Br', 'كتلة NaBr أكبر بـ 348%.'), ('اليود I', 'كتلة NaI أكبر بـ 552%.')],
  'المركب NaX؛ لكل 23 g صوديوم يضاف الهالوجين: $A(\\text{X}) = 0.826\\times23 = 19.0$: الفلور (NaF).'))
L6.append(choice('6.50-B', 'أكسيد فلز يحتوي 69.9% فلزًا بالكتلة، وهاليده يحتوي 34.4% فلزًا، وعدد تأكسد الفلز واحد في المركبين. ما الفلز والهالوجين؟', 'The oxide of a metal contains 69.9% metal, its halide 34.4% metal. Which is the halogen and the metal? (The oxidation number of the metal is the same in both cases.)', 'الحديد والكلور (FeCl₃)',
  [('الألومنيوم والكلور (AlCl₃)', 'نسبة الألومنيوم في Al₂O₃ 52.9% لا 69.9%.'), ('الحديد والبروم (FeBr₃)', 'نسبة الحديد في FeBr₃ 18.9% لا 34.4%.'), ('النحاس والكلور (CuCl₂)', 'نسبة النحاس في CuO 79.9% لا 69.9%.')],
  'بتجربة التكافؤ 3 (M₂O₃): $\\dfrac{2A}{2A + 48} = 0.699$ فـ $A = 55.7$ (الحديد). وفي FeX₃: $\\dfrac{55.8}{55.8 + 3X} = 0.344$ فـ $X = 35.5$ (الكلور).', diff='صعب'))
L6.append(choice('6.50-D', 'سُخّن فلز في الهواء فزادت كتلته 25.2%، وسُخّنت كربونات الفلز نفسه فنقصت كتلتها 35.6%، وناتج التفاعلين واحد. ما الفلز؟', 'After heating a metal in air its mass increased by 25.2%. The carbonate of the same metal decomposed under heat with a 35.6% mass loss. The product of the two reactions is the same. Which is the metal?', 'النحاس Cu',
  [('الخارصين Zn', 'زيادة كتلة الخارصين عند أكسدته 24.5% وفقد ZnCO₃ 35.1% — قريب لكن لا يطابق الرقمين معًا.'), ('المغنيسيوم Mg', 'زيادة كتلة Mg عند أكسدته 66.7%.'), ('الحديد Fe', 'لا يطابق: FeO يعطي زيادة 28.6%.')],
  'الناتج MO: $\\dfrac{A + 16}{A} = 1.252$ فـ $A = 63.5$ (النحاس). وللتحقق: $\\dfrac{M(\\text{CuO})}{M(\\text{CuCO}_3)} = \\dfrac{79.5}{123.5} = 0.644$، أي فقد 35.6%.', diff='صعب'))
write('../questions/1-6.json', 'الصيغة الأولية', L6)

# ======================= الدرس 7: الصيغة الجزيئية =======================
def mf(ref, ar, en, corr, wrong, expl, diff='متوسط'):
    L7.append(choice(ref, ar, en, corr, wrong, expl, diff=diff))
mf('7.51-A', 'مركب يحتوي 85.71% كربونًا و14.29% هيدروجين بالكتلة، وكتلته المولية 42 g/mol. ما صيغته الجزيئية؟', 'A compound contains 85.71% carbon and 14.29% hydrogen by mass. What is the molecular formula if its molar mass is 42 g/mol?', 'C₃H₆',
  [('CH₂', 'هذه الصيغة الأولية؛ كتلتها 14 وكتلة المركب 42 = 3 × 14.'), ('C₂H₄', 'كتلته المولية 28 لا 42.'), ('C₃H₈', 'نسبة الكربون فيه 81.8% وكتلته 44.')],
  'في 100 g: $n(\\text{C}) = 85.71/12 = 7.14$، و$n(\\text{H}) = 14.29$؛ النسبة $1 : 2$ فالصيغة الأولية CH₂ ($M = 14$)، و$42/14 = 3$؛ فالصيغة الجزيئية C₃H₆.')
mf('7.51-B', 'ما الصيغة الجزيئية لهيدروكربون كتلته المولية 536 g/mol ويحتوي 89.55% كربونًا؟', 'What is the molecular formula of the hydrocarbon whose molar mass is 536 g/mol and contains 89.55% carbon?', 'C₄₀H₅₆',
  [('C₄₀H₈₂', 'هذه صيغة ألكان مشبع؛ كتلتها 562.'), ('C₂₀H₂₈', 'كتلتها 268، نصف الكتلة المولية المعطاة.'), ('C₄₄H₈', 'كتلة الهيدروجين 56 g لا 8 g.')],
  'كتلة الكربون في 1 mol $= 0.8955\\times536 = 480\\ \\text{g}$، أي $480/12 = 40$ ذرة؛ والهيدروجين $536 - 480 = 56$ ذرة: C₄₀H₅₆ (الكاروتين).', diff='صعب')
mf('7.51-C', 'مركب كربوني يحتوي أكسجينًا كتلته المولية 74 g/mol، وفيه 48.65% كربون، والباقي أكسجين وهيدروجين. ما صيغته الجزيئية؟', 'The molar mass of a carbon compound containing oxygen is 74 g/mol; it contains 48.65% carbon, and oxygen and hydrogen. What is the molecular formula?', 'C₃H₆O₂',
  [('C₄H₁₀O', 'نسبة الكربون فيه 64.9%.'), ('C₃H₆O', 'كتلته المولية 58 لا 74.'), ('C₂H₂O₃', 'نسبة الكربون فيه 32.4%.')],
  'الكربون $= 0.4865\\times74 = 36\\ \\text{g}$، أي 3 ذرات؛ والباقي $74 - 36 = 38\\ \\text{g}$ للأكسجين والهيدروجين: بذرتي أكسجين (32) يبقى 6 للهيدروجين؛ فالصيغة C₃H₆O₂.', diff='صعب')
mf('7.52-A', 'مركب من الهيدروجين والكربون، كتلة 100.0 cm³ منه في الظروف القياسية 0.2290 g. ما صيغته الجزيئية؟', 'What is the molecular formula of the compound that contains hydrogen and carbon, if 100.0 cm³ of it weighs 0.2290 g in standard state?', 'C₄H₈',
  [('C₄H₁₀', 'كتلته المولية 58 لا 56.'), ('C₃H₆', 'كتلته المولية 42.'), ('C₂H₄', 'كتلته المولية 28.')],
  '$n = 0.1000/24.5 = 4.08\\times10^{-3}\\ \\text{mol}$، فـ $M = 0.2290/4.08\\times10^{-3} = 56.1\\ \\text{g/mol}$؛ والهيدروكربون الذي كتلته 56 هو C₄H₈.')
mf('7.53-A', 'ما الصيغة الجزيئية لمركب يحتوي 18.18% هيدروجين و81.82% كربونًا، وكثافته النسبية بالنسبة إلى ثاني أكسيد الكربون 1.000؟', 'What is the molecular formula of the compound that contains 18.18% hydrogen and 81.82% carbon, and its relative density referred to carbon dioxide is 1.000?', 'C₃H₈',
  [('C₃H₆', 'كتلته المولية 42 لا 44.'), ('CO₂', 'المركب هيدروكربون لا يحتوي أكسجينًا، وإن تساوت الكتلتان.'), ('C₂H₆', 'كتلته المولية 30.')],
  '$M = 1.000\\times44 = 44\\ \\text{g/mol}$؛ الكربون $= 0.8182\\times44 = 36$ (3 ذرات)، والهيدروجين $= 8$؛ فالصيغة C₃H₈.')
mf('7.53-B', 'ما الصيغة الجزيئية لغاز هيدروكربوني يحتوي 7.7% هيدروجين و92.3% كربونًا، وكثافته النسبية بالنسبة إلى الأكسجين 0.8125؟', 'What is the molecular formula of the hydrocarbon gas that contains 7.7% hydrogen and 92.3% carbon, and its relative density referred to oxygen is 0.8125?', 'C₂H₂',
  [('C₆H₆', 'صيغته الأولية CH أيضًا، لكن كتلته المولية 78 لا 26.'), ('CH', 'هذه الصيغة الأولية (13 g/mol).'), ('C₂H₄', 'كتلته المولية 28 ونسبة الكربون 85.7%.')],
  'الصيغة الأولية CH ($M = 13$)، والكتلة المولية $= 0.8125\\times32 = 26$؛ $26/13 = 2$، فالصيغة C₂H₂ (الإيثاين).')
mf('7.53-C', 'مركب غازي النسبة فيه بين كتلتي النيتروجين والأكسجين 7 : 16، وكثافته النسبية بالنسبة إلى الهواء 3.17. ما صيغته؟', 'In a gaseous compound the mass ratio of nitrogen and oxygen is 7 : 16; its relative density referred to air is 3.17 at the given temperature and pressure. What is the formula?', 'N₂O₄',
  [('NO₂', 'هذه الصيغة الأولية (46)، والكتلة المولية 92.'), ('N₂O₅', 'النسبة الكتلية فيه 28 : 80 = 7 : 20.'), ('N₇O₁₆', 'عوملت نسبة الكتل على أنها نسبة ذرات.')],
  '$n(\\text{N}) : n(\\text{O}) = 7/14 : 16/16 = 1 : 2$ فالصيغة الأولية NO₂ (46)، و$M = 3.17\\times29 = 92$؛ فالصيغة N₂O₄.', diff='صعب')
mf('7.54-A', 'كتلة هيدروكربون مشبع مفتوح السلسلة المولية 170 g/mol. ما صيغته الجزيئية؟', 'The molar mass of a saturated, open-chain hydrocarbon is 170 g/mol. What is the molecular formula?', 'C₁₂H₂₆',
  [('C₁₂H₂₄', 'هذه صيغة ألكين أو ألكان حلقي (168)، لا مشبع مفتوح.'), ('C₁₄H₂', 'لا تمثل هيدروكربونًا مشبعًا.'), ('C₁₁H₃₈', 'عدد الهيدروجين أكبر من 2n + 2.')],
  'الألكانات CₙH₂ₙ₊₂: $14n + 2 = 170$ فـ $n = 12$؛ والصيغة C₁₂H₂₆.', diff='سهل')
mf('7.54-B', 'الكثافة النسبية لبخار حمض كربوكسيلي بالنسبة إلى الأكسجين 2.8750 (عند درجة حرارة تتحد فيها الجزيئات كلها تقريبًا في ثنائيات). ما صيغة الحمض؟', 'The relative density of a carboxylic acid vapor referred to oxygen is 2.8750 (at a temperature where practically all molecules form dimers). What is the formula of the acid?', 'HCOOH',
  [('CH₃COOH', 'كتلته المولية 60؛ والكتلة المحسوبة للثنائي 92 فللأحادي 46.'), ('C₃H₇COOH', 'هذه كتلة 88 قريبة من 92، لكن البخار ثنائيات فيُقسم على 2.'), ('(COOH)₂', 'حمض ثنائي الكربوكسيل كتلته 90، والمطلوب أحادي كتلته 46.')],
  'كتلة الثنائي $= 2.8750\\times32 = 92\\ \\text{g/mol}$، فكتلة الجزيء المفرد 46: حمض الفورميك HCOOH.', diff='صعب')
mf('7.54-C', 'الكتلة المولية لكحول أحادي الهيدروكسيل مشبع 88 g/mol. ما الكحول؟', 'The molar mass of a monohydric, saturated alcohol is 88 g/mol. Which is the alcohol?', 'C₅H₁₁OH',
  [('C₄H₉OH', 'كتلته المولية 74.'), ('C₆H₁₃OH', 'كتلته المولية 102.'), ('C₅H₁₀(OH)₂', 'هذا كحول ثنائي الهيدروكسيل (104).')],
  'CₙH₂ₙ₊₁OH: $14n + 18 = 88$ فـ $n = 5$: البنتانول C₅H₁₁OH.', diff='سهل')
mf('7.55-A', 'كم ذرة كلور في مشتق الميثان الكلوري الذي يحتوي 89.1% كلورًا بالكتلة؟', 'How many chlorine atoms does the chlorine derivative of methane contain whose halogen content is 89.1%?', '3 (CHCl₃)',
  [('2 (CH₂Cl₂)', 'نسبة الكلور فيه 83.5%.'), ('4 (CCl₄)', 'نسبة الكلور فيه 92.2%.'), ('1 (CH₃Cl)', 'نسبة الكلور فيه 70.3%.')],
  'CH₄₋ₓClₓ: $\\dfrac{35.5x}{16 + 34.5x} = 0.891$، فـ $x = 3$: CHCl₃ (35.5×3/119.5 = 89.1%).')
mf('7.55-B', 'كم ذرة كلور في مشتق الميثان الكلوري الذي كثافة بخاره النسبية بالنسبة إلى النيتروجين 1.80؟', 'How many chlorine atoms does the chlorine derivative of methane contain whose vapor’s relative density referred to nitrogen is 1.80?', '1 (CH₃Cl)',
  [('2 (CH₂Cl₂)', 'كتلته المولية 85.'), ('3 (CHCl₃)', 'كتلته المولية 119.5.'), ('4 (CCl₄)', 'كتلته المولية 154.')],
  '$M = 1.80\\times28 = 50.4\\ \\text{g/mol}$، وهي كتلة CH₃Cl (50.5)؛ فيه ذرة كلور واحدة.', diff='سهل')
mf('7.56-A', 'كحول أحادي الهيدروكسيل مشبع يحتوي 26.7% أكسجينًا بالكتلة. ما الكحول؟', 'A monohydric, saturated alcohol contains 26.7% oxygen. Which is the alcohol?', 'C₃H₇OH',
  [('C₂H₅OH', 'نسبة الأكسجين فيه 34.8%.'), ('C₄H₉OH', 'نسبة الأكسجين فيه 21.6%.'), ('CH₃OH', 'نسبة الأكسجين فيه 50.0%.')],
  'في الجزيء ذرة أكسجين واحدة: $M = 16/0.267 = 60\\ \\text{g/mol}$، و$14n + 18 = 60$ فـ $n = 3$: البروبانول C₃H₇OH.')
mf('7.56-B', 'حمض كربوكسيلي ثنائي البروتون مشبع يحتوي 61.5% أكسجينًا بالكتلة. ما المركب؟', 'A diprotic, saturated carboxylic acid contains 61.5% oxygen. Which is the compound?', 'HOOC–CH₂–COOH',
  [('HOOC–COOH', 'نسبة الأكسجين في حمض الأكساليك 71.1%.'), ('HOOC–(CH₂)₂–COOH', 'نسبة الأكسجين فيه 54.2%.'), ('CH₃COOH', 'حمض أحادي البروتون، ونسبة الأكسجين فيه 53.3%.')],
  'في الحمض أربع ذرات أكسجين (مجموعتا COOH): $M = 64/0.615 = 104\\ \\text{g/mol}$؛ وCₙH₂ₙ(COOH)₂: $14n + 90 = 104$ فـ $n = 1$: حمض المالونيك HOOC–CH₂–COOH.', diff='صعب')
write('../questions/1-7.json', 'الصيغة الجزيئية', L7)
