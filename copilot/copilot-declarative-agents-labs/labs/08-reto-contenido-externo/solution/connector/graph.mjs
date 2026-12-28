import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
export const GRAPH = 'https://graph.microsoft.com';
export function collectItems(directory, baseUrl) {
  const base = new URL(baseUrl);
  if (base.protocol !== 'https:') throw new Error('CONTENT_BASE_URL debe usar HTTPS');
  const items = [];
  function walk(dir) {
    for (const entry of fs.readdirSync(dir, { withFileTypes: true }).sort((a,b) => a.name.localeCompare(b.name))) {
      const file = path.join(dir, entry.name);
      if (entry.isDirectory()) walk(file);
      else if (entry.name.endsWith('.md')) {
        const relative = path.relative(directory, file).split(path.sep).join('/');
        const text = fs.readFileSync(file, 'utf8');
        const title = text.match(/^title:\s*["']?(.+?)["']?\s*$/m)?.[1] ?? text.match(/^#\s+(.+)$/m)?.[1] ?? entry.name;
        const content = text.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n/, '').trim();
        if (!content) throw new Error('Documento vacío: ' + relative);
        items.push({ id: createHash('sha256').update(relative).digest('hex'), body: {
          acl: [{ type: 'everyone', value: 'everyone', accessType: 'grant' }],
          properties: { title, url: new URL(relative.split('/').map(encodeURIComponent).join('/'), base.href.endsWith('/') ? base : base.href + '/').href, category: relative.split('/')[0] },
          content: { type: 'text', value: content }
        }});
      }
    }
  }
  walk(directory);
  return items;
}
export function createGraphClient(token, { fetchImpl = fetch, sleep = ms => new Promise(r => setTimeout(r, ms)) } = {}) {
  return async function request(resource, method = 'GET', body) {
    const url = new URL(resource, GRAPH + '/v1.0/');
    if (url.origin !== GRAPH) throw new Error('Location ajena a Microsoft Graph');
    for (let attempt = 0; attempt < 5; attempt++) {
      const response = await fetchImpl(url.href, { method, redirect: 'error', signal: AbortSignal.timeout(60000), headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' }, ...(body === undefined ? {} : { body: JSON.stringify(body) }) });
      if ((response.status === 429 || response.status >= 500) && attempt < 4) {
        const retry = response.headers.get('Retry-After');
        const delay = retry ? (/^\d+$/.test(retry) ? Number(retry) * 1000 : Date.parse(retry) - Date.now()) : 1000 * 2 ** attempt;
        await sleep(Math.min(60000, Math.max(0, Number.isFinite(delay) ? delay : 1000)));
        continue;
      }
      if (!response.ok) { const error = new Error(`Microsoft Graph HTTP ${response.status} (${method} ${url.pathname})`); error.status = response.status; throw error; }
      const text = await response.text();
      return { data: text ? JSON.parse(text) : null, location: response.headers.get('Location'), status: response.status };
    }
  };
}
export async function upload({ request, connectionId, schema, items, sleep = ms => new Promise(r => setTimeout(r, ms)) }) {
  if (!/^[a-zA-Z0-9]{3,32}$/.test(connectionId)) throw new Error('CONNECTION_ID debe tener 3–32 caracteres alfanuméricos');
  const base = `/v1.0/external/connections/${connectionId}`;
  try { await request(base); }
  catch (error) {
    if (error.status !== 404) throw error;
    await request('/v1.0/external/connections', 'POST', { id: connectionId, name: 'Políticas de ejemplo — laboratorio', description: 'Documentos públicos de ejemplo PnP para formación' });
  }
  let existing;
  try { existing = (await request(base + '/schema')).data; }
  catch (error) { if (error.status !== 404) throw error; }
  if (!existing?.properties?.length) {
    const operation = await request(base + '/schema', 'PATCH', schema);
    if (operation.status === 202) {
      if (!operation.location) throw new Error('Graph no devolvió Location para la operación de esquema');
      let completed = false;
      for (let i = 0; i < 80; i++) {
        await sleep(15000);
        const status = (await request(operation.location)).data?.status?.toLowerCase();
        if (status === 'completed') { completed = true; break; }
        if (status === 'failed') throw new Error('Registro del esquema fallido');
      }
      if (!completed) throw new Error('Tiempo agotado esperando el esquema (20 minutos)');
    }
  } else {
    for (const p of schema.properties) {
      const current = existing.properties.find(x => x.name === p.name);
      if (!current || current.type !== p.type) throw new Error('Esquema incompatible; use otro CONNECTION_ID: ' + p.name);
    }
  }
  for (const item of items) await request(base + '/items/' + encodeURIComponent(item.id), 'PUT', item.body);
  return { uploaded: items.length, connectionId };
}
