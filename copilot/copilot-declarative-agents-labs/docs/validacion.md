# Informe de validación

## Los nueve agentes respondieron en Microsoft 365 Copilot

El 7 de diciembre de 2026 se ejecutaron las soluciones en Windows con la cuenta de laboratorio de Verne. El Toolkit validó los nueve paquetes y los registró en Microsoft 365. Se abrió cada agente por su identificador de registro, incluidos los dos que se llaman *Il Ristorante*.

| Práctica | Prueba en Copilot | Evidencia contrastada |
| --- | --- | --- |
| 02-01 | Preguntar al agente inicial cómo atiende una consulta técnica sin datos | Abrió con «Agente de práctica creado con Agents Toolkit», como exige su instrucción. Explicó que carecía de base documental y que comunicaría qué datos podía verificar. |
| 02-02 | Consultar la autonomía y la cámara del Eagle Air | Citó `Eagle Air.docx` en SharePoint. Los 35 minutos coinciden con la ficha, que describe la cámara sin especificar su resolución. |
| 02-03 | Ejecutar el iniciador de comparación | Citó las fichas del Eagle Air y el Contoso Quad. La autonomía de 35 y 30 minutos, respectivamente, coincide con los documentos. |
| 03 | Repetir la consulta al agente del reto | Citó la ficha Eagle Air de Backoffice y devolvió la misma autonomía y la misma limitación sobre la cámara. |
| 04 | Consultar el menú y confirmar dos Classic Italian Frittata | El agente devolvió 8,99 por unidad y 17,98 por el pedido simulado 8337. El host de Functions registró la ejecución correcta de `dishes` y `orders`. |
| 05 | Abrir una cita del menú y confirmar el mismo pedido | La tarjeta de la frittata mostró `eggs, dairy` y 8,99 €. La tarjeta de pedido mostró el identificador 8926, el estado `confirmed` y 17,98 €. Los identificadores son aleatorios en cada ejecución. |
| 06 | Consultar ALFKI y sus cinco últimos pedidos | El cliente es Alfreds Futterkiste. Los pedidos 11011, 10952, 10835, 10702 y 10692 coincidieron, en ese orden, con la consulta directa al servicio OData. |
| 07 | Pedir dos reglas de TI con fuente | Citó *Password Management Policy* e *Incident Response Policy*. El mínimo de 12 caracteres y los canales de notificación coincidieron con los Markdown del conector. |
| 08 | Consultar el proceso de compra de Woodgrove | Citó la política POL-002. El límite de 10.000 USD para la aprobación por el responsable y los plazos de 48 horas para inspeccionar y 24 horas para comunicar discrepancias coincidieron con el original. |

### Entorno con el que se reprodujeron las pruebas

- `npm run check` completó 187 comprobaciones estructurales y 14 pruebas, todas aprobadas. `npm run check:northwind` completó las tres consultas al servicio público.
- Se ejecutaron `npm ci` y la compilación en las copias de las prácticas 04, 05 y el conector 07. La raíz usó Node.js 24.16.0. Los dos hosts de Azure Functions Core Tools 4.0.6610 usaron Node.js 20.20.2 y Azurite. Con Node.js 24, esta versión instalada de Core Tools rechazó el arranque.
- Se publicaron ocho DOCX en Backoffice. Microsoft Graph devolvió los diez elementos del conector 07 y los veintidós del 08. Las consultas en Copilot validaron la recuperación de los documentos y políticas citados en la tabla.
- Para repetir las acciones de 04 y 05, inicie Functions y el túnel de desarrollo. Si la dirección cambia, actualice `OPENAPI_SERVER_URL` en la copia de trabajo y vuelva a aprovisionar el agente antes de abrirlo en Copilot. La biblioteca y las conexiones de prueba permanecen en el tenant.

## Validación anterior en el entorno de creación

Fecha: 7 de diciembre de 2026. Entorno: Windows, Node.js 24.21.0.

### Ejecutado

- Verificación SHA-256 de 151 archivos originales y referencias entre manifiesto, agente, plugin, OpenAPI e instrucciones: 187 comprobaciones estructurales.
- Pruebas automatizadas de pedidos, filtros, contratos y tarjetas; documentos, secuencia Graph simulada, espera del esquema, fallo de esquema, 429/Retry-After y 403; bloqueo de Location hacia un dominio externo.
- Dry-run del conector de ejecución única: 22 documentos, IDs estables y ACL explícita.
- Resultado de `npm run check`: 13 pruebas aprobadas, 0 fallidas y 1 omitida por bloqueo TCP local. Incluye igualdad entre las tarjetas editables y las plantillas embebidas.
- Preparación real de copias de los módulos 2 y 8, con sustitución de URL e ID de conexión.
- Sonda de Northwind intentada: no pudo resolver `services.odata.org` (`ENOTFOUND`) en este entorno. Su resultado no se considera aprobado.

### Límites

La conexión HTTP a localhost queda bloqueada con `EACCES` en el entorno de creación. El test de extremo a extremo local se marca como omitido únicamente por ese motivo; se prueban directamente los handlers reales. Ejecute `npm run check` fuera de este entorno para completar esa prueba.

No se ejecutaron `npm ci`/compilación con TypeScript de las muestras dependientes de paquetes, ni Azure Functions, aprovisionamiento de agentes, consentimiento Entra, llamadas reales a Graph, indexación o inferencia en Copilot. Se conserva el lockfile de cada muestra. El adaptador de pruebas elimina tipos para ejecutar los handlers; no realiza comprobación estática de tipos ni emula el host de Azure Functions.

La validación de manifiestos es estructural local: no es una validación completa contra los JSON Schema publicados ni contra las políticas de un tenant. Antes de clase ejecute la validación del Toolkit y pruebe cada agente con las cuentas del curso. Las pruebas Graph son simuladas y no acreditan permisos reales ni disponibilidad del servicio.

## Repetir

```powershell
npm run check
npm run check:northwind
node labs/08-reto-contenido-externo/solution/connector/ingest.mjs
```

Para validación de cloud siga los README de los módulos 2–8 y registre evidencia de cada prueba. No sustituya un resultado pendiente por una captura de datos sintéticos.
