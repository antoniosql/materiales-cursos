# Agentes declarativos de Microsoft 365 Copilot — laboratorios en español

Repositorio docente para impartir la ruta [Build declarative agents for Microsoft 365 Copilot using Visual Studio Code](https://learn.microsoft.com/en-us/training/paths/copilot-microsoft-365-declarative-agents-visual-studio-code/). Revisión de fuentes: **7 de diciembre de 2026**.

Incluye los ejemplos originales de Microsoft y PnP, proyectos editables, soluciones propuestas para los tres retos, documentos de prueba, contratos OpenAPI, Adaptive Cards, un conector de ingesta y guiones de demostración. Las soluciones de los retos son adaptaciones docentes: Microsoft plantea esos retos sin solución paso a paso. El módulo 1 es conceptual y tiene un guion de demostración, no un laboratorio oficial de código.

## Empezar

Abra esta carpeta en VS Code. Para las comprobaciones y demos locales use **Node.js 24** y Git; no hace falta ejecutar `npm install` en la raíz:

```powershell
npm run check
npm run demo:restaurant
# En otra terminal:
Invoke-RestMethod 'http://127.0.0.1:7071/api/dishes'
```

Para preparar una copia de un proyecto sin modificar las soluciones:

```powershell
node scripts/prepare.mjs --lab 02-01
node scripts/prepare.mjs --lab 03 --starter
node scripts/prepare.mjs --lab 02-03 --documents-url 'https://TU_TENANT.sharepoint.com/sites/TU_SITIO/Shared%20Documents/Products'
node scripts/prepare.mjs --lab 07 --connection-id policieslocal
```

Cada comando copia el proyecto a `.work/<ID>`. Abra **esa carpeta concreta** en VS Code para que Agents Toolkit encuentre su manifiesto y su configuración. El script rechaza sobrescribir una copia existente. Consulte [preparación del entorno](docs/preparacion.md) antes de F5: las pruebas en Copilot requieren cuenta, permisos y configuración de Microsoft 365.

## Material por módulo

| Módulo | Prácticas y código | Entregable |
|---|---|---|
| 1. Fundamentos | [Guion](labs/01-fundamentos/README.md) | Comparación de capacidades e instrucciones |
| 2. Primer agente | [Tres proyectos incrementales](labs/02-primer-agente/README.md) | Agente, documentos y conversation starters |
| 3. Reto: documentos | [Starter y solución](labs/03-reto-documentos/README.md) | Soporte Contoso con fuentes y límites |
| 4. Acciones API | [Starter y solución](labs/04-acciones-api/README.md) | Ristorante: menú y pedidos simulados |
| 5. Adaptive Cards | [Starter y solución](labs/05-adaptive-cards/README.md) | Tarjetas de platos y confirmación de pedido |
| 6. Reto: datos | [Starter y solución](labs/06-reto-northwind/README.md) | Clientes y pedidos Northwind con tarjetas |
| 7. Conector | [Agente y Azure Functions](labs/07-conector-politicas/README.md) | Políticas IT en Microsoft Graph |
| 8. Reto: contenido externo | [Starter, agente y conector](labs/08-reto-contenido-externo/README.md) | Ingesta de 22 documentos de ejemplo |

[Mapa de todas las unidades prácticas](docs/cobertura.md) · [Guía del formador](docs/guia-formador.md) · [Validación y límites](docs/validacion.md) · [Procedencia](THIRD_PARTY_NOTICES.md)

## Organización

- `upstream/`: 151 archivos originales con sus licencias; no editarlos. Incluye los 8 DOCX de Contoso y 22 documentos Markdown de políticas.
- `labs/`: proyectos para trabajar, separados de los originales. `starter` es el punto de partida y `solution` la propuesta docente. Los proyectos incrementales del módulo 2 constituyen sus propias soluciones.
- `scripts/`: preparación de copias, validación estructural, servidor de demostración y comprobación opcional del servicio Northwind.
- `tests/`: pruebas automáticas sin llamadas a Microsoft 365; datos de Northwind sintéticos, no una descarga del servicio.
- `sources.lock.json`: repositorio, árbol Git, SHA del blob y SHA-256 de cada archivo original. Un SHA de árbol no es un SHA de commit.
- `.work/`: copias locales, dependencias, credenciales y artefactos de trabajo ignorados por Git.

El repositorio Git es local y no tiene remoto. No se ha aprovisionado ningún recurso en Azure o Microsoft 365. La API de pedidos es una simulación sin persistencia. Los conectores de ejemplo asignan acceso `everyone` a documentos públicos de muestra; para documentos reales hay que implementar sus ACL correspondientes.

Las pruebas offline validan lógica y referencias; no acreditan el despliegue en un tenant. Consulte el informe de validación para las comprobaciones que no pudo ejecutar este entorno.
