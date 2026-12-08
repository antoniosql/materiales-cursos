import { delay } from './utils';
import { getClient } from './graphClient';
import { Config } from './models/Config';
const client = getClient();
// PATCH is asynchronous. Do not ingest until the connection reaches ready.
export async function ensureSchema(config: Config): Promise<void> {
  const endpoint = `/external/connections/${config.connector.id}`;
  let schema: any;
  try { schema = await client.api(endpoint + '/schema').get(); }
  catch (error) { if (error.statusCode !== 404) throw error; }
  if (!schema?.properties?.length) {
    await client.api(endpoint + '/schema').patch({ baseType: 'microsoft.graph.externalItem', properties: config.connector.schema });
  }
  for (let attempt = 0; attempt < 80; attempt++) {
    const connection = await client.api(endpoint).get();
    if (connection.state === 'ready') return;
    if (connection.state === 'limitExceeded' || connection.state === 'obsolete') throw new Error('Connection state: ' + connection.state);
    await delay(15000);
  }
  throw new Error('Schema did not become ready within 20 minutes');
}
