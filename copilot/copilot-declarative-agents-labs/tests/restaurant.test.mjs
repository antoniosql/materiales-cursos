import test from 'node:test';
import assert from 'node:assert/strict';
import { loadHandlers } from '../scripts/load-function.mjs';
import { createRestaurantServer } from '../scripts/restaurant-server.mjs';
for (const project of ['04-acciones-api', '05-adaptive-cards']) {
  const { dishes, placeOrder, data } = loadHandlers(`labs/${project}/solution`);
  const order = value => placeOrder({ json: async () => value }, { error() {} });
  test(project + ': total de un pedido válido en céntimos', async () => {
    const result = await order({ dishes: [{ name: data[0].name, quantity: 3 }, { name: data[1].name, quantity: 2 }] });
    assert.equal(result.status, 201);
    assert.equal(result.jsonBody.total_price, (Math.round(data[0].price * 100) * 3 + Math.round(data[1].price * 100) * 2) / 100);
  });
  test(project + ': rechaza pedidos inválidos sin excepciones', async () => {
    for (const body of [null, {}, { dishes: [] }, { dishes: [null] }, { dishes: [{ name: data[0].name, quantity: -1 }] }, { dishes: [{ name: data[0].name, quantity: 0.5 }] }, { dishes: [{ name: 'unknown-xyz', quantity: 1 }] }, { dishes: [{ name: data[0].name, quantity: 101 }] }]) assert.equal((await order(body)).status, 400);
    assert.equal((await placeOrder({ json: async () => { throw Error('bad'); } }, {})).status, 400);
  });
  test(project + ': filtra alérgenos normalizados y nombre', async () => {
    const allergen = data.flatMap(d => d.allergens ?? [])[0];
    const result = await dishes({ query: new URLSearchParams({ allergens: ' ' + allergen.toUpperCase() + ' ' }) }, {});
    assert.equal(result.status, 200);
    assert.ok(result.jsonBody.dishes.every(d => !d.allergens.map(a => a.toLowerCase()).includes(allergen.toLowerCase())));
    const named = await dishes({ query: new URLSearchParams({ name: data[0].name }) }, {});
    assert.ok(named.jsonBody.dishes.some(d => d.name === data[0].name));
  });
}
test('servidor HTTP local usa los handlers y devuelve JSON y 400', async t => {
  const server = createRestaurantServer();
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  try {
    const url = `http://127.0.0.1:${server.address().port}/api/`;
    assert.ok((await (await fetch(url + 'dishes')).json()).dishes.length > 0);
    assert.equal((await fetch(url + 'orders', { method: 'POST', body: 'null' })).status, 400);
    assert.equal((await fetch(url + 'missing')).status, 404);
  } catch (error) {
    if (error.cause?.code === 'EACCES') t.skip('El entorno bloquea conexiones TCP locales; ejecutar fuera del sandbox');
    else throw error;
  } finally { await new Promise(resolve => server.close(resolve)); }
});
