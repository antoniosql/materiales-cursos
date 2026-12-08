import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { root } from '../scripts/load-function.mjs';
const read = p => JSON.parse(fs.readFileSync(path.join(root,p),'utf8'));
test('Northwind: contrato de solo lectura y funciones coincidentes', () => {
  const base = 'labs/06-reto-northwind/solution/appPackage/';
  const spec = read(base + 'apiSpecificationFile/northwind.json');
  const plugin = read(base + 'ai-plugin.json');
  const ops = Object.values(spec.paths).flatMap(p => { assert.deepEqual(Object.keys(p), ['get']); return p.get.operationId; });
  assert.deepEqual(plugin.functions.map(f => f.name).sort(), ops.sort());
  for (const p of Object.values(spec.paths)) assert.ok(p.get.parameters.some(x => x.name === '$format' && x.required));
  for (const fn of plugin.functions) { assert.equal(fn.capabilities.response_semantics.static_template.version, '1.5'); assert.equal(fn.capabilities.response_semantics.data_path, fn.name === 'getCustomer' ? '$' : '$.value'); }
  for (const fn of plugin.functions) assert.deepEqual(fn.capabilities.response_semantics.static_template, read('labs/06-reto-northwind/solution/cards/' + (fn.name === 'getOrders' ? 'order' : 'customer') + '.json'));
});
test('Ristorante: las dos operaciones y las tarjetas utilizan la estructura real', () => {
  const plugin = read('labs/05-adaptive-cards/solution/appPackage/ai-plugin.json');
  assert.equal(plugin.functions.find(f => f.name === 'getDishes').capabilities.response_semantics.data_path, '$.dishes');
  assert.equal(plugin.functions.find(f => f.name === 'placeOrder').capabilities.response_semantics.data_path, '$');
  for (const fn of plugin.functions) assert.ok(fn.capabilities.response_semantics.static_template.body.length);
  for (const fn of plugin.functions) assert.deepEqual(fn.capabilities.response_semantics.static_template, read('labs/05-adaptive-cards/solution/cards/' + (fn.name === 'getDishes' ? 'dish' : 'order') + '.json'));
});
