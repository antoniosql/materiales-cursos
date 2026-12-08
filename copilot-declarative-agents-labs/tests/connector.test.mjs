import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { root } from '../scripts/load-function.mjs';
import { collectItems, createGraphClient, upload } from '../labs/08-reto-contenido-externo/solution/connector/graph.mjs';
const directory = path.join(root, 'labs/08-reto-contenido-externo/solution/connector');
const schema = JSON.parse(fs.readFileSync(path.join(directory, 'schema.json')));
const items = collectItems(path.join(directory, 'content'), 'https://example.com/content/');
test('documentos: IDs estables, citas HTTPS y ACL explícita', () => {
  assert.ok(items.length >= 20);
  assert.equal(new Set(items.map(x => x.id)).size, items.length);
  assert.deepEqual(items, collectItems(path.join(directory, 'content'), 'https://example.com/content/'));
  for (const item of items) { assert.equal(item.body.acl[0].type, 'everyone'); assert.ok(item.body.properties.url.startsWith('https://')); assert.ok(item.body.content.value.length > 0); }
});
test('Graph: crea, registra por PATCH, espera y hace PUT de cada documento', async () => {
  const calls = [];
  const request = async (url, method = 'GET', body) => {
    calls.push({ url, method, body });
    if (method === 'GET' && !url.endsWith('operation')) throw Object.assign(Error('missing'), { status: 404 });
    if (method === 'PATCH') return { status: 202, location: 'https://graph.microsoft.com/operation' };
    return { data: { status: 'completed' }, status: 200 };
  };
  const result = await upload({ request, connectionId: 'test123', schema, items: items.slice(0,2), sleep: async () => {} });
  assert.equal(result.uploaded, 2);
  assert.equal(calls.find(x => x.method === 'PATCH').body.baseType, 'microsoft.graph.externalItem');
  assert.ok(calls.findIndex(x => x.url.endsWith('operation')) < calls.findIndex(x => x.method === 'PUT'));
  assert.equal(calls.filter(x => x.method === 'PUT').length, 2);
});
test('Graph: un fallo de esquema impide toda ingesta', async () => {
  let puts = 0;
  const request = async (url, method = 'GET') => {
    if (method === 'PUT') puts++;
    if (method === 'PATCH') return { status: 202, location: 'operation' };
    if (url === 'operation') return { data: { status: 'failed' } };
    return { data: {} };
  };
  await assert.rejects(upload({ request, connectionId: 'test123', schema, items, sleep: async () => {} }), /fallido/);
  assert.equal(puts, 0);
});
test('Graph: 429 respeta Retry-After; no envía tokens a otro dominio', async () => {
  let calls = 0; const delays = [];
  const request = createGraphClient('FAKE-TEST-TOKEN', { fetchImpl: async () => { calls++; return calls === 1 ? new Response('', { status: 429, headers: { 'Retry-After': '2' } }) : new Response('{"ok":true}'); }, sleep: async ms => delays.push(ms) });
  assert.equal((await request('/v1.0/example')).data.ok, true);
  assert.deepEqual(delays, [2000]);
  await assert.rejects(request('https://example.org/leak'), /ajena/);
  assert.equal(calls, 2);
});
test('Graph: 403 aborta sin reintentar', async () => {
  let calls = 0;
  const request = createGraphClient('FAKE', { fetchImpl: async () => { calls++; return new Response('', { status: 403 }); } });
  await assert.rejects(request('/v1.0/example'), /403/);
  assert.equal(calls, 1);
});
