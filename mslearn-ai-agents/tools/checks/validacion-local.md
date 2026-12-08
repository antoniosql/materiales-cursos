# Validación de los laboratorios en Windows

El 7 de diciembre de 2026 se ejecutaron ejercicios de las cuatro prácticas consolidadas con Python 3.13.14, la sesión de Azure CLI de la cuenta de laboratorio de Verne y el modelo `gpt-4o` del proyecto existente de Microsoft Foundry.

| Práctica | Ejecución | Resultado observado |
| --- | --- | --- |
| A · Construcción y herramientas | Consulta a `agent_with_functions.py` y llamadas a las herramientas MCP del ejercicio | El agente contestó sobre las operaciones de Caldova. Las herramientas devolvieron datos de inventario y consumo y calcularon el escenario de 125.000. |
| B · Conocimiento empresarial | Consulta al agente de `knowledge_agent.py` | La respuesta distinguió los plazos de revisión de cinco y dos días laborables. |
| C · Agentes y orquestación | `expense_agent.py`, `ticket_triage.py`, `feedback_agents.py` y la solución A2A | El agente de gastos calculó 215,40 USD. El triaje enrutó tres casos y el flujo de revisión completó tres pasos. Los servicios A2A de títulos, esquemas y enrutamiento respondieron a `/health`. Una petición a `/message` devolvió un título y seis pasos. |
| D · Observabilidad y evaluación | `traced_agent.py` y `evaluate_agent.py` | El agente contestó tres preguntas. La evaluación terminó con diez casos. La proporción de aprobados fue 9/10 en fundamentación, 10/10 en relevancia y 10/10 en similitud. |

### Instalación y comprobaciones locales

Se instalaron las dependencias de las doce carpetas de laboratorio en entornos independientes. El agente hospedado de A usó además su propio `hosted_agent/requirements.txt`. El comprobador de prerrequisitos de 05a detectó Python, Git, Azure CLI con sesión iniciada, Azure Developer CLI y el motor de Docker en ejecución.

Las seis comprobaciones de contenido y generación pasaron. El comprobador de contratos SDK pasó en once de los doce entornos principales. En A, el análisis recursivo también comprueba archivos de `hosted_agent` con el intérprete principal y señala cuatro importaciones ausentes. Se verificaron por separado las catorce importaciones de símbolos de `azure.ai.agentserver` que usan los dos archivos `hosted_agent/main.py` con el entorno que instala ese SDK.

### Alcance de la ejecución

Las versiones de los SDK varían entre ejercicios. El [requirements de la raíz](../../requirements.txt) identifica los manifiestos correspondientes. La instalación y la carga de los SDK de los ejercicios individuales complementan las pruebas funcionales de A–D. El despliegue de un agente hospedado, la ingestión de trazas en Application Insights y las actividades de seguridad quedan fuera de las pruebas funcionales registradas aquí.
