import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { collectItems, createGraphClient, upload } from './graph.mjs';
const directory = path.dirname(fileURLToPath(import.meta.url));
const contentDir = path.resolve(directory, process.env.CONTENT_DIRECTORY ?? 'content');
const items = collectItems(contentDir, process.env.CONTENT_BASE_URL ?? 'https://github.com/pnp/copilot-connectors-samples/blob/main/samples/nodejs-typescript-policies/content/');
if (!process.argv.includes('--apply')) {
  console.log(JSON.stringify({ mode: 'dry-run', documents: items.length, connectionId: process.env.CONNECTION_ID ?? 'policieslab08', access: 'everyone: datos públicos de ejemplo', first: items[0]?.body.properties }, null, 2));
} else {
  for (const key of ['TENANT_ID', 'CLIENT_ID', 'CLIENT_SECRET', 'CONNECTION_ID']) if (!process.env[key]) throw new Error('Falta variable: ' + key);
  if (!/^[a-zA-Z0-9.-]+$/.test(process.env.TENANT_ID)) throw new Error('TENANT_ID inválido');
  const response = await fetch(`https://login.microsoftonline.com/${process.env.TENANT_ID}/oauth2/v2.0/token`, { method: 'POST', redirect: 'error', signal: AbortSignal.timeout(30000), body: new URLSearchParams({ client_id: process.env.CLIENT_ID, client_secret: process.env.CLIENT_SECRET, scope: 'https://graph.microsoft.com/.default', grant_type: 'client_credentials' }) });
  if (!response.ok) throw new Error('Autenticación HTTP ' + response.status);
  const token = (await response.json()).access_token;
  if (!token) throw new Error('No se recibió access_token');
  const result = await upload({ request: createGraphClient(token), connectionId: process.env.CONNECTION_ID, schema: JSON.parse(fs.readFileSync(path.join(directory, 'schema.json'), 'utf8')), items });
  console.log(JSON.stringify(result));
  console.log('Carga terminada. Verifique indexación, permisos y citas en Microsoft 365 antes de impartir la práctica.');
}
