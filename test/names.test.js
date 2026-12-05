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
