import { readFileSync } from 'node:fs';
import { stripTypeScriptTypes } from 'node:module';
import vm from 'node:vm';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
export const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
// Test adapter for these two checked-in handlers only. It does not emulate the Azure host.
export function loadHandlers(project = 'labs/04-acciones-api/solution') {
  const data = JSON.parse(readFileSync(path.join(root, project, 'src/data.json'), 'utf8'));
  const result = {};
  for (const [file, name] of [['dishes.ts', 'dishes'], ['placeOrder.ts', 'placeOrder']]) {
    let source = readFileSync(path.join(root, project, 'src/functions', file), 'utf8');
    source = source.replace(/^import .* from ["']@azure\/functions["'];?\r?$/gm, '')
      .replace(/^import data from ["']\.\.\/data.json["'];?\r?$/gm, '')
      .replace('export async function', 'async function');
    const js = stripTypeScriptTypes(source, { mode: 'strip' });
    const context = vm.createContext({ data, app: { http() {} }, Math });
    vm.runInContext(js + `\n globalThis.handler = ${name};`, context, { timeout: 1000 });
    result[name] = context.handler;
  }
  return { ...result, data };
}
