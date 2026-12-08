import http from 'node:http';
import { pathToFileURL } from 'node:url';
import { loadHandlers } from './load-function.mjs';
export function createRestaurantServer() {
  const handlers = loadHandlers();
  return http.createServer(async (req, res) => {
    try {
      const url = new URL(req.url, 'http://localhost');
      const fn = req.method === 'GET' && url.pathname === '/api/dishes' ? handlers.dishes
        : req.method === 'POST' && url.pathname === '/api/orders' ? handlers.placeOrder : null;
      if (!fn) { res.writeHead(404); res.end(); return; }
      let body = '', bytes = 0;
      for await (const chunk of req) {
        bytes += chunk.length;
        if (bytes > 65536) { res.writeHead(413); res.end(); return; }
        body += chunk;
      }
      const result = await fn({ query: url.searchParams, json: async () => JSON.parse(body) }, { error() {} });
      res.writeHead(result.status ?? 200, { 'Content-Type': 'application/json; charset=utf-8' });
      res.end(JSON.stringify(result.jsonBody));
    } catch { res.writeHead(500); res.end('{"message":"Local demo error"}'); }
  });
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  createRestaurantServer().listen(7071, '127.0.0.1', () => console.log('Demo simulada: http://127.0.0.1:7071/api/dishes (Ctrl+C para detener)'));
}
