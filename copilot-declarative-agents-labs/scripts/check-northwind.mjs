// Optional live probe. Offline tests never assert that this public service is online.
const base = 'https://services.odata.org/northwind/northwind.svc/';
for (const [resource, field, collection] of [['Customers?$top=1&$format=json','CustomerID',true], ["Customers('ALFKI')?$format=json",'CustomerID',false], ["Orders?$filter=CustomerID%20eq%20'ALFKI'&$top=1&$format=json",'OrderID',true]]) {
  const response = await fetch(base + resource, { headers: { Accept: 'application/json' }, signal: AbortSignal.timeout(20000) });
  if (!response.ok) throw new Error('Northwind HTTP ' + response.status);
  const body = await response.json();
  const row = collection ? body.value?.[0] : body;
  if (!row || row[field] === undefined) throw new Error('Respuesta incompatible: ' + resource);
  console.log('OK ' + resource);
}
