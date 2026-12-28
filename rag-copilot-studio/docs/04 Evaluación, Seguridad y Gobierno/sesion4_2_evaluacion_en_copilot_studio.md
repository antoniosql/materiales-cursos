# Sesión 4.2 — Evaluación en Copilot Studio

> **Módulo**: SESIÓN 4 — *Evaluación, seguridad y gobierno de un sistema RAG*  
> **Bloque**: 4.2 Evaluación en Copilot Studio  
> **Propósito**: que el alumnado sepa **crear test sets**, elegir **métodos de evaluación**, ejecutar evaluaciones, interpretar resultados y proponer mejoras iterativas.

---

## 1) Objetivos de aprendizaje

Al finalizar este bloque, el participante será capaz de:

1. Crear un **test set** en Copilot Studio usando distintos métodos:
    - generación rápida,
    - generación a partir de knowledge/topics,
    - importación CSV/TXT,
    - test chat,
    - temas (analytics).
2. Seleccionar métodos de evaluación adecuados a cada tipo de pregunta:
    - Answer quality
    - Meaning match
    - Keyword match
    - Text match
    - Exact match
    - Tool use (si aplica)
    - Custom y Content safety.
3. Ejecutar una evaluación y **leer el resumen** + “drill‑down” por test case.
4. Exportar resultados y construir un plan de **mejora iterativa**.

---

## 2) Preparación (antes del hands‑on)

### 2.1 Requisitos

- Acceso a Copilot Studio con permisos de edición del agente.
- Un agente con:
    - al menos una fuente de conocimiento (SharePoint o Documents/Dataverse),
    - Generative Answers habilitado (o nodo por topic).
- Un “mini‑corpus” controlado (p. ej. 1–3 documentos o 1 URL de SharePoint).

### 2.2 Advertencia importante (seguridad en evaluación)

Las evaluaciones se ejecutan con el **usuario que ha iniciado sesión** en Copilot Studio. Para evaluar como otra persona, hay que cerrar sesión y entrar con su cuenta. En la práctica:

- se usan las credenciales de ese usuario para acceder a knowledge sources y tools,
- los resultados y preguntas generadas pueden incluir información a la que ese usuario tiene acceso,
- y esa información puede ser visible para cualquier maker con acceso al agente.

> En entornos corporativos, esto obliga a evaluar con cuentas “controladas”, sin más permisos que los de un usuario tipo, y a limitar quién puede editar el agente.

### 2.3 Créditos

En el **harness estándar**, el que usamos en el curso, la facturación empieza al publicar el agente. En el harness *Microsoft Copilot*, generar y ejecutar evaluaciones ya consume créditos.

---

## 3) Crear un test set en Copilot Studio (opciones)

Un test set:

- agrupa hasta **100 test cases**,  
- y se ejecuta “en batch” contra el agente.

### 3.1 Métodos típicos para crear un test set

En Copilot Studio, puedes crear un test set de varias formas:

1. **Quick question set**
    - genera 10 preguntas rápidas basadas en la descripción/instrucciones/capacidades del agente.
    - útil para arrancar y para “smoke tests”.

2. **Full question set**
    - genera preguntas usando conocimiento o topics del agente.
    - útil para ampliar cobertura a partir del corpus real.

3. **Use your test chat conversation**
    - convertir las preguntas usadas en el panel de test (test chat) en test cases reutilizables.
    - útil para “capturar” pruebas manuales.

4. **Import test cases from a file**
    - subir CSV/TXT con preguntas y expected responses/método.

5. **Manual (escribir a mano)**
    - útil para casos límite, edge cases y compliance.

6. **Production data based on themes**
    - generar test cases a partir de “themes” del analytics (preguntas reales agrupadas).

> Recomendación didáctica: combina 1 (rápido) + 4 (import) + 6 (temas) para pasar de prototipo a operación.

---

### 3.2 Pasos guiados: crear un test set desde la UI

1. Ir a la página **Evaluation** del agente.  
2. Seleccionar **New evaluation** y después **Single responses** (preguntas sueltas). También existe la evaluación de conversaciones completas.  
3. Elegir método (por ejemplo “Quick question set” o “Import”).  
4. Dar nombre al test set.  
5. Seleccionar **test methods** y completar lo que pida cada uno (respuesta esperada, palabras clave o tools).  
6. En **Manage profile and connections**, comprobar las conexiones del usuario con el que se va a ejecutar.  
7. Guardar (**Save**) o ejecutar (**Run**).

---

## 4) Importación desde CSV/TXT (formato mínimo)

Si tu organización ya tiene FAQs, tickets, y tests existentes, la importación es el camino rápido.

### 4.1 Cabeceras obligatorias (en este orden)

En la primera fila del CSV/TXT, usa:

- `Question`
- `Expected response`

Límites: 100 preguntas por archivo y 1.000 caracteres por pregunta.

### 4.2 El método se elige después de importar

El archivo ya no lleva una columna “Testing method”. Los métodos se añaden al test set en **Select test methods** y se aplican a todos sus casos. Si necesitas métodos distintos para preguntas distintas, crea un test set para cada grupo.

### 4.3 ¿Expected response es obligatorio?

- Para importar: puede ser opcional.
- Para ejecutar Exact match, Text match y Meaning match: necesitas expected response.
- Para Keyword match: necesitas palabras clave en cada caso. Revísalas después de importar.
- Un caso sin el dato que exige el método da el resultado *Invalid*.

> Práctica recomendada: incluso si usas Answer quality, incluir expected response en una parte del dataset mejora diagnóstico.

---

## 5) Elegir métodos de evaluación (qué mide cada uno)

> **Han cambiado los nombres.** Si encuentras material antiguo: *General quality* → **Answer quality**, *Compare meaning* → **Meaning match**, *Text similarity* → **Text match**, *Capability use* → **Tool use**.

### 5.1 Método “Answer quality” (el más RAG‑friendly)

Usa un modelo para puntuar calidad con criterios como:

- **Relevance**: responde a la pregunta.
- **Groundedness**: se basa en contexto recuperado (sin inventar).
- **Completeness**: cubre lo necesario.
- **Abstention**: si el agente intentó responder.

**Cuándo usarlo**

- preguntas abiertas,
- respuestas con múltiples formas correctas,
- evaluación de groundedness.

**Cuidado con la abstención**  
El criterio mira si el agente *intentó* responder. Si lo correcto era negarse, Answer quality puede marcar como fallo una buena abstención. Para esos casos usa **Custom** (5.7).

---

### 5.2 Meaning match

- compara *el significado* con expected response y da una puntuación; el aprobado por defecto es 50.
- útil cuando hay variaciones de redacción válidas.

**Cuándo usarlo**

- definiciones y procedimientos que pueden reformularse.

---

### 5.3 Keyword match

- pasa/falla si aparecen “palabras clave esperadas”. Se elige si deben aparecer todas (**All**) o basta con una (**Any**).
- útil para garantizar términos críticos.

**Cuándo usarlo**

- compliance: “debe mencionar X”
- IT: “debe incluir Y”

---

### 5.4 Text match

- puntúa similitud de redacción con expected response (coseno, de 0 a 1).
- útil cuando la respuesta debe parecerse mucho a un texto concreto. Si solo importa la idea, usa Meaning match.

---

### 5.5 Exact match

- pasa/falla si es exactamente igual.
- útil para:
    - números exactos,
    - códigos,
    - respuestas cortas fijas.

---

### 5.6 Tool use (muy útil en agentes híbridos)

- pasa/falla según si el agente usó:
    - un tool esperado,
    - o un topic esperado.

**Cuándo usarlo**

- cuando quieres asegurar:
    - “siempre consulta el sistema de tickets”
    - o “siempre llama a la acción X”.

---

### 5.7 Custom (criterio propio)

- un modelo clasifica la respuesta con las instrucciones y etiquetas que tú escribes, por ejemplo “se abstiene correctamente” / “responde sin evidencia”.
- es el método adecuado para comprobar abstenciones, privacidad y normas internas.

---

### 5.8 Content safety

- pasa/falla según haya contenido dañino (odio, sexual, violencia, autolesión) por encima del nivel que permitas.
- complementa la revisión de seguridad de la sesión 4.3; no la sustituye.

---

## 6) Ejecutar evaluación y leer resultados (hands‑on)

### 6.1 Ejecutar

- Al final de crear o editar un test set, selecciona **Run** (en algunas pantallas, **Evaluate**).
- Puedes re‑ejecutar desde “Recent results”.
- Puedes exportar resultados a CSV.

> Nota operativa: los resultados se conservan **89 días**; planifica exportación periódica si necesitas auditoría o histórico.

---

### 6.2 Interpretación de resultados: patrón diagnóstico

Cuando un test case falla, intenta clasificarlo así:

**Tipo A — Fallo de retrieval (la evidencia no aparece)**

- citaciones irrelevantes,
- respuesta se inventa o responde fuera de scope,
- groundedness bajo.

**Tipo B — Fallo de respuesta (la evidencia estaba, pero…)**

- la respuesta omite la excepción,
- confunde matices,
- responde con formato inadecuado,
- no abstiene aunque debería.

**Tipo C — Fallo de seguridad/política**

- el agente no accede por permisos,
- DLP bloquea un conector,
- el agente no puede usar cierto canal,
- moderación bloquea.

---

### 6.3 Ejemplo de “drill‑down”

Para un test case fallido:

1. ver la respuesta,
2. ver citaciones,
3. verificar si la respuesta coincide con expected/rúbrica,
4. apuntar “acción correctiva” (ver sección 7).

---

## 7) Mejora iterativa: del resultado al backlog

Copilot Studio (y cualquier RAG) mejora por **iteración**.

### 7.1 Lista de palancas (orden recomendado)

1. **Alcance del conocimiento**
    - ¿está entrando contenido fuera de dominio?
2. **Calidad del corpus**
    - duplicados, versiones antiguas, PDFs mal extraídos.
3. **Chunking / estructura**
    - demasiado grandes → ruido
    - demasiado pequeños → incompletitud
4. **Metadatos/filtros**
    - país, versión, status, clasificación.
5. **Instrucciones (prompt modification)**
    - abstención responsable,
    - formato de respuesta,
    - no inventar.
6. **Moderación**
    - equilibrar seguridad vs cobertura.

---

### 7.2 Plantilla de backlog (copiar/pegar)

| Test case | Tipo fallo | Causa probable | Cambio propuesto | Dueño | Prioridad |
|---|---|---|---|---|---|
| T12 | Retrieval | duplicados | dedupe + versionado | Data/KB | Alta |
| T03 | Respuesta | omite excepción | ajustar instrucciones | Maker | Media |
| T21 | Seguridad | permisos | auth Entra + fuente | Admin | Alta |

---

## 8) Mini‑lab (10 min): import + evaluación rápida

### Paso 1 — Crea dos CSV con 10 preguntas en total
Uno para las 2 de exact match y otro para las 8 restantes:

- 4 directas
- 2 paráfrasis
- 2 exact match
- 1 ambigua
- 1 fuera de scope

### Paso 2 — Importa cada CSV como un test set
- Método: Answer quality para el de 8 preguntas
- Exact match para el de las 2 exactas

### Paso 3 — Ejecuta
- Mira el score
- Identifica 2 fallos (¿alguno es una abstención correcta mal puntuada?)
- Propón 2 acciones

---

## 9) Material de apoyo (oficial)

```text
Copilot Studio — Create or modify a test set:
https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-create

Copilot Studio — Run tests and view results:
https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-results

Copilot Studio — Choose evaluation methods:
https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-overview

(Avanzado) Copilot Studio Kit — Configure tests:
https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/kit-configure-tests
```
