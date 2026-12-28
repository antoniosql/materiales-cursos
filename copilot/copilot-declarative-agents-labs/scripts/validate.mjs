import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { root } from './load-function.mjs';
let checks = 0;
function assert(ok, message) { if (!ok) throw new Error(message); checks++; }
const read = file => JSON.parse(fs.readFileSync(path.join(root, file), 'utf8'));
const sources = read('sources.lock.json');
for (const source of sources.sources) for (const file of source.files) {
  const data = fs.readFileSync(path.join(root, source.directory, file.path));
  assert(createHash('sha256').update(data).digest('hex') === file.sha256, 'Fuente alterada: ' + source.directory + '/' + file.path);
}
const catalog = read('labs/catalog.json');
for (const entry of catalog) {
  assert(fs.existsSync(path.join(root, entry.path)), 'Carpeta ausente: ' + entry.id);
  const app = entry.path + '/appPackage';
  if (!fs.existsSync(path.join(root, app))) continue;
  const manifest = read(app + '/manifest.json');
  assert(manifest.manifestVersion && manifest.copilotAgents?.declarativeAgents?.length, 'Manifest sin agente: ' + entry.id);
  for (const registration of manifest.copilotAgents.declarativeAgents) {
    const agent = read(app + '/' + registration.file);
    const instruction = agent.instructions.match(/\$\[file\('([^']+)'\)\]/)?.[1];
    assert(!instruction || fs.existsSync(path.join(root, app, instruction)), 'Instrucciones inexistentes');
    for (const action of agent.actions ?? []) {
      const plugin = read(app + '/' + action.file);
      const operations = new Set();
      for (const runtime of plugin.runtimes) {
        const specPath = app + '/' + runtime.spec.url;
        const text = fs.readFileSync(path.join(root, specPath), 'utf8');
        for (const match of text.matchAll(/(?:"operationId"\s*:\s*"|operationId:\s*)([a-zA-Z0-9_]+)/g)) operations.add(match[1]);
      }
      for (const fn of plugin.functions) assert(operations.has(fn.name), 'Función sin operationId: ' + fn.name);
    }
  }
}
console.log(`Validación estructural OK: ${checks} comprobaciones. No sustituye a la validación del Toolkit ni a pruebas en Microsoft 365.`);
