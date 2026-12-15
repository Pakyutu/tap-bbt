import test from 'node:test';import assert from 'node:assert';import {createRequire} from 'node:module';
const {angka}=createRequire(import.meta.url)('../excel-gaya.js');
test('angka format Indonesia',()=>{
  for(const [i,v] of [['197.584',197584],['3.859',3859],['−5%',-0.05],['+12,6%',0.126],['12,5',12.5],['0',0]])assert.ok(Math.abs(angka(i).v-v)<1e-9,i);
  for(const i of ['1201092971','6282288332573','007','10 rb','62 / 71','2026-12-11','1.2'])assert.strictEqual(angka(i),null,i);
});
