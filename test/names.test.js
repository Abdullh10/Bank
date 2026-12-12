import { test } from 'node:test';
import assert from 'node:assert/strict';
import { staffName, shortName } from '../public/roles.js';

test('اسم الكادر: «أ.» ثابتة ثم الاسم الأول والأخير', () => {
  assert.equal(staffName('أ. عبدالله بن محمد على حمدى'), 'أ. عبدالله حمدى');
  assert.equal(staffName('عبدالله بن محمد حمدي'), 'أ. عبدالله حمدي');
  assert.equal(staffName('الأستاذة نورة سعد آل حمدي'), 'أ. نورة آل حمدي');
  assert.equal(staffName('عبد الله محمد'), 'أ. عبد الله محمد');
  assert.equal(staffName('سارة'), 'أ. سارة');
  assert.equal(staffName('أ.'), '');
  assert.equal(shortName(''), '');
});

test('رسالة اليوم تتغير يوميًا وتثبت طوال اليوم', async () => {
  const { dailyLine, DAILY_LINES } = await import('../public/daily.js');
  const d1 = new Date(2026, 11, 5, 8), d1b = new Date(2026, 11, 5, 22), d2 = new Date(2026, 11, 6, 8);
  for (const k of ['teacher', 'student']) {
    assert.equal(dailyLine(k, d1), dailyLine(k, d1b));
    assert.notEqual(dailyLine(k, d1), dailyLine(k, d2));
  }
  const seen = new Set(Array.from({ length: 31 }, (_, i) => dailyLine('student', new Date(2026, 0, 1 + i))));
  assert.equal(seen.size, DAILY_LINES.STUDENT.length);
});
