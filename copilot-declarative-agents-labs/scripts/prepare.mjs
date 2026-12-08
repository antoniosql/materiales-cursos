import fs from 'node:fs';
import path from 'node:path';
import { root } from './load-function.mjs';
const args = process.argv.slice(2);
function option(name) { const i = args.indexOf(name); return i < 0 ? undefined : args[i + 1]; }
const catalog = JSON.parse(fs.readFileSync(path.join(root, 'labs/catalog.json')));
const id = option('--lab');
if (!id) { console.log('node scripts/prepare.mjs --lab ID [--starter] [--documents-url URL] [--connection-id ID]\nIDs: ' + catalog.map(x => x.id).join(', ')); process.exit(0); }
const entry = catalog.find(x => x.id === id);
if (!entry) throw new Error('ID desconocido');
let source = entry.path;
if (args.includes('--starter')) {
  const starters = { '03': 'labs/03-reto-documentos/starter', '04': 'labs/04-acciones-api/starter', '05': 'labs/05-adaptive-cards/starter', '06': 'labs/06-reto-northwind/starter', '08': 'labs/08-reto-contenido-externo/starter' };
  if (!starters[id]) throw new Error('Este ID no tiene variante starter; consulte su README');
  source = starters[id];
}
const replacements = {};
const documents = option('--documents-url');
if (documents) { if (new URL(documents).protocol !== 'https:') throw new Error('Se requiere una URL HTTPS'); replacements['${{DOCUMENTS_URL}}'] = documents; }
const connection = option('--connection-id');
if (connection) { if (!/^[a-zA-Z0-9]{3,32}$/.test(connection)) throw new Error('ID: 3–32 caracteres alfanuméricos'); replacements['${{CONNECTION_ID}}'] = connection; }
const target = path.join(root, '.work', id + (args.includes('--starter') ? '-starter' : ''));
if (fs.existsSync(target)) throw new Error('La carpeta ya existe; use otra copia de trabajo. No se sobrescribe: ' + target);
fs.cpSync(path.join(root, source), target, { recursive: true });
function visit(dir) {
  for (const item of fs.readdirSync(dir, { withFileTypes: true })) {
    const file = path.join(dir, item.name);
    if (item.isDirectory()) visit(file);
    else if (/\.(json|ya?ml|txt)$/.test(file)) {
      let value = fs.readFileSync(file, 'utf8');
      for (const [key, replacement] of Object.entries(replacements)) value = value.replaceAll(key, file.endsWith('.json') ? JSON.stringify(replacement).slice(1,-1) : replacement);
      fs.writeFileSync(file, value);
    }
  }
}
visit(target);
console.log('Proyecto preparado: ' + target + '\nAbra esta carpeta en VS Code y siga el README del módulo.');
