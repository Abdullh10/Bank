-- برنامج «نسمو» (1/1) — يولَّد بـ node scripts/build-nasmo-seed.js؛ لا تعدّله يدويًا.
-- يتطلب تنفيذ supabase/nasmo-2026-12-06.sql (أو schema.sql) أولًا. آمن للتكرار.
begin;
insert into public.chapters (id, course_id, number, title, description) values (601, 6, 1, 'الكيمياء الأساسية', 'I. Basic chemistry · How to Get an A in Chemistry? — Attila Villányi')
on conflict (id) do update set title = excluded.title, description = excluded.description;
insert into public.lessons (id, chapter_id, number, title, summary) values (60101, 601, 1, 'كمية المادة (المول)', 'Amount of substance')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6010101, 60101, 'N-P01-L01', 1, 'أسئلة الدرس: كمية المادة (المول)', 'أسئلة الدرس: كمية المادة (المول)', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60102, 601, 2, 'الكثافة', 'Density')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6010201, 60102, 'N-P01-L02', 1, 'أسئلة الدرس: الكثافة', 'أسئلة الدرس: الكثافة', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60103, 601, 3, 'قانون أفوجادرو', 'Avogadro’s law')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6010301, 60103, 'N-P01-L03', 1, 'أسئلة الدرس: قانون أفوجادرو', 'أسئلة الدرس: قانون أفوجادرو', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60104, 601, 4, 'الحجم المولاري للغازات', 'Molar volume of gases')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6010401, 60104, 'N-P01-L04', 1, 'أسئلة الدرس: الحجم المولاري للغازات', 'أسئلة الدرس: الحجم المولاري للغازات', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60105, 601, 5, 'الكثافة النسبية للغازات', 'Relative density of gases')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6010501, 60105, 'N-P01-L05', 1, 'أسئلة الدرس: الكثافة النسبية للغازات', 'أسئلة الدرس: الكثافة النسبية للغازات', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60106, 601, 6, 'الصيغة الأولية', 'The empirical formula')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6010601, 60106, 'N-P01-L06', 1, 'أسئلة الدرس: الصيغة الأولية', 'أسئلة الدرس: الصيغة الأولية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60107, 601, 7, 'الصيغة الجزيئية', 'The molecular formula')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6010701, 60107, 'N-P01-L07', 1, 'أسئلة الدرس: الصيغة الجزيئية', 'أسئلة الدرس: الصيغة الجزيئية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60108, 601, 8, 'تركيب المحاليل: النسبة المئوية بالكتلة', 'Composition of solutions: percentage by mass')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6010801, 60108, 'N-P01-L08', 1, 'أسئلة الدرس: تركيب المحاليل: النسبة المئوية بالكتلة', 'أسئلة الدرس: تركيب المحاليل: النسبة المئوية بالكتلة', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60109, 601, 9, 'تركيب المحاليل: النسبة المئوية بكمية المادة', 'Composition of solutions: percentage by amount of substance')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6010901, 60109, 'N-P01-L09', 1, 'أسئلة الدرس: تركيب المحاليل: النسبة المئوية بكمية المادة', 'أسئلة الدرس: تركيب المحاليل: النسبة المئوية بكمية المادة', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60110, 601, 10, 'تركيب المحاليل: النسبة المئوية بالحجم', 'Composition of solutions: percentage by volume')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6011001, 60110, 'N-P01-L10', 1, 'أسئلة الدرس: تركيب المحاليل: النسبة المئوية بالحجم', 'أسئلة الدرس: تركيب المحاليل: النسبة المئوية بالحجم', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60111, 601, 11, 'تركيب المحاليل: المولارية والتركيز الكتلي', 'Composition of solutions: molarity and mass concentration')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6011101, 60111, 'N-P01-L11', 1, 'أسئلة الدرس: تركيب المحاليل: المولارية والتركيز الكتلي', 'أسئلة الدرس: تركيب المحاليل: المولارية والتركيز الكتلي', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60112, 601, 12, 'اختبر نفسك I', 'Check yourself I')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6011201, 60112, 'N-P01-L12', 1, 'أسئلة الدرس: اختبر نفسك I', 'أسئلة الدرس: اختبر نفسك I', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60113, 601, 13, 'تفسير بيانات التركيز والتحويل بينها', 'Interpreting and transforming different concentration data')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6011301, 60113, 'N-P01-L13', 1, 'أسئلة الدرس: تفسير بيانات التركيز والتحويل بينها', 'أسئلة الدرس: تفسير بيانات التركيز والتحويل بينها', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60114, 601, 14, 'المحاليل المشبعة: الذائبية', 'Saturated solutions: solubility')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6011401, 60114, 'N-P01-L14', 1, 'أسئلة الدرس: المحاليل المشبعة: الذائبية', 'أسئلة الدرس: المحاليل المشبعة: الذائبية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60115, 601, 15, 'خلط المحاليل', 'Mixing of solutions')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6011501, 60115, 'N-P01-L15', 1, 'أسئلة الدرس: خلط المحاليل', 'أسئلة الدرس: خلط المحاليل', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60116, 601, 16, 'تحضير المحاليل المخففة من المركزة', 'Preparation of diluted solutions from concentrated solutions')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6011601, 60116, 'N-P01-L16', 1, 'أسئلة الدرس: تحضير المحاليل المخففة من المركزة', 'أسئلة الدرس: تحضير المحاليل المخففة من المركزة', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60117, 601, 17, 'أثر درجة الحرارة في الذائبية', 'The effect of temperature change on solubility')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6011701, 60117, 'N-P01-L17', 1, 'أسئلة الدرس: أثر درجة الحرارة في الذائبية', 'أسئلة الدرس: أثر درجة الحرارة في الذائبية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60118, 601, 18, 'الحسابات الكيميائية بالمعادلات I', 'The use of chemical equations in stoichiometric calculations I')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6011801, 60118, 'N-P01-L18', 1, 'أسئلة الدرس: الحسابات الكيميائية بالمعادلات I', 'أسئلة الدرس: الحسابات الكيميائية بالمعادلات I', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60119, 601, 19, 'الحسابات الكيميائية بالمعادلات II', 'The use of chemical equations in stoichiometric calculations II')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6011901, 60119, 'N-P01-L19', 1, 'أسئلة الدرس: الحسابات الكيميائية بالمعادلات II', 'أسئلة الدرس: الحسابات الكيميائية بالمعادلات II', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60120, 601, 20, 'الحسابات الكيميائية بالمعادلات III (تفاعلات الغازات)', 'Stoichiometric calculations III (gas reactions)')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6012001, 60120, 'N-P01-L20', 1, 'أسئلة الدرس: الحسابات الكيميائية بالمعادلات III (تفاعلات الغازات)', 'أسئلة الدرس: الحسابات الكيميائية بالمعادلات III (تفاعلات الغازات)', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60121, 601, 21, 'النقاوة والمردود', 'Purity, Yield')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6012101, 60121, 'N-P01-L21', 1, 'أسئلة الدرس: النقاوة والمردود', 'أسئلة الدرس: النقاوة والمردود', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60122, 601, 22, 'المعادلات الكيميائية الحرارية: حرارة التفاعل', 'Thermochemical equations — Heat of reaction')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6012201, 60122, 'N-P01-L22', 1, 'أسئلة الدرس: المعادلات الكيميائية الحرارية: حرارة التفاعل', 'أسئلة الدرس: المعادلات الكيميائية الحرارية: حرارة التفاعل', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60123, 601, 23, 'التفاعلات العكسية: الاتزان الكيميائي I', 'Reversible reactions: chemical equilibrium I')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6012301, 60123, 'N-P01-L23', 1, 'أسئلة الدرس: التفاعلات العكسية: الاتزان الكيميائي I', 'أسئلة الدرس: التفاعلات العكسية: الاتزان الكيميائي I', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60124, 601, 24, 'الاتزان الكيميائي II', 'Chemical equilibrium II')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6012401, 60124, 'N-P01-L24', 1, 'أسئلة الدرس: الاتزان الكيميائي II', 'أسئلة الدرس: الاتزان الكيميائي II', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60125, 601, 25, 'اختبر نفسك II', 'Check yourself II')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6012501, 60125, 'N-P01-L25', 1, 'أسئلة الدرس: اختبر نفسك II', 'أسئلة الدرس: اختبر نفسك II', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60126, 601, 26, 'اختبر نفسك III', 'Check yourself III')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6012601, 60126, 'N-P01-L26', 1, 'أسئلة الدرس: اختبر نفسك III', 'أسئلة الدرس: اختبر نفسك III', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.chapters (id, course_id, number, title, description) values (602, 6, 2, 'مخاليط الغازات', 'II-A. Gas mixtures · How to Get an A in Chemistry? — Attila Villányi')
on conflict (id) do update set title = excluded.title, description = excluded.description;
insert into public.lessons (id, chapter_id, number, title, summary) values (60201, 602, 1, 'تركيب مخاليط الغازات', 'Composition of gas mixtures')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6020101, 60201, 'N-P02-L01', 1, 'أسئلة الدرس: تركيب مخاليط الغازات', 'أسئلة الدرس: تركيب مخاليط الغازات', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60202, 602, 2, 'مسائل مخاليط الغازات 1', 'Problems (gas mixtures) 2')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6020201, 60202, 'N-P02-L02', 1, 'أسئلة الدرس: مسائل مخاليط الغازات 1', 'أسئلة الدرس: مسائل مخاليط الغازات 1', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60203, 602, 3, 'مسائل مخاليط الغازات 2', 'Problems (gas mixtures) 3')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6020301, 60203, 'N-P02-L03', 1, 'أسئلة الدرس: مسائل مخاليط الغازات 2', 'أسئلة الدرس: مسائل مخاليط الغازات 2', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60204, 602, 4, 'مسائل مخاليط الغازات 3', 'Problems (gas mixtures) 4A')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6020401, 60204, 'N-P02-L04', 1, 'أسئلة الدرس: مسائل مخاليط الغازات 3', 'أسئلة الدرس: مسائل مخاليط الغازات 3', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60205, 602, 5, 'مخاليط الغازات العضوية 1', 'Problems (organic gas mixtures) 4B')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6020501, 60205, 'N-P02-L05', 1, 'أسئلة الدرس: مخاليط الغازات العضوية 1', 'أسئلة الدرس: مخاليط الغازات العضوية 1', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60206, 602, 6, 'مسائل مخاليط الغازات 4', 'Problems (gas mixtures) 5A')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6020601, 60206, 'N-P02-L06', 1, 'أسئلة الدرس: مسائل مخاليط الغازات 4', 'أسئلة الدرس: مسائل مخاليط الغازات 4', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60207, 602, 7, 'مخاليط الغازات العضوية 2', 'Problems (organic gas mixtures) 5B')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6020701, 60207, 'N-P02-L07', 1, 'أسئلة الدرس: مخاليط الغازات العضوية 2', 'أسئلة الدرس: مخاليط الغازات العضوية 2', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60208, 602, 8, 'مخاليط الغازات العضوية 3', 'Problems (organic gas mixtures) 6')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6020801, 60208, 'N-P02-L08', 1, 'أسئلة الدرس: مخاليط الغازات العضوية 3', 'أسئلة الدرس: مخاليط الغازات العضوية 3', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60209, 602, 9, 'اتزان الغازات', 'Gas equilibria')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6020901, 60209, 'N-P02-L09', 1, 'أسئلة الدرس: اتزان الغازات', 'أسئلة الدرس: اتزان الغازات', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60210, 602, 10, 'مسائل الغازات ومخاليطها', 'Problems (gases, gas mixtures)')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6021001, 60210, 'N-P02-L10', 1, 'أسئلة الدرس: مسائل الغازات ومخاليطها', 'أسئلة الدرس: مسائل الغازات ومخاليطها', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60211, 602, 11, 'اختبر نفسك IV', 'Check yourself IV')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6021101, 60211, 'N-P02-L11', 1, 'أسئلة الدرس: اختبر نفسك IV', 'أسئلة الدرس: اختبر نفسك IV', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60212, 602, 12, 'اختبر نفسك V', 'Check yourself V')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6021201, 60212, 'N-P02-L12', 1, 'أسئلة الدرس: اختبر نفسك V', 'أسئلة الدرس: اختبر نفسك V', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.chapters (id, course_id, number, title, description) values (603, 6, 3, 'صيغ المركبات العضوية', 'II-B. Formulae of organic compounds · How to Get an A in Chemistry? — Attila Villányi')
on conflict (id) do update set title = excluded.title, description = excluded.description;
insert into public.lessons (id, chapter_id, number, title, summary) values (60301, 603, 1, 'صيغ الهيدروكربونات ومشتقاتها الهالوجينية من النسب الكتلية', 'Formulae of hydrocarbons and halogen derivatives from mass composition')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6030101, 60301, 'N-P03-L01', 1, 'أسئلة الدرس: صيغ الهيدروكربونات ومشتقاتها الهالوجينية من النسب الكتلية', 'أسئلة الدرس: صيغ الهيدروكربونات ومشتقاتها الهالوجينية من النسب الكتلية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60302, 603, 2, 'صيغ الهيدروكربونات من تفاعلات الإضافة والاستبدال', 'Formulae of hydrocarbons from addition and substitution reactions')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6030201, 60302, 'N-P03-L02', 1, 'أسئلة الدرس: صيغ الهيدروكربونات من تفاعلات الإضافة والاستبدال', 'أسئلة الدرس: صيغ الهيدروكربونات من تفاعلات الإضافة والاستبدال', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60303, 603, 3, 'صيغ الهيدروكربونات من نواتج احتراقها', 'Formulae of hydrocarbons from combustion products')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6030301, 60303, 'N-P03-L03', 1, 'أسئلة الدرس: صيغ الهيدروكربونات من نواتج احتراقها', 'أسئلة الدرس: صيغ الهيدروكربونات من نواتج احتراقها', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60304, 603, 4, 'صيغ هيدروكربونات مجهولة درجة التشبع', 'Hydrocarbons of unknown saturation levels')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6030401, 60304, 'N-P03-L04', 1, 'أسئلة الدرس: صيغ هيدروكربونات مجهولة درجة التشبع', 'أسئلة الدرس: صيغ هيدروكربونات مجهولة درجة التشبع', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60305, 603, 5, 'صيغ الهيدروكربونات من كمية الأكسجين اللازمة لاحتراقها', 'Formulae from the amount of oxygen used for combustion')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6030501, 60305, 'N-P03-L05', 1, 'أسئلة الدرس: صيغ الهيدروكربونات من كمية الأكسجين اللازمة لاحتراقها', 'أسئلة الدرس: صيغ الهيدروكربونات من كمية الأكسجين اللازمة لاحتراقها', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60306, 603, 6, 'الاحتراق في الهواء I', 'Combustion in air I')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6030601, 60306, 'N-P03-L06', 1, 'أسئلة الدرس: الاحتراق في الهواء I', 'أسئلة الدرس: الاحتراق في الهواء I', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60307, 603, 7, 'الاحتراق في الهواء II', 'Combustion in air II')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6030701, 60307, 'N-P03-L07', 1, 'أسئلة الدرس: الاحتراق في الهواء II', 'أسئلة الدرس: الاحتراق في الهواء II', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60308, 603, 8, 'صيغ المركبات العضوية المحتوية على النيتروجين والأكسجين', 'Organic compounds containing nitrogen and oxygen')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6030801, 60308, 'N-P03-L08', 1, 'أسئلة الدرس: صيغ المركبات العضوية المحتوية على النيتروجين والأكسجين', 'أسئلة الدرس: صيغ المركبات العضوية المحتوية على النيتروجين والأكسجين', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60309, 603, 9, 'صيغ المركبات العضوية من تفاعلات مجموعاتها الوظيفية', 'Formulae from reactions of functional groups')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6030901, 60309, 'N-P03-L09', 1, 'أسئلة الدرس: صيغ المركبات العضوية من تفاعلات مجموعاتها الوظيفية', 'أسئلة الدرس: صيغ المركبات العضوية من تفاعلات مجموعاتها الوظيفية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60310, 603, 10, 'اختبر نفسك VI', 'Check yourself VI')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6031001, 60310, 'N-P03-L10', 1, 'أسئلة الدرس: اختبر نفسك VI', 'أسئلة الدرس: اختبر نفسك VI', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60311, 603, 11, 'اختبر نفسك VII', 'Check yourself VII')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6031101, 60311, 'N-P03-L11', 1, 'أسئلة الدرس: اختبر نفسك VII', 'أسئلة الدرس: اختبر نفسك VII', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.chapters (id, course_id, number, title, description) values (604, 6, 4, 'المخاليط', 'II-C. Mixtures · How to Get an A in Chemistry? — Attila Villányi')
on conflict (id) do update set title = excluded.title, description = excluded.description;
insert into public.lessons (id, chapter_id, number, title, summary) values (60401, 604, 1, 'مسائل عامة 1', 'General problems 1')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6040101, 60401, 'N-P04-L01', 1, 'أسئلة الدرس: مسائل عامة 1', 'أسئلة الدرس: مسائل عامة 1', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60402, 604, 2, 'مسائل عامة 2', 'General problems 2')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6040201, 60402, 'N-P04-L02', 1, 'أسئلة الدرس: مسائل عامة 2', 'أسئلة الدرس: مسائل عامة 2', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60403, 604, 3, 'مخاليط من مركبين: مركبات عضوية', 'Mixtures with two compounds: organic')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6040301, 60403, 'N-P04-L03', 1, 'أسئلة الدرس: مخاليط من مركبين: مركبات عضوية', 'أسئلة الدرس: مخاليط من مركبين: مركبات عضوية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60404, 604, 4, 'مخاليط من مركبين: مركبات غير عضوية', 'Mixtures with two compounds: inorganic')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6040401, 60404, 'N-P04-L04', 1, 'أسئلة الدرس: مخاليط من مركبين: مركبات غير عضوية', 'أسئلة الدرس: مخاليط من مركبين: مركبات غير عضوية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60405, 604, 5, 'مخاليط من أكثر من مركبين: مركبات عضوية', 'Mixtures with more than two compounds: organic')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6040501, 60405, 'N-P04-L05', 1, 'أسئلة الدرس: مخاليط من أكثر من مركبين: مركبات عضوية', 'أسئلة الدرس: مخاليط من أكثر من مركبين: مركبات عضوية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60406, 604, 6, 'مخاليط من أكثر من مركبين: مركبات غير عضوية', 'Mixtures with more than two compounds: inorganic')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6040601, 60406, 'N-P04-L06', 1, 'أسئلة الدرس: مخاليط من أكثر من مركبين: مركبات غير عضوية', 'أسئلة الدرس: مخاليط من أكثر من مركبين: مركبات غير عضوية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60407, 604, 7, 'مسائل المركبات غير العضوية', 'Problems (inorganic compounds)')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6040701, 60407, 'N-P04-L07', 1, 'أسئلة الدرس: مسائل المركبات غير العضوية', 'أسئلة الدرس: مسائل المركبات غير العضوية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60408, 604, 8, 'اختبر نفسك VIII', 'Check yourself VIII')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6040801, 60408, 'N-P04-L08', 1, 'أسئلة الدرس: اختبر نفسك VIII', 'أسئلة الدرس: اختبر نفسك VIII', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60409, 604, 9, 'اختبر نفسك IX', 'Check yourself IX')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6040901, 60409, 'N-P04-L09', 1, 'أسئلة الدرس: اختبر نفسك IX', 'أسئلة الدرس: اختبر نفسك IX', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.chapters (id, course_id, number, title, description) values (605, 6, 5, 'الكيمياء الحرارية', 'II-D. Thermochemistry · How to Get an A in Chemistry? — Attila Villányi')
on conflict (id) do update set title = excluded.title, description = excluded.description;
insert into public.lessons (id, chapter_id, number, title, summary) values (60501, 605, 1, 'حرارة التكوين', 'Heat of formation')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6050101, 60501, 'N-P05-L01', 1, 'أسئلة الدرس: حرارة التكوين', 'أسئلة الدرس: حرارة التكوين', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60502, 605, 2, 'حرارة التفاعل', 'Heat of reaction')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6050201, 60502, 'N-P05-L02', 1, 'أسئلة الدرس: حرارة التفاعل', 'أسئلة الدرس: حرارة التفاعل', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60503, 605, 3, 'حرارة التفاعل في المسائل الحسابية', 'Heat of reaction in stoichiometric problems')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6050301, 60503, 'N-P05-L03', 1, 'أسئلة الدرس: حرارة التفاعل في المسائل الحسابية', 'أسئلة الدرس: حرارة التفاعل في المسائل الحسابية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60504, 605, 4, 'العمليات الدورية', 'Cyclic processes')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6050401, 60504, 'N-P05-L04', 1, 'أسئلة الدرس: العمليات الدورية', 'أسئلة الدرس: العمليات الدورية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60505, 605, 5, 'اختبر نفسك X', 'Check yourself X')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6050501, 60505, 'N-P05-L05', 1, 'أسئلة الدرس: اختبر نفسك X', 'أسئلة الدرس: اختبر نفسك X', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60506, 605, 6, 'اختبر نفسك XI', 'Check yourself XI')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6050601, 60506, 'N-P05-L06', 1, 'أسئلة الدرس: اختبر نفسك XI', 'أسئلة الدرس: اختبر نفسك XI', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.chapters (id, course_id, number, title, description) values (606, 6, 6, 'المحاليل', 'II-E. Solutions · How to Get an A in Chemistry? — Attila Villányi')
on conflict (id) do update set title = excluded.title, description = excluded.description;
insert into public.lessons (id, chapter_id, number, title, summary) values (60601, 606, 1, 'مراجعة', 'Recapitulation')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6060101, 60601, 'N-P06-L01', 1, 'أسئلة الدرس: مراجعة', 'أسئلة الدرس: مراجعة', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60602, 606, 2, 'الأملاح المتهدرتة', 'Crystal hydrates')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6060201, 60602, 'N-P06-L02', 1, 'أسئلة الدرس: الأملاح المتهدرتة', 'أسئلة الدرس: الأملاح المتهدرتة', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60603, 606, 3, 'تطبيقات النسبة المئوية بالكتلة', 'Applying the percentage by mass composition of solutions')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6060301, 60603, 'N-P06-L03', 1, 'أسئلة الدرس: تطبيقات النسبة المئوية بالكتلة', 'أسئلة الدرس: تطبيقات النسبة المئوية بالكتلة', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60604, 606, 4, 'تطبيقات المولارية', 'Applying the molarity of solutions')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6060401, 60604, 'N-P06-L04', 1, 'أسئلة الدرس: تطبيقات المولارية', 'أسئلة الدرس: تطبيقات المولارية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60605, 606, 5, 'التحليل الحجمي: المعايرة', 'Volume analysis of solutions: titrations')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6060501, 60605, 'N-P06-L05', 1, 'أسئلة الدرس: التحليل الحجمي: المعايرة', 'أسئلة الدرس: التحليل الحجمي: المعايرة', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60606, 606, 6, 'المعايرة الخلفية', 'Back-titrations')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6060601, 60606, 'N-P06-L06', 1, 'أسئلة الدرس: المعايرة الخلفية', 'أسئلة الدرس: المعايرة الخلفية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60607, 606, 7, 'اختبر نفسك XII', 'Check yourself XII')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6060701, 60607, 'N-P06-L07', 1, 'أسئلة الدرس: اختبر نفسك XII', 'أسئلة الدرس: اختبر نفسك XII', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60608, 606, 8, 'اختبر نفسك XIII', 'Check yourself XIII')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6060801, 60608, 'N-P06-L08', 1, 'أسئلة الدرس: اختبر نفسك XIII', 'أسئلة الدرس: اختبر نفسك XIII', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.chapters (id, course_id, number, title, description) values (607, 6, 7, 'الكيمياء الكهربائية', 'II-F. Electrochemistry · How to Get an A in Chemistry? — Attila Villányi')
on conflict (id) do update set title = excluded.title, description = excluded.description;
insert into public.lessons (id, chapter_id, number, title, summary) values (60701, 607, 1, 'الخلايا الجلفانية (جهد القطب القياسي)', 'Galvanic cells (standard electrode potential)')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6070101, 60701, 'N-P07-L01', 1, 'أسئلة الدرس: الخلايا الجلفانية (جهد القطب القياسي)', 'أسئلة الدرس: الخلايا الجلفانية (جهد القطب القياسي)', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60702, 607, 2, 'اتجاه تفاعلات الأكسدة والاختزال من الجهود القياسية I', 'Directions of redox reactions from standard potentials I')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6070201, 60702, 'N-P07-L02', 1, 'أسئلة الدرس: اتجاه تفاعلات الأكسدة والاختزال من الجهود القياسية I', 'أسئلة الدرس: اتجاه تفاعلات الأكسدة والاختزال من الجهود القياسية I', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60703, 607, 3, 'اتجاه تفاعلات الأكسدة والاختزال II', 'Directions of redox reactions II')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6070301, 60703, 'N-P07-L03', 1, 'أسئلة الدرس: اتجاه تفاعلات الأكسدة والاختزال II', 'أسئلة الدرس: اتجاه تفاعلات الأكسدة والاختزال II', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60704, 607, 4, 'التحليل الكهربائي', 'Electrolysis')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6070401, 60704, 'N-P07-L04', 1, 'أسئلة الدرس: التحليل الكهربائي', 'أسئلة الدرس: التحليل الكهربائي', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60705, 607, 5, 'قانونا فاراداي', 'Faraday’s laws')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6070501, 60705, 'N-P07-L05', 1, 'أسئلة الدرس: قانونا فاراداي', 'أسئلة الدرس: قانونا فاراداي', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.chapters (id, course_id, number, title, description) values (608, 6, 8, 'قوانين الغازات', 'II-G. Gas laws · How to Get an A in Chemistry? — Attila Villányi')
on conflict (id) do update set title = excluded.title, description = excluded.description;
insert into public.lessons (id, chapter_id, number, title, summary) values (60801, 608, 1, 'قوانين الغازات', 'Gas laws')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6080101, 60801, 'N-P08-L01', 1, 'أسئلة الدرس: قوانين الغازات', 'أسئلة الدرس: قوانين الغازات', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60802, 608, 2, 'الضغط ودرجة الحرارة والحجم وكمية الغاز', 'Pressure, temperature, volume and amount of gases')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6080201, 60802, 'N-P08-L02', 1, 'أسئلة الدرس: الضغط ودرجة الحرارة والحجم وكمية الغاز', 'أسئلة الدرس: الضغط ودرجة الحرارة والحجم وكمية الغاز', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60803, 608, 3, 'القانون الجامع للغازات', 'Combining the gas laws')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6080301, 60803, 'N-P08-L03', 1, 'أسئلة الدرس: القانون الجامع للغازات', 'أسئلة الدرس: القانون الجامع للغازات', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60804, 608, 4, 'تركيب مخاليط الغازات: الضغط الجزئي', 'Composition of gas mixtures — Partial pressure')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6080401, 60804, 'N-P08-L04', 1, 'أسئلة الدرس: تركيب مخاليط الغازات: الضغط الجزئي', 'أسئلة الدرس: تركيب مخاليط الغازات: الضغط الجزئي', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60805, 608, 5, 'اختبر نفسك XIV', 'Check yourself XIV')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6080501, 60805, 'N-P08-L05', 1, 'أسئلة الدرس: اختبر نفسك XIV', 'أسئلة الدرس: اختبر نفسك XIV', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60806, 608, 6, 'اختبر نفسك XV', 'Check yourself XV')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6080601, 60806, 'N-P08-L06', 1, 'أسئلة الدرس: اختبر نفسك XV', 'أسئلة الدرس: اختبر نفسك XV', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.chapters (id, course_id, number, title, description) values (609, 6, 9, 'الاتزان المتجانس: الغازات', 'III-A. Homogeneous equilibria — Gases · How to Get an A in Chemistry? — Attila Villányi')
on conflict (id) do update set title = excluded.title, description = excluded.description;
insert into public.lessons (id, chapter_id, number, title, summary) values (60901, 609, 1, 'الاتزان الكيميائي والإخلال به I', 'Chemical equilibrium and its violation I')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6090101, 60901, 'N-P09-L01', 1, 'أسئلة الدرس: الاتزان الكيميائي والإخلال به I', 'أسئلة الدرس: الاتزان الكيميائي والإخلال به I', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60902, 609, 2, 'الاتزان الكيميائي والإخلال به II', 'Chemical equilibrium and its violation II')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6090201, 60902, 'N-P09-L02', 1, 'أسئلة الدرس: الاتزان الكيميائي والإخلال به II', 'أسئلة الدرس: الاتزان الكيميائي والإخلال به II', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (60903, 609, 3, 'وصف اتزان الغازات بالضغوط الجزئية', 'Characterizing gas equilibria with partial pressures')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6090301, 60903, 'N-P09-L03', 1, 'أسئلة الدرس: وصف اتزان الغازات بالضغوط الجزئية', 'أسئلة الدرس: وصف اتزان الغازات بالضغوط الجزئية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.chapters (id, course_id, number, title, description) values (610, 6, 10, 'اتزان الأحماض والقواعد', 'III-B. Acid–base equilibria · How to Get an A in Chemistry? — Attila Villányi')
on conflict (id) do update set title = excluded.title, description = excluded.description;
insert into public.lessons (id, chapter_id, number, title, summary) values (61001, 610, 1, 'الرقم الهيدروجيني pH للمحاليل المائية', 'The pH of aqueous solutions')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6100101, 61001, 'N-P10-L01', 1, 'أسئلة الدرس: الرقم الهيدروجيني pH للمحاليل المائية', 'أسئلة الدرس: الرقم الهيدروجيني pH للمحاليل المائية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (61002, 610, 2, 'pH المحاليل القاعدية: التأين الذاتي للماء', 'pH of alkaline solutions — autoprotolysis of water')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6100201, 61002, 'N-P10-L02', 1, 'أسئلة الدرس: pH المحاليل القاعدية: التأين الذاتي للماء', 'أسئلة الدرس: pH المحاليل القاعدية: التأين الذاتي للماء', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (61003, 610, 3, 'تفاعلات الأحماض والقواعد القوية', 'Reactions of strong acids and strong bases')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6100301, 61003, 'N-P10-L03', 1, 'أسئلة الدرس: تفاعلات الأحماض والقواعد القوية', 'أسئلة الدرس: تفاعلات الأحماض والقواعد القوية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (61004, 610, 4, 'اختبر نفسك XVI', 'Check yourself XVI')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6100401, 61004, 'N-P10-L04', 1, 'أسئلة الدرس: اختبر نفسك XVI', 'أسئلة الدرس: اختبر نفسك XVI', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (61005, 610, 5, 'اختبر نفسك XVII', 'Check yourself XVII')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6100501, 61005, 'N-P10-L05', 1, 'أسئلة الدرس: اختبر نفسك XVII', 'أسئلة الدرس: اختبر نفسك XVII', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (61006, 610, 6, 'الأحماض والقواعد الضعيفة', 'Weak acids and bases')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6100601, 61006, 'N-P10-L06', 1, 'أسئلة الدرس: الأحماض والقواعد الضعيفة', 'أسئلة الدرس: الأحماض والقواعد الضعيفة', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (61007, 610, 7, 'تداخل اتزانات الأحماض والقواعد: الأحماض متعددة البروتون', 'Polyprotic acids')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6100701, 61007, 'N-P10-L07', 1, 'أسئلة الدرس: تداخل اتزانات الأحماض والقواعد: الأحماض متعددة البروتون', 'أسئلة الدرس: تداخل اتزانات الأحماض والقواعد: الأحماض متعددة البروتون', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (61008, 610, 8, 'تميؤ الأملاح', 'Hydrolysis of salts')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6100801, 61008, 'N-P10-L08', 1, 'أسئلة الدرس: تميؤ الأملاح', 'أسئلة الدرس: تميؤ الأملاح', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (61009, 610, 9, 'المحاليل المنظمة', 'Buffer solutions')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6100901, 61009, 'N-P10-L09', 1, 'أسئلة الدرس: المحاليل المنظمة', 'أسئلة الدرس: المحاليل المنظمة', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (61010, 610, 10, 'مسائل عامة', 'General problems')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6101001, 61010, 'N-P10-L10', 1, 'أسئلة الدرس: مسائل عامة', 'أسئلة الدرس: مسائل عامة', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.chapters (id, course_id, number, title, description) values (611, 6, 11, 'الاتزان غير المتجانس', 'III-C. Heterogeneous equilibria · How to Get an A in Chemistry? — Attila Villányi')
on conflict (id) do update set title = excluded.title, description = excluded.description;
insert into public.lessons (id, chapter_id, number, title, summary) values (61101, 611, 1, 'حاصل الإذابة', 'The solubility product')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6110101, 61101, 'N-P11-L01', 1, 'أسئلة الدرس: حاصل الإذابة', 'أسئلة الدرس: حاصل الإذابة', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (61102, 611, 2, 'هل يتكون راسب؟', 'Precipitates or not?')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6110201, 61102, 'N-P11-L02', 1, 'أسئلة الدرس: هل يتكون راسب؟', 'أسئلة الدرس: هل يتكون راسب؟', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (61103, 611, 3, 'أثر الاتزانات الأخرى في الذائبية', 'Effect of other equilibria on solubility')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6110301, 61103, 'N-P11-L03', 1, 'أسئلة الدرس: أثر الاتزانات الأخرى في الذائبية', 'أسئلة الدرس: أثر الاتزانات الأخرى في الذائبية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.chapters (id, course_id, number, title, description) values (612, 6, 12, 'الاتزان الكهروكيميائي', 'III-D. Electrochemical equilibria · How to Get an A in Chemistry? — Attila Villányi')
on conflict (id) do update set title = excluded.title, description = excluded.description;
insert into public.lessons (id, chapter_id, number, title, summary) values (61201, 612, 1, 'أثر التركيز في جهد القطب', 'The effect of concentration on the electrode potential')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6120101, 61201, 'N-P12-L01', 1, 'أسئلة الدرس: أثر التركيز في جهد القطب', 'أسئلة الدرس: أثر التركيز في جهد القطب', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (61202, 612, 2, 'خلايا التركيز', 'Concentration cells')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6120201, 61202, 'N-P12-L02', 1, 'أسئلة الدرس: خلايا التركيز', 'أسئلة الدرس: خلايا التركيز', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;
insert into public.lessons (id, chapter_id, number, title, summary) values (61203, 612, 3, 'اتزان العمليات الكهروكيميائية', 'Equilibria of electrochemical processes')
on conflict (id) do update set title = excluded.title, summary = excluded.summary;
insert into public.objectives (id, lesson_id, code, number, original_text, approved_text, thinking_level, review_status, required_essay)
values (6120301, 61203, 'N-P12-L03', 1, 'أسئلة الدرس: اتزان العمليات الكهروكيميائية', 'أسئلة الدرس: اتزان العمليات الكهروكيميائية', null, 'approved', 0)
on conflict (id) do update set original_text = excluded.original_text, approved_text = excluded.approved_text, required_essay = 0;

-- 1-1.json (46 سؤالًا)
insert into public.questions (objective_id, type, number, stem, stimulus, images, exam_year, options, thinking_level, question_kind, difficulty, source_ref, status, origin)
select 6010101, 'mcq', v.number, v.stem, null, v.images::jsonb, null, v.options::jsonb, v.tl, v.qk, v.diff, v.src, 'generated', 'nasmo_reference'
from (values
(1, 'ما الكتلة المولية لـ الميثان CH₄؟

What is the molar mass of methane (CH₄)?', null, '["13 g/mol","16 g/mol","32 g/mol","49 g/mol"]'::jsonb, 'تذكر', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.1-A'),
(2, 'ما الكتلة المولية لـ كلوريد الهيدروجين HCl؟

What is the molar mass of hydrogen chloride (HCl)?', null, '["35.5 g/mol","36 g/mol","73 g/mol","36.5 g/mol"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.1-B'),
(3, 'ما الكتلة المولية لـ حمض الكبريتيك H₂SO₄؟

What is the molar mass of sulfuric acid (H₂SO₄)?', null, '["98 g/mol","97 g/mol","82 g/mol","50 g/mol"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.1-C'),
(4, 'ما كتلة 0.25 mol من جزيئات الميثان CH₄؟

What is the mass of 0.25 mol methane molecules (CH₄)?', null, '["16.0 g","0.0156 g","4.00 g","4000 g"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.2-A'),
(5, 'ما كتلة 4.5 mol من جزيئات كلوريد الهيدروجين HCl؟

What is the mass of 4.5 mol hydrogen chloride molecules (HCl)?', null, '["0.123 g","164 g","36.5 g","1.64×10⁵ g"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.2-B'),
(6, 'ما كتلة 1.5 mmol من جزيئات حمض الكبريتيك H₂SO₄؟

What is the mass of 1.5 mmol sulfuric acid molecules (H₂SO₄)?', null, '["0.0153 mg","147 mg","1.47×10⁵ mg","98.0 mg"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.2-C'),
(7, 'ما كتلة 3.2 kmol من أيونات الكلوريد Cl⁻؟

What is the mass of 3.2 kmol chloride ions (Cl⁻)?', null, '["1.14×10⁵ kg","35.5 kg","114 kg","0.0901 kg"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.2-D'),
(8, 'ما كمية المادة (عدد المولات) في جزيئات حمض الكبريتيك الموجودة في 1.00 kg منه؟

What is the amount of substance of sulfuric acid molecules in 1.00 kg sulfuric acid?', null, '["9.80×10⁴ mol","10.2 mol","1.02×10⁴ mol","0.0102 mol"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.3-A'),
(9, 'ما كمية المادة (عدد المولات) في ذرات الكربون الموجودة في 500 g كربون؟

What is the amount of substance of atoms in 500 g carbon?', null, '["6000 mol","0.0417 mol","41.7 mol","4.17×10⁴ mol"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.3-B'),
(10, 'ما كمية المادة (عدد المولات) في جزيئات الميثان الموجودة في 500 g ميثان؟

What is the amount of substance of molecules in 500 g methane?', null, '["0.0313 mol","3.13×10⁴ mol","8000 mol","31.3 mol"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.3-C'),
(11, 'ما كمية المادة (عدد المولات) في 48 mg من أيونات الكالسيوم Ca²⁺؟

What is the amount of substance of 48 mg calcium ions (Ca²⁺)?', null, '["1.20×10⁻³ mmol","1200 mmol","1.20 mmol","1920 mmol"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.3-D'),
(12, 'كم جزيئًا في 0.25 mol ميثان؟

How many molecules does 0.25 mol methane contain?', null, '["4.17×10⁻²⁵","1.50×10²³","1.50×10²⁰","1.50×10²⁶"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.4-A'),
(13, 'كم ذرة في 1.5 mmol كبريت؟

How many atoms does 1.5 mmol sulfur contain?', null, '["2.50×10⁻²⁷","9.00×10²⁰","9.00×10²³","9.00×10¹⁷"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.4-B'),
(14, 'كم جزيئًا في 3.5 kmol حمض كبريتيك؟

How many molecules does 3.5 kmol sulfuric acid contain?', null, '["2.10×10²⁷","2.10×10²⁴","2.10×10³⁰","5.83×10⁻²¹"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.4-C'),
(15, 'ما كمية المادة في 3×10²³ جزيء ميثان؟

What is the amount of substance of 3×10²³ methane molecules?', null, '["0.500 mol","0.0500 mol","500 mol","1.80×10⁴⁷ mol"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.5-A'),
(16, 'ما كمية المادة في 4×10²³ ذرة كربون؟

What is the amount of substance of 4×10²³ carbon atoms?', null, '["667 mol","0.667 mol","2.40×10⁴⁷ mol","0.0667 mol"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.5-B'),
(17, 'ما كمية المادة في 8.2×10²⁶ جزيء حمض كبريتيك؟

What is the amount of substance of 8.2×10²⁶ sulfuric acid molecules?', null, '["1370 mol","137 mol","1.37×10⁶ mol","4.92×10⁵⁰ mol"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 1.5-C'),
(18, 'كم جزيئًا في 6.0 g ميثان؟

How many molecules does 6.0 g methane contain?', null, '["2.25×10²³","3.60×10²⁴","5.76×10²⁵","0.375"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.6-A'),
(19, 'كم ذرة في 6.0 g كربون؟

How many atoms does 6.0 g carbon contain?', null, '["4.32×10²⁵","3.00×10²³","0.500","3.60×10²⁴"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.6-B'),
(20, 'كم جزيئًا في 15.5 mg حمض كبريتيك؟

How many molecules does 15.5 mg sulfuric acid contain?', null, '["9.49×10¹⁹","9.30×10²¹","9.49×10²²","1.58×10⁻⁴"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.6-C'),
(21, 'ما كتلة 3.5×10²³ جزيء ميثان؟

What is the mass of 3.5×10²³ methane molecules?', null, '["9330 g","9.33 g","0.0365 g","0.583 g"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.7-A'),
(22, 'ما كتلة 5.5×10²⁰ ذرة كربون؟

What is the mass of 5.5×10²⁰ carbon atoms?', null, '["0.0764 mg","1.10×10⁴ mg","0.917 mg","11.0 mg"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.7-B'),
(23, 'ما كتلة 9.3×10²⁵ جزيء حمض كبريتيك؟

What is the mass of 9.3×10²⁵ sulfuric acid molecules?', null, '["15.2 kg","0.155 kg","1.52×10⁴ kg","1.58×10⁻³ kg"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.7-C'),
(24, 'أيهما أثقل: 5.0 mol من ثاني أكسيد الكربون CO₂ أم 5.0 mol من الميثان CH₄؟

Which weighs more: 5.0 mol carbon dioxide (CO₂) or 5.0 mol methane (CH₄)?', null, '["متساويان (Equal)","5.0 mol CO₂","5.0 mol CH₄","لا يمكن التحديد (Cannot be determined)"]'::jsonb, 'فهم', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.8-A'),
(25, 'أيهما أثقل: 5 kmol من ثاني أكسيد الكبريت SO₂ أم 4 kmol من ثالث أكسيد الكبريت SO₃؟

Which weighs more: 5 kmol sulfur dioxide (SO₂) or 4 kmol sulfur trioxide (SO₃)?', null, '["متساويان (Equal)","لا يمكن التحديد (Cannot be determined)","4 kmol SO₃","5 kmol SO₂"]'::jsonb, 'تحليل', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.8-C'),
(26, 'أيهما أثقل: 3.00×10²³ جزيء من CO₂ أم 8.25×10²³ جزيء من CH₄؟

Which weighs more: 3.00×10²³ carbon dioxide molecules or 8.25×10²³ methane molecules?', null, '["3.00×10²³ CO₂","لا يمكن التحديد (Cannot be determined)","8.25×10²³ CH₄","متساويان (Equal)"]'::jsonb, 'تحليل', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.9-C'),
(27, 'أيهما يحتوي جزيئات أكثر: 10.0 g من CO₂ أم 10.0 g من CH₄؟

Which contains more molecules: 10.0 g carbon dioxide or 10.0 g methane?', null, '["متساويان (Equal)","لا يمكن التحديد (Cannot be determined)","10.0 g CH₄","10.0 g CO₂"]'::jsonb, 'فهم', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.10-A'),
(28, 'أيهما يحتوي جزيئات أكثر: 6.00 g ماء H₂O أم 6.75 g أمونيا NH₃؟

Which contains more molecules: 6.00 g water (H₂O) or 6.75 g ammonia (NH₃)?', null, '["متساويان (Equal)","6.00 g H₂O","لا يمكن التحديد (Cannot be determined)","6.75 g NH₃"]'::jsonb, 'تحليل', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.10-C'),
(29, 'أيهما يحتوي جزيئات أكثر: 1.00 kg هيليوم He أم 0.50 kg هيدروجين H₂؟

Which contains more molecules: 1.00 kg helium or 0.50 kg hydrogen?', null, '["0.50 kg H₂","1.00 kg He","لا يمكن التحديد (Cannot be determined)","متساويان (Equal)"]'::jsonb, 'تحليل', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.10-D'),
(30, 'كم جرامًا من CO₂ تحتوي عدد الجزيئات نفسه الموجود في 10.0 g ميثان؟

How many grams of carbon dioxide contain the same number of molecules as 10.0 g methane?', null, '["27.5 g","10.0 g","3.64 g","0.625 g"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.11-A'),
(31, 'كم مليجرامًا من الكربون تحتوي عدد الذرات نفسه الموجود في 14.0 mg حديد؟

How many mg of carbon contain the same number of atoms as 14.0 mg iron?', null, '["3.00 mg","0.250 mg","65.3 mg","14.0 mg"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.11-B'),
(32, 'كم كيلوجرامًا من CO₂ تحتوي عدد الجزيئات نفسه الموجود في 4.00 kg من SO₂؟

How many kg of carbon dioxide contain the same number of molecules as 4.00 kg sulfur dioxide?', null, '["5.82 kg","2750 kg","2.75 kg","4.00 kg"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.11-C'),
(33, 'ما كمية مادة جزيئات CO₂ التي كتلتها تساوي كتلة 2.00 mol من جزيئات الميثان؟

What is the amount of substance of carbon dioxide molecules whose mass is the same as that of 2.00 mol methane molecules?', null, '["32.0 mol","5.50 mol","2.00 mol","0.727 mol"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.12-A'),
(34, 'ما كمية مادة ذرات الكربون التي كتلتها تساوي كتلة 4.00 mol من ذرات الحديد؟

What is the amount of substance of carbon atoms whose mass is the same as 4.00 mol iron atoms?', null, '["4.00 mol","224 mol","0.857 mol","18.7 mol"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.12-B'),
(35, 'ما كمية مادة جزيئات CO₂ التي كتلتها تساوي كتلة 3.5 kmol من جزيئات SO₂؟

What is the amount of substance of carbon dioxide molecules whose mass is the same as 3.5 kmol sulfur dioxide molecules?', null, '["3.50 kmol","224 kmol","5.09 kmol","2.41 kmol"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.12-C'),
(36, 'كم بروتونًا وكم نيوترونًا في 3.00 g من ذرات الليثيوم ⁷₃Li؟

How many protons and neutrons does 3.00 g of ⁷₃Li atoms contain?', null, '["1.80×10²⁴ p · 2.40×10²⁴ n","2.57×10²³ p · 2.57×10²³ n","1.03×10²⁴ p · 7.71×10²³ n","7.71×10²³ p · 1.03×10²⁴ n"]'::jsonb, 'تحليل', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.13-A'),
(37, 'كم نيوترونًا في 11.6 g من ذرات الحديد ⁵⁸₂₆Fe؟

How many neutrons does 11.6 g of ⁵⁸₂₆Fe atoms contain?', null, '["3.12×10²⁴","6.96×10²⁴","1.20×10²³","3.84×10²⁴"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.13-B'),
(38, 'كم بروتونًا وكم نيوترونًا في 1.00 kg من التريتيوم ³₁H؟

How many protons and neutrons does 1.00 kg tritium (³₁H) contain?', null, '["4.00×10²⁶ p · 2.00×10²⁶ n","2.00×10²⁶ p · 4.00×10²⁶ n","2.00×10²³ p · 4.00×10²³ n","6.00×10²⁶ p · 1.20×10²⁷ n"]'::jsonb, 'تحليل', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.13-C'),
(39, 'كم بروتونًا وكم إلكترونًا في 100.0 g من أيونات الكلوريد Cl⁻؟

How many protons and electrons does 100.0 g chloride ions (Cl⁻) contain?', null, '["2.87×10²⁵ p · 2.70×10²⁵ e⁻","1.69×10²⁴ p · 1.69×10²⁴ e⁻","2.87×10²⁵ p · 3.04×10²⁵ e⁻","2.87×10²⁵ p · 2.87×10²⁵ e⁻"]'::jsonb, 'تحليل', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.13-D'),
(40, 'كم بروتونًا وكم إلكترونًا في 1.00 kg من أيونات المغنيسيوم Mg²⁺؟

How many protons and electrons does 1.00 kg magnesium ions (Mg²⁺) contain?', null, '["3.00×10²⁶ p · 3.50×10²⁶ e⁻","3.00×10²³ p · 2.50×10²³ e⁻","3.00×10²⁶ p · 2.50×10²⁶ e⁻","3.00×10²⁶ p · 3.00×10²⁶ e⁻"]'::jsonb, 'تحليل', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.13-E'),
(41, 'كم أيون صوديوم Na⁺ وكم أيون أكسيد O²⁻ في 1.00 kg من أكسيد الصوديوم Na₂O؟

How many sodium and oxide ions does 1.00 kg sodium oxide (Na₂O) contain?', null, '["2.61×10²⁵ Na⁺ · 3.75×10²⁵ O²⁻","9.68×10²⁴ Na⁺ · 1.94×10²⁵ O²⁻","1.94×10²⁵ Na⁺ · 9.68×10²⁴ O²⁻","9.68×10²⁴ Na⁺ · 9.68×10²⁴ O²⁻"]'::jsonb, 'تحليل', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 1.13-F'),
(42, 'كم جرامًا من ذرات الأكسجين ¹⁶₈O تحتوي 2.0×10²³ بروتون؟

How many grams of ¹⁶₈O atoms contain 2.0×10²³ protons?', null, '["42.7 g","0.333 g","5.33 g","0.667 g"]'::jsonb, 'تحليل', 'حساب', 'صعب', 'How to Get an A in Chemistry? (Villányi) · 1.14-A'),
(43, 'كم جرامًا من كلوريد الباريوم BaCl₂ تحتوي 1.0×10²³ أيون كلوريد؟

How many grams of barium chloride (BaCl₂) contain 1.0×10²³ chloride ions?', null, '["17.4 g","5.92 g","69.4 g","34.7 g"]'::jsonb, 'تحليل', 'حساب', 'صعب', 'How to Get an A in Chemistry? (Villányi) · 1.14-D'),
(44, 'كم جرامًا من أكسيد الألومنيوم Al₂O₃ تحتوي 2.0×10²⁴ أيون أكسيد O²⁻؟

How many grams of aluminum oxide (Al₂O₃) contain 2.0×10²⁴ oxide ions?', null, '["53.3 g","113 g","340 g","170 g"]'::jsonb, 'تحليل', 'حساب', 'صعب', 'How to Get an A in Chemistry? (Villányi) · 1.14-E'),
(45, 'كم مليجرامًا من أيونات الصوديوم Na⁺ تحتوي 3×10²¹ إلكترون؟

How many mg of sodium ions (Na⁺) contain 3×10²¹ electrons?', null, '["115 mg","11.5 mg","0.0115 mg","10.5 mg"]'::jsonb, 'تحليل', 'حساب', 'صعب', 'How to Get an A in Chemistry? (Villányi) · 1.14-F'),
(46, 'كم مليجرامًا من أيونات الصوديوم Na⁺ تحتوي 3×10²¹ بروتون؟

How many mg of sodium ions (Na⁺) contain 3×10²¹ protons?', null, '["5.00 mg","10.5 mg","11.5 mg","115 mg"]'::jsonb, 'تحليل', 'حساب', 'صعب', 'How to Get an A in Chemistry? (Villányi) · 1.14-G')
) as v(number, stem, images, options, tl, qk, diff, src)
where not exists (select 1 from public.questions x where x.objective_id = 6010101 and x.type = 'mcq' and x.number = v.number);
insert into public.question_answers (question_id, correct_index, explanation, distractor_notes, auto_check)
select x.id, v.ci, v.ex, v.dn::jsonb, v.ac::jsonb
from (values
(1, 1, 'الكتلة المولية لمركب = مجموع الكتل المولية لذراته مضروبة في أعدادها في الصيغة: $M(\text{CH}_4) = 12 + 4\times1 = 16\ \text{g/mol}$.', '["جُمعت كتلة ذرة هيدروجين واحدة بدل أربع (C + H).","","ضوعفت الكتلة المولية دون سبب.","ضُرب العدد 4 في كتلة الكربون بدل الهيدروجين."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(2, 3, 'الكتلة المولية لمركب = مجموع الكتل المولية لذراته مضروبة في أعدادها في الصيغة: $M(\text{HCl}) = 1 + 35.5 = 36.5\ \text{g/mol}$.', '["أُهملت كتلة الهيدروجين.","استُعملت 35 للكلور بدل 35.5 (الكتلة الذرية المتوسطة للكلور 35.5).","حُسبت الكتلة لجزيء Cl₂ وH₂ معًا لا لـ HCl.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(3, 0, 'الكتلة المولية لمركب = مجموع الكتل المولية لذراته مضروبة في أعدادها في الصيغة: $M(\text{H}_2\text{SO}_4) = 2\times1 + 32 + 4\times16 = 98\ \text{g/mol}$.', '["","حُسبت ذرة هيدروجين واحدة بدل ذرتين.","حُسبت ثلاث ذرات أكسجين بدل أربع.","حُسبت ذرة أكسجين واحدة بدل أربع."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(4, 2, '$m = n\times M = 0.25\ \text{mol}\times 16\ \text{g/mol} = 4.00\ \text{g}$. البادئة تنتقل من كمية المادة إلى الكتلة: mol ← g، وmmol ← mg، وkmol ← kg.', '["كُتبت الكتلة المولية نفسها، وهي كتلة 1 mol فقط.","قُسمت كمية المادة على الكتلة المولية بدل الضرب ($m = n\\times M$).","","خطأ في تحويل البادئة (الناتج بالجرام لا بالمليجرام)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(5, 1, '$m = n\times M = 4.5\ \text{mol}\times 36.5\ \text{g/mol} = 164\ \text{g}$. البادئة تنتقل من كمية المادة إلى الكتلة: mol ← g، وmmol ← mg، وkmol ← kg.', '["قُسمت كمية المادة على الكتلة المولية بدل الضرب ($m = n\\times M$).","","كُتبت الكتلة المولية نفسها، وهي كتلة 1 mol فقط.","خطأ في تحويل البادئة (الناتج بالجرام)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(6, 1, '$m = n\times M = 1.5\ \text{mmol}\times 98\ \text{g/mol} = 147\ \text{mg}$. البادئة تنتقل من كمية المادة إلى الكتلة: mol ← g، وmmol ← mg، وkmol ← kg.', '["قُسمت كمية المادة على الكتلة المولية بدل الضرب ($m = n\\times M$).","","خطأ في تحويل البادئة (mmol × g/mol = mg).","كُتبت الكتلة المولية نفسها، وهي كتلة 1 mol فقط."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(7, 2, '$m = n\times M = 3.2\ \text{kmol}\times 35.5\ \text{g/mol} = 114\ \text{kg}$. البادئة تنتقل من كمية المادة إلى الكتلة: mol ← g، وmmol ← mg، وkmol ← kg.', '["خطأ في تحويل البادئة (kmol × g/mol = kg).","كُتبت الكتلة المولية نفسها، وهي كتلة 1 mol فقط.","","قُسمت كمية المادة على الكتلة المولية بدل الضرب ($m = n\\times M$)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(8, 1, 'نقسم الكتلة على الكتلة المولية: $n = \dfrac{m}{M} = \dfrac{1000\ \text{g}}{98\ \text{g/mol}} = 10.2\ \text{mol}$. (حُوّلت 1.00 kg إلى 1000 g أولًا.)', '["ضُربت الكتلة في الكتلة المولية بدل القسمة ($n = m/M$).","","لم تُحوَّل البادئة تحويلًا صحيحًا بين وحدة الكتلة ووحدة كمية المادة.","قُسم الناتج على 1000 مرة إضافية عند تحويل الوحدة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(9, 2, 'نقسم الكتلة على الكتلة المولية: $n = \dfrac{m}{M} = \dfrac{500\ \text{g}}{12\ \text{g/mol}} = 41.7\ \text{mol}$.', '["ضُربت الكتلة في الكتلة المولية بدل القسمة ($n = m/M$).","قُسم الناتج على 1000 مرة إضافية عند تحويل الوحدة.","","لم تُحوَّل البادئة تحويلًا صحيحًا بين وحدة الكتلة ووحدة كمية المادة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(10, 3, 'نقسم الكتلة على الكتلة المولية: $n = \dfrac{m}{M} = \dfrac{500\ \text{g}}{16\ \text{g/mol}} = 31.3\ \text{mol}$.', '["قُسم الناتج على 1000 مرة إضافية عند تحويل الوحدة.","لم تُحوَّل البادئة تحويلًا صحيحًا بين وحدة الكتلة ووحدة كمية المادة.","ضُربت الكتلة في الكتلة المولية بدل القسمة ($n = m/M$).",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(11, 2, 'نقسم الكتلة على الكتلة المولية: $n = \dfrac{m}{M} = \dfrac{48\ \text{mg}}{40\ \text{g/mol}} = 1.20\ \text{mmol}$. كتلة الأيون تساوي عمليًا كتلة الذرة لأن كتلة الإلكترونين مهملة.', '["قُسم الناتج على 1000 مرة إضافية عند تحويل الوحدة.","لم تُحوَّل البادئة تحويلًا صحيحًا بين وحدة الكتلة ووحدة كمية المادة.","","ضُربت الكتلة في الكتلة المولية بدل القسمة ($n = m/M$)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(12, 1, 'نحوّل إلى mol إن لزم ثم نضرب في عدد أفوجادرو: $N = n\times N_A = 0.2500\ \text{mol}\times 6\times10^{23}\ \text{mol}^{-1} = 1.50\times10^{23}$.', '["قُسمت كمية المادة على عدد أفوجادرو بدل الضرب ($N = n\\times N_A$).","","قُسم الناتج على 1000 دون سبب.","ضُرب الناتج في 1000 دون سبب."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(13, 1, 'نحوّل إلى mol إن لزم ثم نضرب في عدد أفوجادرو: $N = n\times N_A = 0.001500\ \text{mol}\times 6\times10^{23}\ \text{mol}^{-1} = 9.00\times10^{20}$.', '["قُسمت كمية المادة على عدد أفوجادرو بدل الضرب ($N = n\\times N_A$).","","حُوّلت البادئة في الاتجاه المعاكس.","لم تُحوَّل البادئة إلى mol قبل الضرب في عدد أفوجادرو."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(14, 0, 'نحوّل إلى mol إن لزم ثم نضرب في عدد أفوجادرو: $N = n\times N_A = 3500\ \text{mol}\times 6\times10^{23}\ \text{mol}^{-1} = 2.10\times10^{27}$.', '["","لم تُحوَّل البادئة إلى mol قبل الضرب في عدد أفوجادرو.","حُوّلت البادئة في الاتجاه المعاكس.","قُسمت كمية المادة على عدد أفوجادرو بدل الضرب ($N = n\\times N_A$)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(15, 0, 'نقسم عدد الجسيمات على عدد أفوجادرو: $n = \dfrac{N}{N_A} = \dfrac{3.0\times10^{23}}{6\times10^{23}\ \text{mol}^{-1}} = 0.500\ \text{mol}$.', '["","خطأ في القوة العشرية عند القسمة.","خطأ في القوة العشرية عند القسمة (طُرح الأسّان خطأً).","ضُرب عدد الجسيمات في عدد أفوجادرو بدل القسمة عليه ($n = N/N_A$)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(16, 1, 'نقسم عدد الجسيمات على عدد أفوجادرو: $n = \dfrac{N}{N_A} = \dfrac{4.0\times10^{23}}{6\times10^{23}\ \text{mol}^{-1}} = 0.667\ \text{mol}$.', '["خطأ في القوة العشرية عند القسمة (طُرح الأسّان خطأً).","","ضُرب عدد الجسيمات في عدد أفوجادرو بدل القسمة عليه ($n = N/N_A$).","خطأ في القوة العشرية عند القسمة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(17, 0, 'نقسم عدد الجسيمات على عدد أفوجادرو: $n = \dfrac{N}{N_A} = \dfrac{8.2\times10^{26}}{6\times10^{23}\ \text{mol}^{-1}} = 1370\ \text{mol}$ (أي 1.37 kmol).', '["","خطأ في القوة العشرية عند القسمة.","خطأ في القوة العشرية عند القسمة (طُرح الأسّان خطأً).","ضُرب عدد الجسيمات في عدد أفوجادرو بدل القسمة عليه ($n = N/N_A$)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(18, 0, 'نحسب كمية المادة ثم عدد الجسيمات: $n = \dfrac{m}{M} = \dfrac{6.00\ \text{g}}{16\ \text{g/mol}} = 0.375\ \text{mol}$، ثم $N = n\times N_A = 2.25\times10^{23}$.', '["","ضُربت الكتلة مباشرة في عدد أفوجادرو دون حساب كمية المادة.","ضُربت الكتلة في الكتلة المولية بدل القسمة.","توقف الحل عند كمية المادة (mol) ولم يُضرب في عدد أفوجادرو."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(19, 1, 'نحسب كمية المادة ثم عدد الجسيمات: $n = \dfrac{m}{M} = \dfrac{6.00\ \text{g}}{12\ \text{g/mol}} = 0.500\ \text{mol}$، ثم $N = n\times N_A = 3.00\times10^{23}$.', '["ضُربت الكتلة في الكتلة المولية بدل القسمة.","","توقف الحل عند كمية المادة (mol) ولم يُضرب في عدد أفوجادرو.","ضُربت الكتلة مباشرة في عدد أفوجادرو دون حساب كمية المادة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(20, 0, 'نحسب كمية المادة ثم عدد الجسيمات: $n = \dfrac{m}{M} = \dfrac{0.0155\ \text{g}}{98\ \text{g/mol}} = 0.000158\ \text{mol}$، ثم $N = n\times N_A = 9.49\times10^{19}$.', '["","ضُربت الكتلة مباشرة في عدد أفوجادرو دون حساب كمية المادة.","لم تُحوَّل الكتلة إلى جرام قبل القسمة على الكتلة المولية.","توقف الحل عند كمية المادة (mol) ولم يُضرب في عدد أفوجادرو."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(21, 1, 'نحسب كمية المادة ثم الكتلة: $n = \dfrac{N}{N_A} = \dfrac{3.5\times10^{23}}{6\times10^{23}} = 0.583\ \text{mol}$، ثم $m = n\times M = 0.583\times 16 = 9.33\ \text{g}$.', '["خطأ في تحويل الوحدة (الفرق 1000 مرة).","","قُسمت كمية المادة على الكتلة المولية بدل الضرب.","توقف الحل عند كمية المادة ولم يُضرب في الكتلة المولية."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(22, 3, 'نحسب كمية المادة ثم الكتلة: $n = \dfrac{N}{N_A} = \dfrac{5.5\times10^{20}}{6\times10^{23}} = 9.17\times10^{-4}\ \text{mol}$، ثم $m = n\times M = 9.17\times10^{-4}\times 12 = 0.0110\ \text{g}$ $= 11.0\ \text{mg}$.', '["قُسمت كمية المادة على الكتلة المولية بدل الضرب.","خطأ في تحويل الوحدة (الفرق 1000 مرة).","توقف الحل عند كمية المادة ولم يُضرب في الكتلة المولية.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(23, 0, 'نحسب كمية المادة ثم الكتلة: $n = \dfrac{N}{N_A} = \dfrac{9.3\times10^{25}}{6\times10^{23}} = 155\ \text{mol}$، ثم $m = n\times M = 155\times 98 = 1.52\times10^{4}\ \text{g}$ $= 15.2\ \text{kg}$.', '["","توقف الحل عند كمية المادة ولم يُضرب في الكتلة المولية.","خطأ في تحويل الوحدة (الفرق 1000 مرة).","قُسمت كمية المادة على الكتلة المولية بدل الضرب."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(24, 1, 'عند تساوي كمية المادة تكون الكتلة الأكبر للمادة ذات الكتلة المولية الأكبر: $m(\text{CO}_2) = 5.0\times44 = 220\ \text{g}$، و$m(\text{CH}_4) = 5.0\times16 = 80\ \text{g}$.', '["القيمتان غير متساويتين: الكتلة في CO₂: 220 g، وفي CH₄: 80.0 g.","","الكتلة في CO₂: 220 g، وفي CH₄: 80.0 g.","الكتلة وعدد الجسيمات لا يعتمدان على الضغط ودرجة الحرارة، فالمقارنة ممكنة بالحساب."]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(25, 0, '$m(\text{SO}_2) = 5\times64 = 320\ \text{kg}$، و$m(\text{SO}_3) = 4\times80 = 320\ \text{kg}$؛ فالكتلتان متساويتان رغم اختلاف كمية المادة.', '["","الكتلة وعدد الجسيمات لا يعتمدان على الضغط ودرجة الحرارة، فالمقارنة ممكنة بالحساب.","الكتلة في SO₂: 320 kg، وفي SO₃: 320 kg؛ فهما متساويان.","الكتلة في SO₂: 320 kg، وفي SO₃: 320 kg؛ فهما متساويان."]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(26, 3, '$n(\text{CO}_2) = 0.500\ \text{mol}$ فكتلته $0.500\times44 = 22.0\ \text{g}$؛ و$n(\text{CH}_4) = 1.375\ \text{mol}$ فكتلته $1.375\times16 = 22.0\ \text{g}$. الكتلتان متساويتان.', '["الكتلة في CO₂: 22.0 g، وفي CH₄: 22.0 g؛ فهما متساويان.","الكتلة وعدد الجسيمات لا يعتمدان على الضغط ودرجة الحرارة، فالمقارنة ممكنة بالحساب.","الكتلة في CO₂: 22.0 g، وفي CH₄: 22.0 g؛ فهما متساويان.",""]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(27, 2, 'عند تساوي الكتلة يكون عدد الجزيئات أكبر للمادة ذات الكتلة المولية الأصغر: $n(\text{CH}_4) = 10.0/16 = 0.625\ \text{mol}$ أكبر من $n(\text{CO}_2) = 10.0/44 = 0.227\ \text{mol}$.', '["القيمتان غير متساويتين: كمية المادة في CO₂: 0.227 mol، وفي CH₄: 0.625 mol.","الكتلة وعدد الجسيمات لا يعتمدان على الضغط ودرجة الحرارة، فالمقارنة ممكنة بالحساب.","","كمية المادة في CO₂: 0.227 mol، وفي CH₄: 0.625 mol."]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(28, 3, '$n(\text{H}_2\text{O}) = 6.00/18 = 0.333\ \text{mol}$، و$n(\text{NH}_3) = 6.75/17 = 0.397\ \text{mol}$؛ فالأمونيا تحتوي جزيئات أكثر.', '["القيمتان غير متساويتين: كمية المادة في H₂O: 0.333 mol، وفي NH₃: 0.397 mol.","كمية المادة في H₂O: 0.333 mol، وفي NH₃: 0.397 mol.","الكتلة وعدد الجسيمات لا يعتمدان على الضغط ودرجة الحرارة، فالمقارنة ممكنة بالحساب.",""]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(29, 3, 'الهيليوم غاز أحادي الذرة ($M = 4\ \text{g/mol}$) والهيدروجين ثنائي الذرة ($M = 2\ \text{g/mol}$): $n(\text{He}) = 1000/4 = 250\ \text{mol}$، و$n(\text{H}_2) = 500/2 = 250\ \text{mol}$. العددان متساويان.', '["كمية المادة في He: 250 mol، وفي H₂: 250 mol؛ فهما متساويان.","كمية المادة في He: 250 mol، وفي H₂: 250 mol؛ فهما متساويان.","الكتلة وعدد الجسيمات لا يعتمدان على الضغط ودرجة الحرارة، فالمقارنة ممكنة بالحساب.",""]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(30, 0, 'عدد الجزيئات المتساوي يعني كمية مادة متساوية: $n = 10.0/16 = 0.625\ \text{mol}$، فكتلة CO₂: $0.625\times44 = 27.5\ \text{g}$.', '["","تساوي عدد الجزيئات لا يعني تساوي الكتلة.","عُكست النسبة بين الكتلتين المولتين.","كُتبت كمية المادة (mol) على أنها كتلة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(31, 0, '$n(\text{Fe}) = 14.0/56 = 0.250\ \text{mmol}$، فكتلة الكربون بالعدد نفسه من الذرات: $0.250\times12 = 3.00\ \text{mg}$.', '["","كُتبت كمية المادة (mmol) على أنها كتلة.","عُكست النسبة بين الكتلتين الموليتين.","تساوي عدد الذرات لا يعني تساوي الكتلة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(32, 2, '$n(\text{SO}_2) = 4000/64 = 62.5\ \text{mol}$، فكتلة CO₂: $62.5\times44 = 2750\ \text{g} = 2.75\ \text{kg}$.', '["عُكست النسبة بين الكتلتين الموليتين.","لم تُحوَّل الجرامات إلى كيلوجرامات.","","تساوي عدد الجزيئات لا يعني تساوي الكتلة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(33, 3, 'كتلة الميثان $2.00\times16 = 32.0\ \text{g}$، ولـ CO₂ بالكتلة نفسها: $n = 32.0/44 = 0.727\ \text{mol}$.', '["كُتبت الكتلة (g) على أنها كمية مادة.","عُكست النسبة بين الكتلتين الموليتين.","تساوي الكتلة لا يعني تساوي كمية المادة.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(34, 3, 'كتلة الحديد $4.00\times56 = 224\ \text{g}$، وكمية الكربون بالكتلة نفسها: $224/12 = 18.7\ \text{mol}$.', '["تساوي الكتلة لا يعني تساوي كمية المادة.","كُتبت الكتلة (g) على أنها كمية مادة.","عُكست النسبة بين الكتلتين الموليتين.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(35, 2, 'كتلة SO₂: $3.5\times64 = 224\ \text{kg}$، وكمية CO₂ بالكتلة نفسها: $224/44 = 5.09\ \text{kmol}$.', '["تساوي الكتلة لا يعني تساوي كمية المادة.","كُتبت الكتلة (kg) على أنها كمية مادة.","","عُكست النسبة بين الكتلتين الموليتين."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(36, 3, '$n(\text{Li}) = 3.00/7 = 0.429\ \text{mol}$، وفي كل ذرة 3 بروتونات و$7-3 = 4$ نيوترونات: عدد البروتونات $= 3\times0.429\times6\times10^{23} = 7.71\times10^{23}$، وعدد النيوترونات $= 4\times0.429\times6\times10^{23} = 1.03\times10^{24}$.', '["عوملت 3.00 g على أنها 1 mol من الذرات.","حُسب عدد الذرات فقط دون ضربه في عدد البروتونات والنيوترونات في كل ذرة.","بُدّل العددان: العدد الذري 3 يساوي عدد البروتونات، والنيوترونات = 7 − 3 = 4.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(37, 3, '$n = 11.6/58 = 0.200\ \text{mol}$، وفي كل ذرة $58-26 = 32$ نيوترونًا: $N = 32\times0.200\times6\times10^{23} = 3.84\times10^{24}$.', '["حُسب عدد البروتونات (26) بدل النيوترونات.","استُعمل العدد الكتلي 58 (بروتونات + نيوترونات) بدل عدد النيوترونات.","حُسب عدد الذرات فقط.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(38, 1, 'التريتيوم ³H: بروتون واحد ونيوترونان، وكتلته المولية 3 g/mol. $n = 1000/3 = 333.3\ \text{mol}$؛ البروتونات $= 2.00\times10^{26}$، والنيوترونات $= 4.00\times10^{26}$.', '["بُدّل العددان: في نواة التريتيوم بروتون واحد ونيوترونان.","","لم تُحوَّل 1.00 kg إلى 1000 g.","استُعملت الكتلة المولية 1 g/mol (للهيدروجين العادي) بدل 3 g/mol."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(39, 2, '$n = 100.0/35.5 = 2.82\ \text{mol}$. في Cl⁻ 17 بروتونًا و$17+1 = 18$ إلكترونًا: البروتونات $= 2.87\times10^{25}$، والإلكترونات $= 3.04\times10^{25}$.', '["طُرح الإلكترون بدل إضافته؛ الشحنة السالبة تعني إلكترونًا زائدًا.","حُسب عدد الأيونات فقط.","","عومل الأيون Cl⁻ معاملة الذرة المتعادلة؛ اكتسب الأيون إلكترونًا فصار عدد إلكتروناته 18."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(40, 2, '$n = 1000/24 = 41.67\ \text{mol}$. في Mg²⁺ 12 بروتونًا و$12-2 = 10$ إلكترونات: البروتونات $= 3.00\times10^{26}$، والإلكترونات $= 2.50\times10^{26}$.', '["أُضيف إلكترونان بدل طرحهما؛ الشحنة الموجبة تعني نقص الإلكترونات.","لم تُحوَّل 1.00 kg إلى 1000 g.","","عومل الأيون Mg²⁺ معاملة الذرة المتعادلة؛ فقد الأيون إلكترونين."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(41, 2, '$M(\text{Na}_2\text{O}) = 2\times23+16 = 62\ \text{g/mol}$، و$n = 1000/62 = 16.1\ \text{mol}$. في كل وحدة أيونا Na⁺ وأيون O²⁻ واحد: $N(\text{Na}^+) = 1.94\times10^{25}$، و$N(\text{O}^{2-}) = 9.68\times10^{24}$.', '["قُسمت الكتلة كلها على كتلة كل أيون منفردًا بدل الكتلة المولية للمركب.","بُدّلت النسبة بين الأيونين.","","أُهمل الرقم السفلي 2: في كل وحدة Na₂O أيونا صوديوم."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(42, 3, 'عدد الذرات $= \dfrac{2.0\times10^{23}}{8} = 2.5\times10^{22}$، فكمية المادة $= 2.5\times10^{22}/6\times10^{23} = 0.0417\ \text{mol}$، والكتلة $= 0.0417\times16 = 0.667\ \text{g}$.', '["ضُرب في عدد البروتونات بدل القسمة عليه.","قُسم على العدد الكتلي 16 بدل العدد الذري 8.","عومل عدد البروتونات على أنه عدد الذرات؛ في كل ذرة 8 بروتونات.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(43, 0, 'كل وحدة BaCl₂ فيها أيونا Cl⁻، فعدد الوحدات $= 5.0\times10^{22}$ و$n = 0.0833\ \text{mol}$. $M(\text{BaCl}_2) = 137.3 + 2\times35.5 = 208.3\ \text{g/mol}$، فالكتلة $= 0.0833\times208.3 = 17.4\ \text{g}$.', '["","حُسبت كتلة أيونات الكلوريد وحدها لا كتلة المركب.","ضُرب في 2 بدل القسمة عليه.","أُهمل أن كل وحدة BaCl₂ تحتوي أيوني كلوريد."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(44, 1, 'في كل وحدة Al₂O₃ ثلاثة أيونات O²⁻: عدد الوحدات $= 2.0\times10^{24}/3 = 6.67\times10^{23}$، و$n = 1.11\ \text{mol}$. $M(\text{Al}_2\text{O}_3) = 102\ \text{g/mol}$، فالكتلة $= 1.11\times102 = 113\ \text{g}$.', '["حُسبت كتلة أيونات الأكسيد وحدها.","","أُهمل أن كل وحدة Al₂O₃ تحتوي ثلاثة أيونات أكسيد.","قُسم على 2 (عدد أيونات الألومنيوم) بدل 3."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.043Z"}'::jsonb),
(45, 1, 'في Na⁺ $11-1 = 10$ إلكترونات، فعدد الأيونات $= 3\times10^{20}$، و$n = 5.0\times10^{-4}\ \text{mol}$، والكتلة $= 5.0\times10^{-4}\times23 = 0.0115\ \text{g} = 11.5\ \text{mg}$.', '["عومل عدد الإلكترونات على أنه عدد الأيونات.","","لم تُحوَّل الجرامات إلى مليجرامات.","استُعمل عدد إلكترونات الذرة المتعادلة (11) بدل الأيون Na⁺ (10)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.044Z"}'::jsonb),
(46, 1, 'في Na⁺ 11 بروتونًا (كالذرة)، فعدد الأيونات $= 3\times10^{21}/11 = 2.73\times10^{20}$، و$n = 4.55\times10^{-4}\ \text{mol}$، والكتلة $= 4.55\times10^{-4}\times23 = 0.0105\ \text{g} = 10.5\ \text{mg}$.', '["قُسم على العدد الكتلي 23 بدل العدد الذري 11.","","استُعمل عدد الإلكترونات في الأيون (10) بدل عدد البروتونات (11)؛ البروتونات لا تتغير بالتأين.","عومل عدد البروتونات على أنه عدد الأيونات."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.044Z"}'::jsonb)
) as v(number, ci, ex, dn, ac)
join public.questions x on x.objective_id = 6010101 and x.type = 'mcq' and x.number = v.number
on conflict (question_id) do nothing;

-- 1-2.json (19 سؤالًا)
insert into public.questions (objective_id, type, number, stem, stimulus, images, exam_year, options, thinking_level, question_kind, difficulty, source_ref, status, origin)
select 6010201, 'mcq', v.number, v.stem, null, v.images::jsonb, null, v.options::jsonb, v.tl, v.qk, v.diff, v.src, 'generated', 'nasmo_reference'
from (values
(1, 'ما كثافة البروم السائل عند 25 °C و0.101 MPa إذا كانت كتلة 2.50 cm³ منه 7.80 g؟

What is the density of liquid bromine at 25 °C and 0.101 MPa if 2.50 cm³ of it weighs 7.80 g?', null, '["0.321 g/cm³","0.312 g/cm³","3.12 g/cm³","19.5 g/cm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 2.15-A'),
(2, 'ما كثافة المغنيسيوم عند 25 °C و0.101 MPa إذا كانت كتلة 3.50 cm³ منه 6.1250 g؟

What is the density of magnesium at 25 °C and 0.101 MPa if 3.50 cm³ of it weighs 6.1250 g?', null, '["0.571 g/cm³","0.175 g/cm³","1.75 g/cm³","21.4 g/cm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 2.15-B'),
(3, 'ما كثافة محلول مجهول إذا كانت كتلة 300.0 cm³ منه 375.0 g؟

What is the density of an unknown solution if 300.0 cm³ of it weighs 375.0 g?', null, '["1.25 g/cm³","1.13×10⁵ g/cm³","0.800 g/cm³","0.125 g/cm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 2.15-C'),
(4, 'ما كتلة 5.00 cm³ من الزئبق إذا كانت كثافته 13.6 g/cm³؟

What is the mass of 5.00 cm³ mercury if its density is 13.6 g/cm³?', null, '["0.368 g","0.0680 g","68.0 g","2.72 g"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 2.16-A'),
(5, 'ما كتلة 500.0 cm³ من محلول كثافته 1.05 kg/dm³؟

What is the mass of 500.0 cm³ of a solution if its density is 1.05 kg/dm³?', null, '["525 g","5.25×10⁵ g","0.525 g","476 g"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 2.16-B'),
(6, 'ما كتلة 8.00 dm³ من الألومنيوم إذا كانت كثافته 2.70 kg/dm³؟

What is the mass of 8.00 dm³ aluminum if its density is 2.70 kg/dm³?', null, '["2.96 kg","2.16×10⁴ kg","2.70 kg","21.6 kg"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 2.16-C'),
(7, 'ما حجم 5.00 g من الزئبق إذا كانت كثافته 13.6 kg/dm³؟

What is the volume of 5.00 g mercury if its density is 13.6 kg/dm³?', null, '["3.68×10⁻⁴ cm³","0.368 cm³","2.72 cm³","68.0 cm³"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 2.17-A'),
(8, 'ما حجم 1.0000 g من غاز الهيدروجين إذا كانت كثافته 0.082 g/dm³؟

What is the volume of 1.0000 g hydrogen gas if its density is 0.082 g/dm³?', null, '["1.22 dm³","0.0820 dm³","1.22×10⁴ dm³","12.2 dm³"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 2.17-B'),
(9, 'ما حجم 4.00 kg من محلول كثافته 1.36 kg/dm³؟

What is the volume of 4.00 kg of a solution if its density is 1.36 kg/dm³?', null, '["0.340 dm³","2.94 dm³","5.44 dm³","2940 dm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 2.17-C'),
(10, 'ما كتلة مكعب من الجرافيت طول ضلعه 1.00 cm؟ (كثافة الجرافيت 2.26 g/cm³)

What is the mass of a graphite cube whose side length is 1.00 cm? ρ(graphite) = 2.26 g/cm³', null, '["6.78 g","2.26 g","13.6 g","0.442 g"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 2.18-A'),
(11, 'ما كتلة كرة من الحديد قطرها 1.00 cm؟ (كثافة الحديد 7.80 g/cm³)

What is the mass of an iron ball if its diameter is 1.00 cm? ρ(iron) = 7.80 g/cm³', null, '["32.7 g","6.13 g","7.80 g","4.08 g"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 2.18-B'),
(12, 'هل يتسع دورق حجمه 100 cm³ لـ 100.0 g من محلول كثافته 1.25 kg/dm³؟

Is there enough room for 100.0 g of a solution with a density of 1.25 kg/dm³ in a 100 cm³ flask?', null, '["نعم، حجم المحلول 80.0 cm³ · Yes (80.0 cm³)","يتسع تمامًا، حجمه 100 cm³ · Exactly 100 cm³","لا يمكن الحكم دون معرفة درجة الحرارة · Cannot be decided","لا، حجم المحلول 125 cm³ · No (125 cm³)"]'::jsonb, 'تطبيق', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 2.19-A'),
(13, 'هل يتسع أنبوب اختبار حجمه 20 cm³ لـ 0.25 kg من الزئبق عند 25 °C؟ (ρ(Hg) = 13.6 g/cm³)

Is there enough room for 0.25 kg mercury at 25 °C in a 20 cm³ test tube? ρ(Hg) = 13.6 g/cm³', null, '["نعم، حجم الزئبق 18.4 cm³ · Yes (18.4 cm³)","نعم، حجم الزئبق 0.0184 cm³ · Yes (0.0184 cm³)","لا، حجم الزئبق 250 cm³ · No (250 cm³)","لا، حجم الزئبق 34.0 cm³ · No (34.0 cm³)"]'::jsonb, 'تطبيق', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 2.19-B'),
(14, 'كم جزيء هيدروجين في 5.00 cm³ من غاز الهيدروجين عند 25 °C و0.101 MPa إذا كانت كثافته في هذه الحالة 0.082 g/dm³؟

How many hydrogen molecules does 5.00 cm³ hydrogen gas contain at 25 °C, 0.101 MPa if in this state its density is 0.082 g/dm³?', null, '["1.23×10²³","2.46×10²⁰","2.05×10⁻⁴","1.23×10²⁰"]'::jsonb, 'تطبيق', 'حساب', 'صعب', 'How to Get an A in Chemistry? (Villányi) · 2.20-A'),
(15, 'كم جزيئًا في 4.00 cm³ من البروم Br₂؟ (ρ(Br₂) = 3.12 g/cm³)

How many molecules does 4.00 cm³ bromine contain? ρ(Br₂) = 3.12 g/cm³', null, '["4.68×10²²","9.36×10²²","4.81×10²¹","0.0780"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 2.20-B'),
(16, 'كم جزيء بروم في 5.00 cm³ من البروم إذا كانت كثافته 3.12 kg/dm³؟

How many bromine molecules does 5.00 cm³ bromine contain if its density is 3.12 kg/dm³?', null, '["1.17×10²³","6.01×10²¹","0.0975","5.85×10²²"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 2.21-A'),
(17, 'كم ذرة مغنيسيوم في 5.00 cm³ من المغنيسيوم إذا كانت كثافته 1.75 kg/dm³؟

How many magnesium atoms does 5.00 cm³ magnesium contain if its density is 1.75 kg/dm³?', null, '["0.365","2.19×10²³","1.09×10²³","7.14×10²²"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 2.21-B'),
(18, 'أيهما يحتوي ذرات فلز أكثر: 10.0 cm³ مغنيسيوم أم 10.0 cm³ ألومنيوم؟ (ρ(Al) = 2.70 g/cm³، ρ(Mg) = 1.75 g/cm³)

Which contains more metal atoms: 10.0 cm³ magnesium or 10.0 cm³ aluminum? ρ(Al) = 2.70 g/cm³; ρ(Mg) = 1.75 g/cm³', null, '["10.0 cm³ Al","لا يمكن التحديد (Cannot be determined)","10.0 cm³ Mg","متساويان (Equal)"]'::jsonb, 'تحليل', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 2.22-A'),
(19, 'أيهما يحتوي وحدات بنائية (جسيمات) أكثر: 4.0 cm³ بروم أم 4.0 cm³ زئبق؟ (ρ(Br₂) = 3.12 g/cm³، ρ(Hg) = 13.6 g/cm³)

Which contains more elementary entities: 4.0 cm³ bromine or 4.0 cm³ mercury? ρ(Br₂) = 3.12 g/cm³; ρ(Hg) = 13.6 g/cm³', null, '["متساويان (Equal)","لا يمكن التحديد (Cannot be determined)","4.0 cm³ Hg","4.0 cm³ Br₂"]'::jsonb, 'تحليل', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 2.22-B')
) as v(number, stem, images, options, tl, qk, diff, src)
where not exists (select 1 from public.questions x where x.objective_id = 6010201 and x.type = 'mcq' and x.number = v.number);
insert into public.question_answers (question_id, correct_index, explanation, distractor_notes, auto_check)
select x.id, v.ci, v.ex, v.dn::jsonb, v.ac::jsonb
from (values
(1, 2, 'الكثافة = الكتلة ÷ الحجم: $\rho = \dfrac{m}{V} = \dfrac{7.8\ \text{g}}{2.5\ \text{cm}^3} = 3.12\ \text{g/cm}^3$.', '["قُسم الحجم على الكتلة؛ الكثافة = الكتلة ÷ الحجم.","خطأ في موضع الفاصلة العشرية.","","ضُربت الكتلة في الحجم بدل القسمة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(2, 2, 'الكثافة = الكتلة ÷ الحجم: $\rho = \dfrac{m}{V} = \dfrac{6.125\ \text{g}}{3.5\ \text{cm}^3} = 1.75\ \text{g/cm}^3$.', '["قُسم الحجم على الكتلة؛ الكثافة = الكتلة ÷ الحجم.","خطأ في موضع الفاصلة العشرية.","","ضُربت الكتلة في الحجم بدل القسمة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(3, 0, 'الكثافة = الكتلة ÷ الحجم: $\rho = \dfrac{m}{V} = \dfrac{375\ \text{g}}{300\ \text{cm}^3} = 1.25\ \text{g/cm}^3$.', '["","ضُربت الكتلة في الحجم بدل القسمة.","قُسم الحجم على الكتلة؛ الكثافة = الكتلة ÷ الحجم.","خطأ في موضع الفاصلة العشرية."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(4, 2, 'الكتلة = الكثافة × الحجم: $m = \rho\times V = 13.6\ \text{g/cm}^3\times5.00\ \text{cm}^3 = 68.0\ \text{g}$.', '["قُسم الحجم على الكثافة؛ الكتلة = الكثافة × الحجم.","حُوّلت الوحدة دون حاجة؛ الكثافة بوحدة g/cm³ والحجم بوحدة cm³.","","قُسمت الكثافة على الحجم."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(5, 0, 'الكثافة $1.05\ \text{kg/dm}^3 = 1.05\ \text{g/cm}^3$ (لأن 1 kg = 1000 g و1 dm³ = 1000 cm³)، فـ $m = 1.05\times500.0 = 525\ \text{g}$.', '["","لم يُنتبه إلى أن 1 kg/dm³ = 1 g/cm³، فضُرب في 1000.","حُسبت الكتلة بالكيلوجرام وكُتبت بالجرام.","قُسم الحجم على الكثافة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(6, 3, 'الكتلة = الكثافة × الحجم: $m = \rho\times V = 2.70\ \text{kg/dm}^3\times8.00\ \text{dm}^3 = 21.6\ \text{kg}$.', '["قُسم الحجم على الكثافة.","كُتب الناتج بالجرام مع وحدة kg.","كُتبت كتلة 1 dm³ فقط.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(7, 1, 'الحجم = الكتلة ÷ الكثافة: $13.6\ \text{kg/dm}^3 = 13.6\ \text{g/cm}^3$، فـ $V = \dfrac{m}{\rho} = \dfrac{5.00}{13.6} = 0.368\ \text{cm}^3$.', '["حُوّلت الوحدة مرة زائدة؛ 13.6 kg/dm³ = 13.6 g/cm³.","","قُسمت الكثافة على الكتلة.","ضُربت الكتلة في الكثافة؛ الحجم = الكتلة ÷ الكثافة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(8, 3, 'الحجم = الكتلة ÷ الكثافة: $V = \dfrac{m}{\rho} = \dfrac{1.0000\ \text{g}}{0.082\ \text{g/dm}^3} = 12.2\ \text{dm}^3$. كثافة الغازات صغيرة جدًا، فكتلة صغيرة تشغل حجمًا كبيرًا.', '["خطأ في موضع الفاصلة العشرية للكثافة.","ضُربت الكتلة في الكثافة.","حُوّل الحجم إلى cm³ وكُتب بوحدة dm³.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(9, 1, 'الحجم = الكتلة ÷ الكثافة: $V = \dfrac{m}{\rho} = \dfrac{4.00\ \text{kg}}{1.36\ \text{kg/dm}^3} = 2.94\ \text{dm}^3$.', '["قُسمت الكثافة على الكتلة.","","ضُربت الكتلة في الكثافة.","حُوّل الحجم إلى cm³ وكُتب بوحدة dm³."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(10, 1, 'حجم المكعب $= (1.00\ \text{cm})^3 = 1.00\ \text{cm}^3$، فالكتلة $= 2.26\times1.00 = 2.26\ \text{g}$.', '["استُعمل 3 × طول الضلع بدل مكعبه.","","حُسبت مساحة الأوجه الستة بدل الحجم.","قُسم الحجم على الكثافة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(11, 3, 'نصف القطر $r = 0.500\ \text{cm}$، فحجم الكرة $V = \tfrac{4}{3}\pi r^3 = 0.524\ \text{cm}^3$، والكتلة $= 7.80\times0.524 = 4.08\ \text{g}$.', '["عومل القطر على أنه نصف القطر في قانون حجم الكرة.","استُعملت مساحة الدائرة $\\pi r^2$ بدل حجم الكرة.","عوملت الكرة كأن حجمها 1 cm³.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(12, 0, '$1.25\ \text{kg/dm}^3 = 1.25\ \text{g/cm}^3$، فـ $V = 100.0/1.25 = 80.0\ \text{cm}^3 < 100\ \text{cm}^3$؛ فالدورق يتسع.', '["","عوملت كثافة المحلول كأنها 1 g/cm³ مثل الماء.","الكثافة معطاة، فالحجم يُحسب مباشرة.","ضُربت الكتلة في الكثافة بدل القسمة عليها."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(13, 0, '$V = \dfrac{250\ \text{g}}{13.6\ \text{g/cm}^3} = 18.4\ \text{cm}^3 < 20\ \text{cm}^3$؛ فالأنبوب يتسع.', '["","لم تُحوَّل 0.25 kg إلى 250 g.","عومل الزئبق كأن كثافته 1 g/cm³.","ضُربت الكتلة بالكيلوجرام في الكثافة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(14, 3, '$V = 5.00\ \text{cm}^3 = 0.00500\ \text{dm}^3$؛ $m = 0.082\times0.00500 = 4.1\times10^{-4}\ \text{g}$؛ $n = m/2 = 2.05\times10^{-4}\ \text{mol}$؛ $N = n\times N_A = 1.23\times10^{20}$.', '["لم يُحوَّل الحجم من cm³ إلى dm³.","استُعملت الكتلة المولية 1 g/mol (ذرة H) بدل 2 g/mol لجزيء H₂.","توقف الحل عند كمية المادة.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(15, 0, '$m = \rho V = 3.12\times4 = 12.5\ \text{g}$ (لأن 3.12 kg/dm³ = 3.12 g/cm³)؛ $n = m/M = 12.5/160 = 0.0780\ \text{mol}$؛ $N = n\times N_A = 4.68\times10^{22}$.', '["","استُعملت الكتلة المولية لذرة Br (80 g/mol) بدل جزيء Br₂ (160 g/mol).","قُسم الحجم على الكثافة لحساب الكتلة بدل الضرب.","توقف الحل عند كمية المادة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(16, 3, '$m = \rho V = 3.12\times5 = 15.6\ \text{g}$ (لأن 3.12 kg/dm³ = 3.12 g/cm³)؛ $n = m/M = 15.6/160 = 0.0975\ \text{mol}$؛ $N = n\times N_A = 5.85\times10^{22}$.', '["استُعملت الكتلة المولية لذرة Br (80 g/mol) بدل جزيء Br₂ (160 g/mol).","قُسم الحجم على الكثافة لحساب الكتلة بدل الضرب.","توقف الحل عند كمية المادة.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(17, 1, '$m = \rho V = 1.75\times5 = 8.75\ \text{g}$ (لأن 1.75 kg/dm³ = 1.75 g/cm³)؛ $n = m/M = 8.75/24 = 0.365\ \text{mol}$؛ $N = n\times N_A = 2.19\times10^{23}$.', '["توقف الحل عند كمية المادة.","","عومل المغنيسيوم كأنه جزيء ثنائي الذرة Mg₂؛ الفلز يتكون من ذرات مفردة.","قُسم الحجم على الكثافة لحساب الكتلة بدل الضرب."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(18, 0, '$n(\text{Mg}) = \dfrac{1.75\times10.0}{24} = 0.729\ \text{mol}$، و$n(\text{Al}) = \dfrac{2.70\times10.0}{27} = 1.00\ \text{mol}$؛ فالألومنيوم يحتوي ذرات أكثر.', '["","الكثافة والكتلة المولية معلومتان، فالمقارنة ممكنة بالحساب.","كمية Mg $= 17.5/24 = 0.729\\ \\text{mol}$ أقل من كمية Al $= 27.0/27 = 1.00\\ \\text{mol}$.","تساوي الحجم لا يعني تساوي عدد الذرات؛ الكثافة والكتلة المولية مختلفتان."]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb),
(19, 2, 'الوحدة البنائية للبروم جزيء Br₂ (160 g/mol) وللزئبق ذرة Hg (200.6 g/mol): $n(\text{Br}_2) = \dfrac{3.12\times4.0}{160} = 0.078\ \text{mol}$، و$n(\text{Hg}) = \dfrac{13.6\times4.0}{200.6} = 0.271\ \text{mol}$؛ فالزئبق أكثر.', '["تساوي الحجم لا يعني تساوي عدد الجسيمات.","الكثافة والكتلة المولية معلومتان، فالمقارنة ممكنة.","","جزيئات Br₂: $12.5/160 = 0.078\\ \\text{mol}$، أقل من ذرات Hg: $54.4/200.6 = 0.271\\ \\text{mol}$."]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.045Z"}'::jsonb)
) as v(number, ci, ex, dn, ac)
join public.questions x on x.objective_id = 6010201 and x.type = 'mcq' and x.number = v.number
on conflict (question_id) do nothing;

-- 1-21.json (1 سؤالًا)
insert into public.questions (objective_id, type, number, stem, stimulus, images, exam_year, options, thinking_level, question_kind, difficulty, source_ref, status, origin)
select 6012101, 'mcq', v.number, v.stem, null, v.images::jsonb, null, v.options::jsonb, v.tl, v.qk, v.diff, v.src, 'generated', 'nasmo_reference'
from (values
(1, 'في إطار توجه المملكة العربية السعودية نحو رفع كفاءة العمليات الصناعية، أُجري فحص مخبري دقيق لسبيكة من الألومنيوم–النحاس تُستخدم في تصنيع هياكل الطائرات. تتكون كتلة السبيكة من 93.7% ألومنيوم (Al) و6.3% نحاس (Cu)، وتبلغ كثافتها 2.85 g/cm³. استخدم مهندس الجودة قطعة من هذه السبيكة حجمها 0.691 cm³، وأُدخلت في تفاعل مع كمية فائضة من حمض الهيدروكلوريك (HCl) داخل الجهاز الموضح بالشكل أدناه. بافتراض أن الألومنيوم وحده يتفاعل تفاعلًا كاملًا لإنتاج غاز الهيدروجين (H₂)، بينما يبقى النحاس خاملًا ولا يشارك في التفاعل، أظهرت النتائج العملية أن كتلة غاز الهيدروجين التي جُمعت فعليًا بلغت 0.186 g. ما المردود المئوي لهذا التفاعل؟

As part of the Kingdom of Saudi Arabia’s efforts to improve the efficiency of industrial processes, a careful laboratory test was carried out on an aluminum–copper alloy used in the manufacture of aircraft structures. The alloy contains 93.7% aluminum (Al) and 6.3% copper (Cu) by mass, and its density is 2.85 g/cm³. A quality engineer used a piece of the alloy with a volume of 0.691 cm³, which was reacted with an excess amount of hydrochloric acid (HCl) in the apparatus shown below. If only aluminum reacts completely to produce hydrogen gas (H₂), while copper remains unreactive, the experimental results showed that the actual mass of hydrogen gas collected was 0.186 g. What is the percent yield of this reaction?', '[{"src":"qimg/nasmo/al-hcl-h2-collection.jpg","alt":"جهاز جمع غاز الهيدروجين: حمض HCl يُصب على الألومنيوم في دورق، والغاز يُجمع بإزاحة الماء في مخبار مقلوب"}]'::jsonb, '["84 %","95 %","80 %","91 %"]'::jsonb, 'تحليل', 'حساب', 'صعب', 'سؤال نموذجي من مالك المشروع (صياغة نسمو)')
) as v(number, stem, images, options, tl, qk, diff, src)
where not exists (select 1 from public.questions x where x.objective_id = 6012101 and x.type = 'mcq' and x.number = v.number);
insert into public.question_answers (question_id, correct_index, explanation, distractor_notes, auto_check)
select x.id, v.ci, v.ex, v.dn::jsonb, v.ac::jsonb
from (values
(1, 3, 'المعادلة الموزونة: 2Al + 6HCl → 2AlCl₃ + 3H₂. كتلة السبيكة $= \rho V = 2.85\times0.691 = 1.97\ \text{g}$، وكتلة الألومنيوم $= 0.937\times1.97 = 1.85\ \text{g}$، فـ $n(\text{Al}) = 1.85/27 = 0.0683\ \text{mol}$. من المعادلة $n(\text{H}_2) = \tfrac{3}{2}n(\text{Al}) = 0.103\ \text{mol}$، والكتلة النظرية $= 0.103\times2 = 0.205\ \text{g}$. المردود المئوي $= \dfrac{\text{الفعلي}}{\text{النظري}}\times100 = \dfrac{0.186}{0.205}\times100 \approx 91\%$.', '["قريب مما ينتج (≈ 85%) إذا عوملت كتلة السبيكة كلها كأنها ألومنيوم وأُهمل أن النحاس 6.3% لا يتفاعل.","أكبر من الناتج الصحيح؛ تحقّق من حساب الكتلة النظرية للهيدروجين (0.205 g).","لا ينتج عن الحساب الصحيح؛ تحقّق من نسبة المولات بين Al وH₂ في المعادلة الموزونة (2 : 3).",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.046Z"}'::jsonb)
) as v(number, ci, ex, dn, ac)
join public.questions x on x.objective_id = 6012101 and x.type = 'mcq' and x.number = v.number
on conflict (question_id) do nothing;

-- 1-3.json (4 سؤالًا)
insert into public.questions (objective_id, type, number, stem, stimulus, images, exam_year, options, thinking_level, question_kind, difficulty, source_ref, status, origin)
select 6010301, 'mcq', v.number, v.stem, null, v.images::jsonb, null, v.options::jsonb, v.tl, v.qk, v.diff, v.src, 'generated', 'nasmo_reference'
from (values
(1, 'خزانان حجم كل منهما 11.5 dm³، في أحدهما هيدروجين وفي الآخر كلور، عند 29 °C و0.458 MPa. إذا كانت كمية الهيدروجين 2.1 mol، فما كمية الكلور في الخزان الآخر؟

There are two tanks whose volume is 11.5 dm³, one containing hydrogen, the other chlorine gas, at 29 °C and 0.458 MPa. The amount of hydrogen is 2.1 mol. What is the amount of chlorine in the other tank?', null, '["74.6 mol","0.059 mol","2.1 mol","4.2 mol"]'::jsonb, 'فهم', 'مفهوم', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 3.23-A'),
(2, 'خزانان حجم كل منهما 4.7 dm³، في أحدهما أكسجين وفي الآخر نيتروجين، عند 15 °C و0.615 MPa. ما العلاقة بين عدد جزيئات النيتروجين وعدد جزيئات الأكسجين؟

There are two tanks whose volume is 4.7 dm³, one containing oxygen, the other nitrogen gas, at 15 °C and 0.615 MPa. How does the number of nitrogen molecules compare with the number of oxygen molecules?', null, '["جزيئات N₂ أكثر بنسبة 32 : 28 · N₂ more by 32 : 28","لا يمكن المقارنة دون معرفة الكتلتين · Cannot be compared","متساويان · They are equal","جزيئات O₂ أكثر بنسبة 32 : 28 · O₂ more by 32 : 28"]'::jsonb, 'فهم', 'مفهوم', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 3.23-B'),
(3, 'خزانان حجم كل منهما 2.3 dm³، في أحدهما هيدروجين وفي الآخر كلور، عند 17 °C و22.67 MPa. ما كتلة الكلور إذا كانت كتلة الهيدروجين في الخزان الآخر 42.0 g؟

There are two tanks whose volume is 2.3 dm³, one containing hydrogen, the other chlorine gas, at 17 °C and 22.67 MPa. What is the mass of chlorine if the mass of hydrogen in the other tank is 42.0 g?', null, '["1.49 kg","0.0420 kg","1.18 kg","0.746 kg"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 3.24-A'),
(4, 'ثلاثة خزانات متساوية الحجم فيها هيدروجين وميثان وهيليوم على الترتيب، عند درجة الحرارة والضغط نفسيهما. كتلة كل خزان فارغ 20.0 kg، وكتلة خزان الميثان 22.4 kg. كم كيلوجرامًا من الهيدروجين ومن الهيليوم في الخزانين الآخرين؟

There are three tanks of the same volume containing hydrogen, methane and helium gas respectively. The mass of the empty tanks is 20.0 kg; their temperature and pressure are the same. The mass of the tank containing methane is 22.4 kg. How many kg hydrogen and helium do the other tanks contain?', null, '["H₂: 0.300 kg · He: 0.600 kg","H₂: 0.600 kg · He: 0.300 kg","H₂: 2.40 kg · He: 2.40 kg","H₂: 0.150 kg · He: 0.600 kg"]'::jsonb, 'تحليل', 'حساب', 'صعب', 'How to Get an A in Chemistry? (Villányi) · 3.24-B')
) as v(number, stem, images, options, tl, qk, diff, src)
where not exists (select 1 from public.questions x where x.objective_id = 6010301 and x.type = 'mcq' and x.number = v.number);
insert into public.question_answers (question_id, correct_index, explanation, distractor_notes, auto_check)
select x.id, v.ci, v.ex, v.dn::jsonb, v.ac::jsonb
from (values
(1, 2, 'وفق قانون أفوجادرو: الحجوم المتساوية من الغازات عند درجة الحرارة والضغط نفسيهما تحتوي العدد نفسه من الجزيئات، فكمية الكلور = كمية الهيدروجين = 2.1 mol.', '["ضُربت في نسبة الكتل المولية (71/2)؛ قانون أفوجادرو يساوي بين أعداد الجزيئات لا الكتل.","قُسمت على نسبة الكتل المولية.","","عوملت ذرات الكلور بدل جزيئاته."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.046Z"}'::jsonb),
(2, 2, 'الغازان في الحجم نفسه وعند درجة الحرارة والضغط نفسيهما، فوفق قانون أفوجادرو يحتويان العدد نفسه من الجزيئات.', '["نسبة الكتل المولية تحدد الكتلة لا عدد الجزيئات عند تساوي الحجم والظروف.","قانون أفوجادرو يكفي للمقارنة دون الكتل.","","عدد الجزيئات لا يعتمد على نوع الغاز عند تساوي الحجم والضغط ودرجة الحرارة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.046Z"}'::jsonb),
(3, 0, '$n(\text{H}_2) = 42.0/2 = 21.0\ \text{mol}$ = $n(\text{Cl}_2)$ (قانون أفوجادرو)، فكتلة الكلور $= 21.0\times71 = 1491\ \text{g} \approx 1.49\ \text{kg}$.', '["","عُدّت الكتلتان متساويتين؛ قانون أفوجادرو يساوي بين أعداد الجزيئات.","عُكست النسبة بين الكتلتين الموليتين.","استُعملت الكتلة المولية لذرة Cl (35.5) بدل جزيء Cl₂ (71)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.046Z"}'::jsonb),
(4, 0, 'كتلة الميثان $= 22.4 - 20.0 = 2.4\ \text{kg}$، فكمية المادة $= 2400/16 = 150\ \text{mol}$، وهي نفسها في كل خزان (قانون أفوجادرو): $m(\text{H}_2) = 150\times2 = 300\ \text{g} = 0.300\ \text{kg}$، و$m(\text{He}) = 150\times4 = 600\ \text{g} = 0.600\ \text{kg}$.', '["","بُدّلت الكتلتان؛ الكتلة المولية للهيليوم (4) ضعف الهيدروجين (2).","عُدّت الكتل متساوية؛ المتساوي هو كمية المادة.","استُعملت الكتلة المولية لذرة H بدل جزيء H₂."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.046Z"}'::jsonb)
) as v(number, ci, ex, dn, ac)
join public.questions x on x.objective_id = 6010301 and x.type = 'mcq' and x.number = v.number
on conflict (question_id) do nothing;

-- 1-4.json (26 سؤالًا)
insert into public.questions (objective_id, type, number, stem, stimulus, images, exam_year, options, thinking_level, question_kind, difficulty, source_ref, status, origin)
select 6010401, 'mcq', v.number, v.stem, null, v.images::jsonb, null, v.options::jsonb, v.tl, v.qk, v.diff, v.src, 'generated', 'nasmo_reference'
from (values
(1, 'ما حجم 0.5 mol من الميثان في الظروف العادية؟

What is the volume of 0.5 mol methane in normal state?', null, '["22.4 dm³","11.2 dm³","0.0223 dm³","12.3 dm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 4.25-A'),
(2, 'ما حجم 0.5 mol من غاز الكلور في الظروف العادية؟

What is the volume of 0.5 mol chlorine gas in normal state?', null, '["11.2 dm³","35.5 dm³","12.3 dm³","5.60 dm³"]'::jsonb, 'فهم', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 4.25-B'),
(3, 'ما حجم 0.5 mol من غاز الكلور في الظروف القياسية؟

What is the volume of 0.5 mol chlorine gas in standard state?', null, '["24.5 dm³","12.3 dm³","0.0204 dm³","11.2 dm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 4.25-C'),
(4, 'ما حجم 0.5 kmol من غاز الكلور في الظروف القياسية؟

What is the volume of 0.5 kmol chlorine gas in standard state?', null, '["0.0245 m³","11.2 m³","12.3 m³","0.0204 m³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 4.25-D'),
(5, 'ما حجم 6×10²² جزيء ميثان في الظروف العادية؟

What is the volume of 6×10²² methane molecules in normal state?', null, '["22.4 dm³","4.46×10⁻³ dm³","2.45 dm³","2.24 dm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 4.26-A'),
(6, 'ما حجم 6×10²² جزيء كلور في الظروف القياسية؟

What is the volume of 6×10²² chlorine molecules in standard state?', null, '["24.5 dm³","2.45 dm³","4.08×10⁻³ dm³","2.24 dm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 4.26-C'),
(7, 'ما حجم 3.6×10²⁴ جزيء ميثان في الظروف القياسية؟

What is the volume of 3.6×10²⁴ methane molecules in standard state?', null, '["134 dm³","147 dm³","0.245 dm³","24.5 dm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 4.26-D'),
(8, 'ما حجم 5.00 g من الهيدروجين في الظروف القياسية؟

What is the volume of 5.00 g hydrogen in standard state?', null, '["0.102 dm³","56.0 dm³","24.5 dm³","61.3 dm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 4.27-A'),
(9, 'ما حجم 5.00 g من الميثان في الظروف القياسية؟

What is the volume of 5.00 g methane in standard state?', null, '["7.00 dm³","24.5 dm³","0.0128 dm³","7.66 dm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 4.27-B'),
(10, 'ما كمية المادة في 6.00 dm³ من الميثان في الظروف العادية؟

What is the amount of substance of 6.00 dm³ methane in normal state?', null, '["134 mol","2.68×10⁻⁴ mol","0.268 mol","0.245 mol"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 4.28-A'),
(11, 'ما كمية المادة في 6.00 dm³ من الكلور في الظروف القياسية؟

What is the amount of substance of 6.00 dm³ chlorine in standard state?', null, '["147 mol","0.268 mol","0.245 mol","2.45×10⁻⁴ mol"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 4.28-C'),
(12, 'ما كمية المادة في 3.5 m³ من الميثان في الظروف القياسية؟

What is the amount of substance of 3.5 m³ methane in standard state?', null, '["143 mol","1.43×10⁵ mol","156 mol","8.58×10⁴ mol"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 4.28-D'),
(13, 'كم جزيئًا في 6.00 dm³ من الميثان في الظروف القياسية؟

How many molecules does 6.00 dm³ methane contain in standard state?', null, '["1.47×10²⁰","0.245","1.61×10²³","1.47×10²³"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 4.29-A'),
(14, 'كم جزيئًا في 6.00 m³ من الهيدروجين في الظروف القياسية؟

How many molecules does 6.00 m³ hydrogen contain in standard state?', null, '["1.61×10²⁶","1.47×10²⁶","1.47×10²⁹","245"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 4.29-B'),
(15, 'كم جزيئًا في 5.00 cm³ من الكلور في الظروف القياسية؟

How many molecules does 5.00 cm³ chlorine contain in standard state?', null, '["1.22×10²³","1.34×10²⁰","1.22×10²⁰","2.04×10⁻⁴"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 4.29-C'),
(16, 'ما كتلة 4.00 dm³ من الميثان في الظروف القياسية؟

What is the mass of 4.00 dm³ methane in standard state?', null, '["2.61 g","1.96 g","64.0 g","2.86 g"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 4.30-A'),
(17, 'ما كتلة 4.00 cm³ من الهيدروجين في الظروف القياسية؟

What is the mass of 4.00 cm³ hydrogen in standard state?', null, '["327 mg","0.327 mg","0.357 mg","0.163 mg"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 4.30-B'),
(18, 'ما كتلة 6.5 m³ من النيتروجين في الظروف القياسية؟

What is the mass of 6.5 m³ nitrogen in standard state?', null, '["7.43 kg","3.71 kg","8.12 kg","7430 kg"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 4.30-C'),
(19, 'أيهما يشغل حجمًا أكبر في الظروف نفسها: 1.0 g ميثان أم 1.0 g غاز كلور؟

Which has the greater volume in the same state: 1.0 g methane or 1.0 g chlorine gas?', null, '["لا يمكن التحديد (Cannot be determined)","1.0 g Cl₂","متساويان (Equal)","1.0 g CH₄"]'::jsonb, 'فهم', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 4.31-A'),
(20, 'أيهما يشغل حجمًا أكبر في الظروف نفسها: 5.0 g ثاني أكسيد الكربون أم 5.0 g ثاني أكسيد الكبريت؟

Which has the greater volume in the same state: 5.0 g carbon dioxide or 5.0 g sulfur dioxide gas?', null, '["5.0 g SO₂","متساويان (Equal)","5.0 g CO₂","لا يمكن التحديد (Cannot be determined)"]'::jsonb, 'فهم', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 4.31-B'),
(21, 'أيهما يشغل حجمًا أكبر في الظروف نفسها: 1.0 kg هيليوم أم 0.5 kg هيدروجين؟

Which has the greater volume in the same state: 1.0 kg helium or 0.5 kg hydrogen gas?', null, '["1.0 kg He","لا يمكن التحديد (Cannot be determined)","0.5 kg H₂","متساويان (Equal)"]'::jsonb, 'تحليل', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 4.31-C'),
(22, 'أيهما أكبر كتلة في الظروف نفسها: 1.0 dm³ ميثان أم 1.0 dm³ غاز كلور؟

Which has the greater mass in the same state: 1.0 dm³ methane or 1.0 dm³ chlorine gas?', null, '["متساويان (Equal)","1.0 dm³ CH₄","1.0 dm³ Cl₂","لا يمكن التحديد (Cannot be determined)"]'::jsonb, 'فهم', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 4.32-A'),
(23, 'أيهما أكبر كتلة في الظروف نفسها: 15.0 cm³ أرجون أم 35.0 cm³ هيدروجين؟

Which has the greater mass in the same state: 15.0 cm³ argon or 35.0 cm³ hydrogen gas?', null, '["35.0 cm³ H₂","متساويان (Equal)","15.0 cm³ Ar","لا يمكن التحديد (Cannot be determined)"]'::jsonb, 'تحليل', 'مقارنة', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 4.32-C'),
(24, 'كم جرامًا من الميثان يشغل الحجم نفسه الذي يشغله 17.75 g من غاز الكلور في الظروف نفسها؟

How many grams of methane have the same volume as 17.75 g chlorine gas in the same state?', null, '["17.8 g","78.8 g","4.00 g","8.00 g"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 4.33-B'),
(25, 'بخار عنصر يتكون من جزيئات ثنائية الذرة. كتلة 100.0 cm³ من هذا الغاز في الظروف القياسية 0.653 g. ما العنصر؟

The vapor of an element consists of diatomic molecules. The mass of 100.0 cm³ of the gas in standard state is 0.653 g. Which element is this?', null, '["البروم (Br₂) · Bromine","اليود (I₂) · Iodine","الكلور (Cl₂) · Chlorine","الأكسجين (O₂) · Oxygen"]'::jsonb, 'تحليل', 'استنتاج', 'صعب', 'How to Get an A in Chemistry? (Villányi) · 4.34-A'),
(26, 'كتلة 1.00 dm³ من غاز الهيليوم في الظروف القياسية 0.1630 g. كم ذرة يتكون منها جزيء الهيليوم؟

The mass of 1.00 dm³ helium gas in standard state is 0.1630 g. How many atoms build up a helium molecule?', null, '["4","3","2","1"]'::jsonb, 'تحليل', 'استنتاج', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 4.34-B')
) as v(number, stem, images, options, tl, qk, diff, src)
where not exists (select 1 from public.questions x where x.objective_id = 6010401 and x.type = 'mcq' and x.number = v.number);
insert into public.question_answers (question_id, correct_index, explanation, distractor_notes, auto_check)
select x.id, v.ci, v.ex, v.dn::jsonb, v.ac::jsonb
from (values
(1, 1, '$V = n\times V_m = 0.5000\ \text{mol}\times22.41\ \text{dm}^3\text{/mol} = 11.2\ \text{dm}^3$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["كُتب الحجم المولاري (حجم 1 mol) دون الضرب في كمية المادة.","","قُسمت كمية المادة على الحجم المولاري بدل الضرب.","استُعمل الحجم المولاري للظروف الأخرى (القياسية 24.5 dm³/mol)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(2, 0, 'الحجم المولاري لا يعتمد على نوع الغاز: $V = 0.5\times22.41 = 11.2\ \text{dm}^3$، وهو حجم 0.5 mol من الميثان نفسه. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["","كُتبت كتلة 0.5 mol من الكلور بالجرام على أنها حجم.","استُعمل الحجم المولاري للظروف القياسية (24.5 dm³/mol).","قُسم على عدد ذرات الجزيء؛ الحجم المولاري للجزيئات لا يعتمد على عدد ذراتها."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(3, 1, '$V = n\times V_m = 0.5000\ \text{mol}\times24.5\ \text{dm}^3\text{/mol} = 12.3\ \text{dm}^3$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["كُتب الحجم المولاري (حجم 1 mol) دون الضرب في كمية المادة.","","قُسمت كمية المادة على الحجم المولاري بدل الضرب.","استُعمل الحجم المولاري للظروف الأخرى (العادية 22.41 dm³/mol)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(4, 2, 'نحوّل 0.5 kmol إلى 500 mol: $V = n\times V_m = 500.0\ \text{mol}\times24.5\ \text{dm}^3\text{/mol} = 12300\ \text{dm}^3$ $= 12.3\ \text{m³}$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["كُتب الحجم المولاري (حجم 1 mol) دون الضرب في كمية المادة.","استُعمل الحجم المولاري للظروف الأخرى (العادية 22.41 dm³/mol).","","قُسمت كمية المادة على الحجم المولاري بدل الضرب."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(5, 3, '$n = 6\times10^{22}/6\times10^{23} = 0.100\ \text{mol}$؛ $V = n\times V_m = 0.1000\ \text{mol}\times22.41\ \text{dm}^3\text{/mol} = 2.24\ \text{dm}^3$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["كُتب الحجم المولاري (حجم 1 mol) دون الضرب في كمية المادة.","قُسمت كمية المادة على الحجم المولاري بدل الضرب.","استُعمل الحجم المولاري للظروف الأخرى (القياسية 24.5 dm³/mol).",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(6, 1, '$n = 6\times10^{22}/6\times10^{23} = 0.100\ \text{mol}$؛ $V = n\times V_m = 0.1000\ \text{mol}\times24.5\ \text{dm}^3\text{/mol} = 2.45\ \text{dm}^3$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["كُتب الحجم المولاري (حجم 1 mol) دون الضرب في كمية المادة.","","قُسمت كمية المادة على الحجم المولاري بدل الضرب.","استُعمل الحجم المولاري للظروف الأخرى (العادية 22.41 dm³/mol)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(7, 1, '$n = 3.6\times10^{24}/6\times10^{23} = 6.00\ \text{mol}$؛ $V = n\times V_m = 6.000\ \text{mol}\times24.5\ \text{dm}^3\text{/mol} = 147\ \text{dm}^3$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["استُعمل الحجم المولاري للظروف الأخرى (العادية 22.41 dm³/mol).","","قُسمت كمية المادة على الحجم المولاري بدل الضرب.","كُتب الحجم المولاري (حجم 1 mol) دون الضرب في كمية المادة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(8, 3, '$n = 5.00/2 = 2.50\ \text{mol}$ (الهيدروجين جزيئات H₂)؛ $V = n\times V_m = 2.500\ \text{mol}\times24.5\ \text{dm}^3\text{/mol} = 61.3\ \text{dm}^3$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["قُسمت كمية المادة على الحجم المولاري بدل الضرب.","استُعمل الحجم المولاري للظروف الأخرى (العادية 22.41 dm³/mol).","كُتب الحجم المولاري (حجم 1 mol) دون الضرب في كمية المادة.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(9, 3, '$n = 5.00/16 = 0.3125\ \text{mol}$؛ $V = n\times V_m = 0.3125\ \text{mol}\times24.5\ \text{dm}^3\text{/mol} = 7.66\ \text{dm}^3$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["استُعمل الحجم المولاري للظروف الأخرى (العادية 22.41 dm³/mol).","كُتب الحجم المولاري (حجم 1 mol) دون الضرب في كمية المادة.","قُسمت كمية المادة على الحجم المولاري بدل الضرب.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(10, 2, '$n = \dfrac{V}{V_m} = \dfrac{6\ \text{dm}^3}{22.41\ \text{dm}^3\text{/mol}} = 0.268\ \text{mol}$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["ضُرب الحجم في الحجم المولاري بدل القسمة.","حُوّل الحجم إلى m³ دون حاجة.","","استُعمل الحجم المولاري للظروف الأخرى."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(11, 2, '$n = \dfrac{V}{V_m} = \dfrac{6\ \text{dm}^3}{24.5\ \text{dm}^3\text{/mol}} = 0.245\ \text{mol}$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["ضُرب الحجم في الحجم المولاري بدل القسمة.","استُعمل الحجم المولاري للظروف الأخرى.","","حُوّل الحجم إلى m³ دون حاجة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(12, 0, '$n = \dfrac{V}{V_m} = \dfrac{3500\ \text{dm}^3}{24.5\ \text{dm}^3\text{/mol}} = 143\ \text{mol}$. (حُوّل 3.5 m³ إلى 3500 dm³.) (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["","خطأ في تحويل m³ إلى dm³.","استُعمل الحجم المولاري للظروف الأخرى.","ضُرب الحجم في الحجم المولاري بدل القسمة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(13, 3, '$V = 6.00\ \text{dm}^3$؛ $n = V/V_m = 6.00/24.5 = 0.245\ \text{mol}$؛ $N = n\times N_A = 1.47\times10^{23}$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["حُوّل الحجم إلى m³ دون حاجة.","توقف الحل عند كمية المادة.","استُعمل الحجم المولاري للظروف العادية (22.41 dm³/mol).",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(14, 1, '$V = 6000\ \text{dm}^3$؛ $n = V/V_m = 6000/24.5 = 245\ \text{mol}$؛ $N = n\times N_A = 1.47\times10^{26}$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["استُعمل الحجم المولاري للظروف العادية (22.41 dm³/mol).","","خطأ في تحويل وحدة الحجم إلى dm³.","توقف الحل عند كمية المادة."]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(15, 2, '$V = 0.00500\ \text{dm}^3$؛ $n = V/V_m = 0.00500/24.5 = 2.04\times10^{-4}\ \text{mol}$؛ $N = n\times N_A = 1.22\times10^{20}$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["خطأ في تحويل وحدة الحجم إلى dm³.","استُعمل الحجم المولاري للظروف العادية (22.41 dm³/mol).","","توقف الحل عند كمية المادة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(16, 0, '$n = 4.00/24.5 = 0.163\ \text{mol}$؛ $m = n\times M = 0.163\times16 = 2.61\ \text{g}$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["","استُعملت كتلة الكربون وحده (12) بدل CH₄ (16).","ضُرب الحجم في الكتلة المولية دون القسمة على الحجم المولاري.","استُعمل الحجم المولاري للظروف العادية."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(17, 1, '$n = 0.00400/24.5 = 1.63\times10^{-4}\ \text{mol}$؛ $m = n\times M = 1.63\times10^{-4}\times2 = 3.27\times10^{-4}\ \text{g}$ $= 0.327\ \text{mg}$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["خطأ في تحويل الوحدات بمقدار 1000 مرة.","","استُعمل الحجم المولاري للظروف العادية.","استُعملت كتلة الذرة بدل الجزيء الثنائي."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(18, 0, '$n = 6500/24.5 = 265\ \text{mol}$؛ $m = n\times M = 265\times28 = 7430\ \text{g}$ $= 7.43\ \text{kg}$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["","استُعملت كتلة الذرة بدل الجزيء الثنائي.","استُعمل الحجم المولاري للظروف العادية.","خطأ في تحويل الوحدات بمقدار 1000 مرة."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(19, 3, 'في الظروف نفسها يتناسب الحجم مع كمية المادة: $n(\text{CH}_4) = 1.0/16 = 0.0625\ \text{mol}$ أكبر من $n(\text{Cl}_2) = 1.0/71 = 0.0141\ \text{mol}$؛ فالميثان يشغل حجمًا أكبر.', '["الغازان في الظروف نفسها، فالمقارنة ممكنة بقانون أفوجادرو دون معرفة الظروف بالضبط.","كمية المادة: 0.0625 mol مقابل 0.0141 mol.","القيمتان غير متساويتين (كمية المادة: 0.0625 mol مقابل 0.0141 mol).",""]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(20, 2, 'عند تساوي الكتلة يكون الحجم أكبر للغاز ذي الكتلة المولية الأصغر: $M(\text{CO}_2) = 44$ و$M(\text{SO}_2) = 64\ \text{g/mol}$، فـ CO₂ أكبر حجمًا.', '["كمية المادة: 0.114 mol مقابل 0.0781 mol.","القيمتان غير متساويتين (كمية المادة: 0.114 mol مقابل 0.0781 mol).","","الغازان في الظروف نفسها، فالمقارنة ممكنة بقانون أفوجادرو دون معرفة الظروف بالضبط."]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(21, 3, '$n(\text{He}) = 1000/4 = 250\ \text{mol}$، و$n(\text{H}_2) = 500/2 = 250\ \text{mol}$؛ كميتا المادة متساويتان فالحجمان متساويان.', '["كمية المادة: 250 mol مقابل 250 mol؛ فهما متساويان.","الغازان في الظروف نفسها، فالمقارنة ممكنة بقانون أفوجادرو دون معرفة الظروف بالضبط.","كمية المادة: 250 mol مقابل 250 mol؛ فهما متساويان.",""]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(22, 2, 'الحجمان المتساويان في الظروف نفسها فيهما كمية المادة نفسها (أفوجادرو)، فالأثقل صاحب الكتلة المولية الأكبر: الكلور (71 g/mol) أثقل من الميثان (16 g/mol).', '["القيمتان غير متساويتين (الكتلة المولية: 16.0 g/mol مقابل 71.0 g/mol).","الكتلة المولية: 16.0 g/mol مقابل 71.0 g/mol.","","الغازان في الظروف نفسها، فالمقارنة ممكنة بقانون أفوجادرو دون معرفة الظروف بالضبط."]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(23, 2, 'في الظروف نفسها تتناسب الكتلة مع (الحجم × الكتلة المولية): الأرجون $15.0\times40 = 600$ والهيدروجين $35.0\times2 = 70$؛ فالأرجون أثقل رغم صغر حجمه.', '["الكتلة النسبية (الحجم × الكتلة المولية): 600 مقابل 70.0.","القيمتان غير متساويتين (الكتلة النسبية (الحجم × الكتلة المولية): 600 مقابل 70.0).","","الغازان في الظروف نفسها، فالمقارنة ممكنة بقانون أفوجادرو دون معرفة الظروف بالضبط."]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(24, 2, 'الحجم نفسه في الظروف نفسها ← كمية المادة نفسها: $n(\text{Cl}_2) = 17.75/71 = 0.250\ \text{mol}$، فكتلة الميثان $= 0.250\times16 = 4.00\ \text{g}$.', '["تساوي الحجم لا يعني تساوي الكتلة.","عُكست النسبة بين الكتلتين الموليتين.","","استُعملت الكتلة المولية لذرة Cl (35.5) بدل Cl₂ (71)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(25, 0, '$n = 0.1000/24.5 = 4.08\times10^{-3}\ \text{mol}$، فـ $M = 0.653/4.08\times10^{-3} = 160\ \text{g/mol}$ للجزيء الثنائي، فالكتلة الذرية $= 80$: إنه البروم Br₂.', '["","الكتلة المولية لـ I₂ نحو 254 g/mol لا 160 g/mol.","الكتلة المولية لـ Cl₂ هي 71 g/mol لا 160 g/mol.","الكتلة المولية لـ O₂ هي 32 g/mol لا 160 g/mol."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb),
(26, 3, '$M = \rho\times V_m = 0.1630\times24.5 = 3.99 \approx 4\ \text{g/mol}$، وهي الكتلة المولية لذرة He؛ فجزيء الهيليوم ذرة واحدة (غاز نبيل أحادي الذرة).', '["كُتبت الكتلة المولية (4 g/mol) على أنها عدد الذرات.","لا يتفق مع الكتلة المولية المحسوبة.","لو كان ثنائي الذرة لكانت كتلته المولية 8 g/mol، والمحسوب 4 g/mol.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.047Z"}'::jsonb)
) as v(number, ci, ex, dn, ac)
join public.questions x on x.objective_id = 6010401 and x.type = 'mcq' and x.number = v.number
on conflict (question_id) do nothing;

-- 1-5.json (10 سؤالًا)
insert into public.questions (objective_id, type, number, stem, stimulus, images, exam_year, options, thinking_level, question_kind, difficulty, source_ref, status, origin)
select 6010501, 'mcq', v.number, v.stem, null, v.images::jsonb, null, v.options::jsonb, v.tl, v.qk, v.diff, v.src, 'generated', 'nasmo_reference'
from (values
(1, 'ما كثافة غاز الكلور في الظروف القياسية؟

What is the density of chlorine gas in standard state?', null, '["2.90 g/dm³","1.45 g/dm³","0.345 g/dm³","3.17 g/dm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 5.35-A'),
(2, 'ما كثافة غاز الهيدروجين في الظروف القياسية؟

What is the density of hydrogen gas in standard state?', null, '["0.0408 g/dm³","0.0892 g/dm³","0.0816 g/dm³","12.3 g/dm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 5.35-B'),
(3, 'ما كثافة غاز الكلور في الظروف العادية؟

What is the density of chlorine gas in normal state?', null, '["2.90 g/dm³","1.58 g/dm³","0.316 g/dm³","3.17 g/dm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 5.35-C'),
(4, 'ما كثافة غاز الهيدروجين في الظروف العادية؟

What is the density of hydrogen gas in normal state?', null, '["11.2 g/dm³","0.0892 g/dm³","0.0816 g/dm³","0.0446 g/dm³"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 5.35-D'),
(5, 'ما الكثافة النسبية للكلور بالنسبة إلى الهيدروجين في الظروف القياسية، وكيف تتغير في الظروف العادية؟

What is the relative density of chlorine referred to hydrogen in standard state, and how does it change in normal state?', null, '["71 في الحالتين · 71 in both","35.5 في الحالتين · 35.5 in both states","35.5 في القياسية و32.6 في العادية · 35.5 and 32.6","0.0282 في الحالتين · 0.0282 in both"]'::jsonb, 'فهم', 'مفهوم', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 5.36'),
(6, 'أي مجموعة من الغازات الآتية كلها تصلح لملء بالون يرتفع في الهواء؟ (متوسط الكتلة المولية للهواء 29 g/mol)

Which set of gases are all suitable for filling a balloon so that it flies upwards in the air? (The average molar mass of air is 29 g/mol.)', null, '["H₂ و O₂ و He","H₂ و He و CO₂","He و Ar و CH₄","H₂ و He و CH₄"]'::jsonb, 'تطبيق', 'مفهوم', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 5.37'),
(7, 'ما الكثافة النسبية للنيتروجين بالنسبة إلى الأكسجين؟

What is the relative density of nitrogen referred to oxygen?', null, '["0.875 g/dm³","1.75","1.14","0.875"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 5.38-A'),
(8, 'ما الكثافة النسبية لغاز ثاني أكسيد الكربون بالنسبة إلى الهيليوم؟

What is the relative density of carbon dioxide gas referred to helium?', null, '["3.00","0.0909","11.0","5.50"]'::jsonb, 'تطبيق', 'حساب', 'سهل', 'How to Get an A in Chemistry? (Villányi) · 5.38-B'),
(9, 'ما الكتلة المولية لغاز كثافته النسبية بالنسبة إلى النيتروجين 1.143؟

Determine the molar mass of the gas whose relative density referred to nitrogen is 1.143.', null, '["24.5 g/mol","33.1 g/mol","16.0 g/mol","32.0 g/mol"]'::jsonb, 'تطبيق', 'حساب', 'متوسط', 'How to Get an A in Chemistry? (Villányi) · 5.39-A'),
(10, 'كم ذرة في جزيء الكبريت عند درجة الحرارة التي تكون فيها الكثافة النسبية لبخار الكبريت بالنسبة إلى الهواء 2.21؟

How many atoms do sulfur molecules contain at the temperature where the relative density of sulfur vapor referred to air is 2.21?', null, '["1 (S)","8 (S₈)","4 (S₄)","2 (S₂)"]'::jsonb, 'تحليل', 'استنتاج', 'صعب', 'How to Get an A in Chemistry? (Villányi) · 5.39-B')
) as v(number, stem, images, options, tl, qk, diff, src)
where not exists (select 1 from public.questions x where x.objective_id = 6010501 and x.type = 'mcq' and x.number = v.number);
insert into public.question_answers (question_id, correct_index, explanation, distractor_notes, auto_check)
select x.id, v.ci, v.ex, v.dn::jsonb, v.ac::jsonb
from (values
(1, 0, 'كثافة الغاز = كتلة 1 mol ÷ حجم 1 mol: $\rho = \dfrac{M}{V_m} = \dfrac{71\ \text{g/mol}}{24.5\ \text{dm}^3\text{/mol}} = 2.90\ \text{g/dm}^3$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["","استُعملت كتلة الذرة بدل الجزيء الثنائي.","قُسم الحجم المولاري على الكتلة المولية (مقلوب الكثافة).","استُعمل الحجم المولاري للظروف الأخرى."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.048Z"}'::jsonb),
(2, 2, 'كثافة الغاز = كتلة 1 mol ÷ حجم 1 mol: $\rho = \dfrac{M}{V_m} = \dfrac{2\ \text{g/mol}}{24.5\ \text{dm}^3\text{/mol}} = 0.0816\ \text{g/dm}^3$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["استُعملت كتلة الذرة بدل الجزيء الثنائي.","استُعمل الحجم المولاري للظروف الأخرى.","","قُسم الحجم المولاري على الكتلة المولية (مقلوب الكثافة)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.048Z"}'::jsonb),
(3, 3, 'كثافة الغاز = كتلة 1 mol ÷ حجم 1 mol: $\rho = \dfrac{M}{V_m} = \dfrac{71\ \text{g/mol}}{22.41\ \text{dm}^3\text{/mol}} = 3.17\ \text{g/dm}^3$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["استُعمل الحجم المولاري للظروف الأخرى.","استُعملت كتلة الذرة بدل الجزيء الثنائي.","قُسم الحجم المولاري على الكتلة المولية (مقلوب الكثافة).",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.048Z"}'::jsonb),
(4, 1, 'كثافة الغاز = كتلة 1 mol ÷ حجم 1 mol: $\rho = \dfrac{M}{V_m} = \dfrac{2\ \text{g/mol}}{22.41\ \text{dm}^3\text{/mol}} = 0.0892\ \text{g/dm}^3$. (الظروف العادية: 0.101 MPa و0 °C، والحجم المولاري 22.41 dm³/mol؛ والظروف القياسية: 0.101 MPa و25 °C، والحجم المولاري 24.5 dm³/mol.)', '["قُسم الحجم المولاري على الكتلة المولية (مقلوب الكثافة).","","استُعمل الحجم المولاري للظروف الأخرى.","استُعملت كتلة الذرة بدل الجزيء الثنائي."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.048Z"}'::jsonb),
(5, 1, 'الكثافة النسبية $\rho_r = \dfrac{\rho_1}{\rho_2} = \dfrac{M_1/V_m}{M_2/V_m} = \dfrac{M_1}{M_2} = \dfrac{71}{2} = 35.5$. يُختصر $V_m$، فلا تعتمد الكثافة النسبية على الظروف، ولا وحدة لها.', '["قُسمت الكتلة المولية للكلور على الكتلة الذرية للهيدروجين (1) بدل H₂ (2).","","الكثافة النسبية = نسبة الكتلتين الموليتين، ولا تعتمد على الظروف.","عُكست النسبة: المطلوب كثافة الكلور بالنسبة إلى الهيدروجين."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.048Z"}'::jsonb),
(6, 3, 'يرتفع البالون إذا كانت كثافة الغاز أقل من كثافة الهواء، أي كتلته المولية أقل من 29 g/mol: H₂ (2) وHe (4) وCH₄ (16) أخف من الهواء، أما CO₂ (44) وAr (40) وO₂ (32) فأثقل.', '["O₂ (32 g/mol) أثقل قليلًا من الهواء.","CO₂ (44 g/mol) أثقل من الهواء.","Ar (40 g/mol) أثقل من الهواء.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.048Z"}'::jsonb),
(7, 3, '$\rho_r = \dfrac{M(\text{N}_2)}{M(\text{O}_2)} = \dfrac{28}{32} = 0.875$ (بلا وحدة).', '["الكثافة النسبية نسبة بلا وحدة.","استُعملت كتلتا ذرتين مختلفتين في البسط والمقام.","عُكست النسبة: المطلوب النيتروجين بالنسبة إلى الأكسجين.",""]'::jsonb, '{"passed":false,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":false,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.048Z"}'::jsonb),
(8, 2, '$\rho_r = \dfrac{M(\text{CO}_2)}{M(\text{He})} = \dfrac{44}{4} = 11.0$؛ الهيليوم غاز أحادي الذرة.', '["استُعملت كتلة الكربون (12) بدل CO₂ (44).","عُكست النسبة.","","عومل الهيليوم كأنه ثنائي الذرة (8 g/mol)."]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.048Z"}'::jsonb),
(9, 3, '$M = \rho_r\times M(\text{N}_2) = 1.143\times28 = 32.0\ \text{g/mol}$ (قد يكون الأكسجين O₂).', '["قُسمت الكتلة المولية للنيتروجين على الكثافة النسبية بدل الضرب.","استُعمل متوسط الكتلة المولية للهواء بدل النيتروجين.","استُعملت الكتلة الذرية للنيتروجين (14) بدل N₂ (28).",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.048Z"}'::jsonb),
(10, 3, '$M = 2.21\times29 = 64.1\ \text{g/mol}$، وعدد الذرات $= 64.1/32 \approx 2$؛ فالبخار عند هذه الدرجة جزيئات S₂.', '["الكتلة المولية 64 g/mol ضعف الكتلة الذرية للكبريت (32).","S₈ هي صيغة الكبريت الصلب؛ الكتلة المولية للبخار هنا 64 g/mol فقط.","S₄ كتلته المولية 128 g/mol لا 64.",""]'::jsonb, '{"passed":true,"checks":[{"ok":true,"label":"ثلاثة بدائل أو أربعة"},{"ok":true,"label":"البدائل غير مكررة"},{"ok":true,"label":"إجابة صحيحة واحدة محددة"},{"ok":true,"label":"أطوال البدائل متقاربة"},{"ok":true,"label":"لا توجد بدائل من نوع «جميع ما سبق»"},{"ok":true,"label":"تفسير الإجابة موجود"},{"ok":true,"label":"لا يوجد تشابه مرتفع مع أسئلة الهدف (0%)"}],"at":"2026-12-06T11:35:28.048Z"}'::jsonb)
) as v(number, ci, ex, dn, ac)
join public.questions x on x.objective_id = 6010501 and x.type = 'mcq' and x.number = v.number
on conflict (question_id) do nothing;
commit;
