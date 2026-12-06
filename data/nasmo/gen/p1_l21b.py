# تكملة الدرس 21 (152–157) من المرجع؛ يُنفَّذ من داخل p1_l21.py
VS = 24.5
g = sig
two = lambda a, la, b, lb: f'{la}: {a} · {lb}: {b}'
def nq(ref, ar, en, ans, unit, w, expl, **k):
    L.append(NQ(ref, ar, en, ans, unit, w, expl, **k))
n = 8.5*0.95/40
nq('21.152-A', 'يتفاعل 8.50 g من الكالسيوم يحتوي 5.00% بالكتلة من شائبة أكسيد مع حمض الهيدروكلوريك. كم cm³ من الهيدروجين ينطلق في الظروف القياسية؟ (Ca + 2 HCl → CaCl₂ + H₂، والأكسيد لا يطلق غازًا)', '8.50 g calcium containing 5.00 w/w% oxide impurity reacts with hydrochloric acid. How many cm³ hydrogen gas in standard state evolves?', n*VS*1000, 'cm³',
  [(8.5/40*VS*1000, 'أُهملت الشائبة (عومل الكالسيوم كأنه نقي).'), (8.5*0.05/40*VS*1000, 'استُعملت نسبة الشائبة بدل نسبة الفلز.'), (n*22.41*1000, 'استُعمل الحجم المولاري للظروف العادية.')],
  f'الكالسيوم الفعلي $= 0.950\\times8.50 = 8.08\\ \\text{{g}} = {g(n)}\\ \\text{{mol}} = n(\\text{{H}}_2)$، وحجمه $= {g(n)}\\times24.5 = {g(n*VS)}\\ \\text{{dm}}^3 = {g(n*VS*1000)}\\ \\text{{cm}}^3$.')
n = 15*0.8/64
nq('21.152-B', 'ما حجم الغاز المنطلق في الظروف العادية (0 °C) من 15.0 g من كربيد الكالسيوم نقاوته 80% بالكتلة؟ (CaC₂ + 2 H₂O → Ca(OH)₂ + C₂H₂)', 'What volume of gas in normal state evolves from 15.0 g calcium carbide of 80 w/w% purity?', n*22.41, 'dm³',
  [(15/64*22.41, 'أُهملت النقاوة.'), (n*VS, 'استُعمل الحجم المولاري للظروف القياسية بدل العادية.'), (15*0.2/64*22.41, 'استُعملت نسبة الشوائب.')],
  f'الكربيد النقي $= 0.80\\times15.0 = 12.0\\ \\text{{g}} = {g(n)}\\ \\text{{mol}} = n(\\text{{C}}_2\\text{{H}}_2)$، وحجمه $= {g(n)}\\times22.41 = {g(n*22.41)}\\ \\text{{dm}}^3$.')
n = 850/120*2
nq('21.152-C', 'ما حجم غاز ثاني أكسيد الكبريت الناتج في الظروف القياسية من 1.00 kg من البيريت FeS₂ نقاوته 85% بالكتلة؟ (4 FeS₂ + 11 O₂ → 2 Fe₂O₃ + 8 SO₂)', 'What volume of sulfur dioxide gas in standard state evolves from 1.00 kg pyrite of 85 w/w% purity? (4 FeS₂ + 11 O₂ → 2 Fe₂O₃ + 8 SO₂)', n*VS, 'dm³',
  [(n/2*VS, 'عُدّت نسبة SO₂ إلى FeS₂ 1 : 1.'), (1000/120*2*VS, 'أُهملت النقاوة.'), (n*22.41, 'استُعمل الحجم المولاري للظروف العادية.')],
  f'FeS₂ النقي $850\\ \\text{{g}} = 7.08\\ \\text{{mol}}$، و$n(\\text{{SO}}_2) = 2\\times7.08 = 14.2\\ \\text{{mol}}$، وحجمه $= {g(n*VS)}\\ \\text{{dm}}^3$.')
L.append(choice('21.153-A', 'ما حجم الهيدروجين الذي يُخلط مع 1 m³ من النيتروجين في الظروف نفسها، وما حجم الأمونيا المتكونة، إذا كانت المتفاعلات بالنسب الحسابية والمردود 95%؟ (N₂ + 3 H₂ → 2 NH₃)', 'What volume of hydrogen gas should be mixed with 1 m³ nitrogen gas in the same state and what is the volume of ammonia formed if the reactants are in stoichiometric proportion and the yield is 95%? (N₂ + 3 H₂ → 2 NH₃)',
  two('3 m³', 'H₂', '1.9 m³', 'NH₃'), [(two('3 m³', 'H₂', '2 m³', 'NH₃'), 'هذا الحجم النظري؛ لم يُضرب في المردود.'), (two('2.85 m³', 'H₂', '1.9 m³', 'NH₃'), 'ضُرب حجم المتفاعل في المردود؛ المتفاعلات تُخلط بالنسب الكاملة.'), (two('3 m³', 'H₂', '0.95 m³', 'NH₃'), 'عُدّت نسبة NH₃ إلى N₂ 1 : 1.')],
  'حسب قانون أفوجادرو: $V(\\text{H}_2) = 3\\ \\text{m}^3$، و$V(\\text{NH}_3)$ النظري $2\\ \\text{m}^3$، والفعلي $= 0.95\\times2 = 1.9\\ \\text{m}^3$.', level='تطبيق', kind='حساب'))
L.append(choice('21.153-B', 'ما حجم الأسيتيلين والهيدروجين الناتجين من التحلل الحراري لـ 800 dm³ من الميثان إذا كانت نسبة التحول 70%؟ (2 CH₄ → C₂H₂ + 3 H₂)', 'What volume of acetylene and hydrogen do we get if the conversion of the pyrolysis of 800 dm³ methane is 70%? (2 CH₄ → C₂H₂ + 3 H₂)',
  two('280 dm³', 'C₂H₂', '840 dm³', 'H₂'), [(two('400 dm³', 'C₂H₂', '1200 dm³', 'H₂'), 'لم يُضرب في نسبة التحول.'), (two('560 dm³', 'C₂H₂', '1680 dm³', 'H₂'), 'لم يُقسم على 2 (كل 2 CH₄ تعطي C₂H₂ واحدًا).'), (two('280 dm³', 'C₂H₂', '420 dm³', 'H₂'), 'عُدّت نسبة H₂ إلى CH₄ 3 : 4.')],
  'يتحول $0.70\\times800 = 560\\ \\text{dm}^3$ من الميثان، فيعطي $560/2 = 280\\ \\text{dm}^3$ C₂H₂ و$560\\times3/2 = 840\\ \\text{dm}^3$ H₂.', level='تطبيق', kind='حساب'))
n = 1000/46
L.append(choice('21.154-A', 'ما كتلة حمض الإيثانويك التي تُخلط مع 1.00 kg من الإيثانول (بالنسب الحسابية)، وما كتلة إيثانوات الإيثيل المتكونة إذا كانت نسبة التحول 66.7%؟ (CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O)', 'What mass of acetic acid should be mixed with 1.00 kg ethanol (in stoichiometric proportion) and what mass of ethyl acetate is formed if the conversion is 66.7%?',
  two(f'{g(n*60/1000)} kg', 'CH₃COOH', f'{g(n*0.667*88/1000)} kg', 'الإستر'), [(two(f'{g(n*0.667*60/1000)} kg', 'CH₃COOH', f'{g(n*0.667*88/1000)} kg', 'الإستر'), 'ضُرب الحمض في نسبة التحول؛ يُخلط بالنسبة الكاملة.'), (two(f'{g(n*60/1000)} kg', 'CH₃COOH', f'{g(n*88/1000)} kg', 'الإستر'), 'لم يُضرب الإستر في نسبة التحول.'), (two('1.00 kg', 'CH₃COOH', '0.667 kg', 'الإستر'), 'عُدّت الكتل متساوية بدل كميات المادة.')],
  f'$n(\\text{{C}}_2\\text{{H}}_5\\text{{OH}}) = 1000/46 = {g(n)}\\ \\text{{mol}}$: الحمض ${g(n)}\\times60 = {g(n*60)}\\ \\text{{g}}$، والإستر $0.667\\times{g(n)}\\times88 = {g(n*0.667*88)}\\ \\text{{g}}$.', level='تطبيق', kind='حساب'))
nq('21.154-B', 'أُذيب 0.500 kg من الفضة في حمض النيتريك المركز، ثم بُخّر المحلول ورُشّحت نترات الفضة المترسبة. ما كتلة الملح إذا كان المردود 93%؟', '0.500 kg silver is dissolved in concentrated nitric acid, then by evaporating the solution the deposited silver nitrate is filtered. What is the mass of the salt if the yield is 93%?', 500/108*170*0.93, 'g',
  [(500/108*170, 'لم يُضرب في المردود.'), (500*0.93, 'عُدّت كتلة الملح مساوية لكتلة الفضة.'), (500/108*170/0.93, 'قُسم على المردود بدل الضرب.')],
  f'$n(\\text{{Ag}}) = 500/108 = {g(500/108)}\\ \\text{{mol}} = n(\\text{{AgNO}}_3)$ نظريًا، والكتلة الفعلية $= 0.93\\times{g(500/108)}\\times170 = {g(500/108*170*0.93)}\\ \\text{{g}}$.')
n = 2/22.41
nq('21.155-A', 'ما كتلة كربيد الكالسيوم نقاوته 90% التي تتفاعل مع الماء إذا احتجنا 2.000 dm³ من الأسيتيلين في الظروف العادية؟ (CaC₂ + 2 H₂O → Ca(OH)₂ + C₂H₂)', 'What mass of calcium carbide of 90% purity should be reacted with water if we need 2.000 dm³ acetylene in normal state?', n*64/0.9, 'g',
  [(n*64, 'هذه كتلة الكربيد النقي.'), (n*64*0.9, 'ضُرب في النقاوة بدل القسمة عليها.'), (2/VS*64/0.9, 'استُعمل الحجم المولاري للظروف القياسية.')],
  f'$n(\\text{{C}}_2\\text{{H}}_2) = 2.000/22.41 = {g(n)}\\ \\text{{mol}}$ أي ${g(n*64)}\\ \\text{{g}}$ CaC₂ نقي، والعينة $= {g(n*64)}/0.90 = {g(n*64/0.9)}\\ \\text{{g}}$.')
v = 0.25/VS*46/0.789/0.96
nq('21.155-B', 'ما حجم الكحول المطلق الذي نسبة الإيثانول فيه 96% بالحجم اللازم لإنتاج 250 cm³ من الإيثيلين في الظروف القياسية؟ (C₂H₅OH → C₂H₄ + H₂O، وكثافة الإيثانول 0.789 g/cm³)', 'What volume of 96 V/V% absolute alcohol is needed to produce 250 cm³ ethylene in standard state? (ρ(ethanol) = 0.789 g/cm³)', v, 'cm³',
  [(0.25/VS*46/0.789, 'هذا حجم الإيثانول النقي.'), (0.25/VS*46/0.96, 'أُهملت الكثافة (عوملت الكتلة كأنها حجم).'), (0.25/VS*46/0.789*0.96, 'ضُرب في 0.96 بدل القسمة.')],
  f'$n(\\text{{C}}_2\\text{{H}}_4) = 0.250/24.5 = {g(0.25/VS)}\\ \\text{{mol}}$ = الإيثانول، كتلته ${g(0.25/VS*46)}\\ \\text{{g}}$ وحجمه ${g(0.25/VS*46/0.789)}\\ \\text{{cm}}^3$، ومن الكحول 96%: ${g(v)}\\ \\text{{cm}}^3$.', diff='صعب')
mZn = 0.375/VS*65.4
nq('21.156-A', 'أُذيب 2.00 g من سبيكة خارصين–نحاس في حمض الهيدروكلوريك، فانطلق 375.0 cm³ من الهيدروجين في الظروف القياسية. ما النسبة المئوية بالكتلة للنحاس في السبيكة؟ (Zn + 2 HCl → ZnCl₂ + H₂، والنحاس لا يتفاعل، Zn = 65.4)', '2.00 g zinc–copper alloy is dissolved in hydrochloric acid. What is the w/w% of copper in the alloy if 375.0 cm³ hydrogen gas evolves in standard state? (Zn = 65.4)', (2 - mZn)/2*100, '%',
  [(mZn/2*100, 'هذه نسبة الخارصين.'), ((2 - 0.375/22.41*65.4)/2*100, 'استُعمل الحجم المولاري للظروف العادية.'), ((2 - 0.375/VS*63.5)/2*100, 'حُسب الغاز من النحاس بدل الخارصين.')],
  f'$n(\\text{{H}}_2) = 0.3750/24.5 = {g(0.375/VS)}\\ \\text{{mol}} = n(\\text{{Zn}})$، فـ $m(\\text{{Zn}}) = {g(mZn)}\\ \\text{{g}}$ والنحاس $= {g(2 - mZn)}\\ \\text{{g}}$ أي ${g((2 - mZn)/2*100)}\\%$.')
nq('21.156-B', 'أُذيب 1.00 g من مغنيسيوم مؤكسد جزئيًا في حمض الهيدروكلوريك، فانطلق 958.0 cm³ من الغاز في الظروف القياسية. ما النقاوة المئوية؟ (Mg + 2 HCl → MgCl₂ + H₂، وMgO لا يطلق غازًا)', '1.00 g partly oxidized magnesium is dissolved in hydrochloric acid. What is the purity in % if 958.0 cm³ gas evolves in standard state?', 0.958/VS*24*100, '%',
  [(0.958/22.41*24*100, 'استُعمل الحجم المولاري للظروف العادية.'), (100 - 0.958/VS*24*100, 'هذه نسبة الأكسيد.'), (0.958/VS*40*100, 'استُعملت الكتلة المولية لـ MgO.')],
  f'$n(\\text{{H}}_2) = 0.9580/24.5 = {g(0.958/VS)}\\ \\text{{mol}} = n(\\text{{Mg}})$، فالكتلة $= {g(0.958/VS*24)}\\ \\text{{g}}$ والنقاوة ${g(0.958/VS*24*100)}\\%$.')
mAg = 2.52/143.5*108
nq('21.156-C', 'أُذيب 2.00 g من فضة ملوثة بالنحاس في حمض النيتريك المركز، ثم أُضيف حمض الهيدروكلوريك فترسب 2.52 g من كلوريد الفضة. ما النسبة المئوية بالكتلة للنحاس في العينة؟', '2.00 g silver contaminated with copper is dissolved in concentrated nitric acid, then by adding hydrochloric acid 2.52 g silver chloride precipitates. What is the w/w% of copper contamination in our sample?', (2 - mAg)/2*100, '%',
  [(mAg/2*100, 'هذه نسبة الفضة.'), ((2.52 - 2)/2*100, 'طُرحت كتلة العينة من كتلة الراسب مباشرة.'), ((2 - 2.52/143.5*63.5)/2*100, 'حُسب الراسب كأنه يحوي النحاس.')],
  f'$n(\\text{{AgCl}}) = 2.52/143.5 = {g(2.52/143.5)}\\ \\text{{mol}} = n(\\text{{Ag}})$، فالفضة ${g(mAg)}\\ \\text{{g}}$ والنحاس ${g(2 - mAg)}\\ \\text{{g}}$ أي ${g((2 - mAg)/2*100)}\\%$.')
nE = 1000/22.41/2/2
nq('21.157-A', 'من التحلل الحراري لـ 1.000 m³ من الميثان في الظروف العادية تكوّن الأسيتيلين؛ حُوّل نصفه إلى إيثانول والنصف الآخر إلى حمض الإيثانويك، ثم تفاعل الناتجان فأعطيا 283.0 g من إيثانوات الإيثيل. ما المردود المئوي للعملية كلها؟', 'By the pyrolysis of 1.000 m³ methane in normal state acetylene was formed; from one half of it ethanol, from the other half acetic acid was produced. The reaction between these two products gave 283.0 g ethyl acetate. What is the yield percentage for the whole process series?', 283/(nE*88)*100, '%',
  [(283/(2*nE*88)*100, 'أُهمل أن نصف الأسيتيلين فقط يعطي كل مكوّن.'), (283/(nE*2*88)*100*2 if False else 283/(1000/VS/4*88)*100, 'استُعمل الحجم المولاري للظروف القياسية.'), (283/(nE*60)*100, 'استُعملت الكتلة المولية للحمض بدل الإستر.')],
  f'$n(\\text{{CH}}_4) = 1000/22.41 = 44.6\\ \\text{{mol}}$ → C₂H₂ $22.3\\ \\text{{mol}}$؛ نصفه إيثانول ونصفه حمض ($11.2\\ \\text{{mol}}$ لكل منهما)، فالإستر النظري $11.2\\ \\text{{mol}}$ أي ${g(nE*88)}\\ \\text{{g}}$، والمردود $= 283.0/{g(nE*88)}\\times100 = {g(283/(nE*88)*100)}\\%$.', level='تحليل', diff='صعب')
th = 1/27*408
nq('21.157-C', 'عند تكوين يوديد الألومنيوم من 1.00 g من الألومنيوم ويود فائض، تسامى اليود وجزء من الناتج، فحصلنا على 9.82 g من يوديد الألومنيوم. ما المردود المئوي؟ (2 Al + 3 I₂ → 2 AlI₃)', 'During the formation of aluminium iodide from 1.00 g aluminium and excess iodine a certain part of the product and the iodine sublimated. We got 9.82 g aluminium iodide. What is the yield percentage? (2 Al + 3 I₂ → 2 AlI₃)', 9.82/th*100, '%',
  [(9.82/(th*1.5)*100, 'عُدّت نسبة AlI₃ إلى Al 3 : 2.'), (9.82/(1/27*154)*100, 'حُسبت الكتلة المولية لـ AlI₃ بيود واحد (154).'), (1/9.82*100, 'قُسمت كتلة الألومنيوم على كتلة الناتج.')],
  f'$n(\\text{{Al}}) = 1.00/27 = 0.0370\\ \\text{{mol}} = n(\\text{{AlI}}_3)$، والكتلة النظرية $= 0.0370\\times408 = {g(th)}\\ \\text{{g}}$، فالمردود $= 9.82/{g(th)}\\times100 = {g(9.82/th*100)}\\%$.')
