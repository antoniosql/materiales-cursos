# Seminario: RAG y Copilot Studio
![Banner del seminario](assets/images/banner.png)
Bienvenido/a 👋  
Aquí encontrarás los **apuntes y prácticas** del seminario, organizados por sesiones para que puedas **navegar por módulos**, buscar conceptos y reutilizar ejemplos como “recetario” de implementación.

[Empezar por la Sesión 1.1](<01 Fundamentos RAG/sesion1_1_arquitectura_rag_entorno_empresarial.md>)

[Ver toda la estructura](#estructura-del-seminario)

---

## ¿Qué vas a aprender?

- Diseñar una **arquitectura RAG** en entorno empresarial (ingesta → indexación → recuperación → respuesta).
- Entender *por qué* funciona (y *por qué falla*) la **recuperación semántica**: chunking, embeddings, búsqueda híbrida, metadatos.
- Distinguir **memoria** y **RAG**: qué va al modelo, a las instrucciones, a RAG, a la memoria o a una herramienta.
- Implementar y operar un agente en **Copilot Studio** con conocimiento, citaciones y evaluación básica.
- Identificar cuándo **RAG no es suficiente** y conviene un enfoque híbrido: **herramientas (tools)** y **datos estructurados**.
- Medir y mejorar: **evaluación**, **seguridad/gobierno**, **citaciones y trazabilidad**.

---

!!! tip "Cómo usar estos apuntes"
    - Usa el **menú lateral** para moverte por sesiones y bloques.
    - Usa el **buscador** (arriba) para localizar rápidamente términos: *chunking, embeddings, citaciones, prompt injection…*
    - Si estás siguiendo el seminario en orden, avanza de **1.1 → 4.4**.  

---

## Estructura del seminario


-   ### Sesión 1 — Fundamentos operativos de RAG  
    Arquitectura, indexación, embeddings y memoria frente a RAG.

    [Abrir Sesión 1 (recomendado)](<01 Fundamentos RAG/sesion1_1_arquitectura_rag_entorno_empresarial.md>)

    **Bloques**

    - [1.1 Arquitectura RAG en entorno empresarial](<01 Fundamentos RAG/sesion1_1_arquitectura_rag_entorno_empresarial.md>)
    - [1.2 Proceso de indexación documental](<01 Fundamentos RAG/sesion1_2_proceso_indexacion_documental.md>)
    - [1.3 Embeddings y recuperación semántica](<01 Fundamentos RAG/sesion1_3_embeddings_y_recuperacion_semantica.md>)
    - [1.4 Memoria y RAG: cuándo cada cosa](<01 Fundamentos RAG/sesion1_4_memoria_y_rag.md>)

-   ### Sesión 2 — Orígenes de conocimiento y calidad de recuperación  
    Qué fuentes soporta Copilot Studio, cómo se “tratan” internamente y cómo mejorar la calidad de recuperación.

    [Abrir Sesión 2](<02 Origenes Conocimiento/sesion2_1_origenes_soportados_y_tratamiento.md>)
   

    **Bloques**

    - [2.1 Orígenes soportados y su tratamiento](<02 Origenes Conocimiento/sesion2_1_origenes_soportados_y_tratamiento.md>)
    - [2.2 Diferencias operativas clave](<02 Origenes Conocimiento/sesion2_2_diferencias_operativas_clave.md>)
    - [2.3 Factores de calidad de la recuperación](<02 Origenes Conocimiento/sesion2_3_factores_calidad_recuperacion.md>)
    

-   ### Sesión 3 — Arquitectura híbrida: RAG + herramientas + datos  
    Cómo decidir cuándo usar RAG, cuándo usar herramientas (acciones), cómo encaja el dato estructurado y cómo dejar que el agente elija (Agentic RAG).

    [Abrir Sesión 3](<03 Herramientas y Datos Estructurados/sesion3_1_cuando_rag_no_es_suficiente.md>)
   

    **Bloques**

    - [3.1 Cuándo RAG no es suficiente](<03 Herramientas y Datos Estructurados/sesion3_1_cuando_rag_no_es_suficiente.md>)
    - [3.2 Uso de herramientas en Copilot Studio](<03 Herramientas y Datos Estructurados/sesion3_2_uso_herramientas_copilot_studio.md>)
    - [3.3 Datos estructurados y “agentes de datos”](<03 Herramientas y Datos Estructurados/sesion3_3_datos_estructurados_y_agente_datos.md>)
    - [3.4 Agentic RAG](<03 Herramientas y Datos Estructurados/sesion3_4_agentic_rag.md>)

-   ### Sesión 4 — Evaluación, seguridad y gobierno  
    Medición repetible, evaluación en Copilot Studio, controles de seguridad y trazabilidad.

    [Abrir Sesión 4](<04 Evaluación, Seguridad y Gobierno/sesion4_1_evaluacion_calidad.md>)
    [Ir a citaciones y trazabilidad (4.4)](<04 Evaluación, Seguridad y Gobierno/sesion4_4_citaciones_y_trazabilidad.md>)

    **Bloques**

    - [4.1 Evaluación de calidad en sistemas RAG](<04 Evaluación, Seguridad y Gobierno/sesion4_1_evaluacion_calidad.md>)
    - [4.2 Evaluación en Copilot Studio](<04 Evaluación, Seguridad y Gobierno/sesion4_2_evaluacion_en_copilot_studio.md>)
    - [4.3 Seguridad y gobierno](<04 Evaluación, Seguridad y Gobierno/sesion4_3_seguridad_y_gobierno.md>)
    - [4.4 Citaciones y trazabilidad](<04 Evaluación, Seguridad y Gobierno/sesion4_4_citaciones_y_trazabilidad.md>)

---

## Laboratorios

Construyen, paso a paso, un agente híbrido para el caso **FraSoHome**. Empiezan en el LAB 2 y se hacen con el **harness estándar** de Copilot Studio, sin publicar el agente, para no consumir créditos.

| Laboratorio | Qué haces | Después de |
|---|---|---|
| [Índice y materiales](<99 Laboratorios/00 indice.md>) | Caso, documentos y descarga de los materiales | — |
| [LAB 2](<99 Laboratorios/LAB2_Base_de_conocimiento_RAG_en_Copilot_Studio.md>) | Base de conocimiento, citaciones y conflicto de versiones | Sesiones 1 y 2 |
| [LAB 3](<99 Laboratorios/LAB3_Prompting_Citaciones_y_Control_de_Fallback.md>) | Instrucciones, abstención y *prompt injection* | Sesiones 1 y 2 |
| [LAB 4](<99 Laboratorios/LAB4_Conectar_Servidor_Datos_MCP.md>) | Conectar el servidor de datos de FraSoHome (MCP) | Sesión 3 |
| [LAB 5](<99 Laboratorios/LAB5_Arquitectura_Hibrida_MCP_y_RAG.md>) | Métricas del servidor de datos + RAG documental | Sesión 3 |
| [LAB 5b](<99 Laboratorios/LAB5b_Memoria_Glosario_y_Datos_Vivos.md>) | RAG, memoria, glosario y datos vivos | Sesiones 1.4 y 3.4 |
| [LAB 6](<99 Laboratorios/LAB6_Evaluacion_Seguridad_y_Gobierno.md>) | Evaluación, seguridad y gobierno | Sesión 4 |

---

## Ruta rápida recomendada (si tienes poco tiempo)

1. **Empieza por el “mapa”**: [1.1 Arquitectura RAG](<01 Fundamentos RAG/sesion1_1_arquitectura_rag_entorno_empresarial.md>)  
2. **Asegura la base de calidad**: [1.2 Indexación](<01 Fundamentos RAG/sesion1_2_proceso_indexacion_documental.md>) + [1.3 Embeddings](<01 Fundamentos RAG/sesion1_3_embeddings_y_recuperacion_semantica.md>) + [1.4 Memoria y RAG](<01 Fundamentos RAG/sesion1_4_memoria_y_rag.md>)  
3. **Aprende “por qué falla” y cómo operarlo**: [2.3 Factores de calidad](<02 Origenes Conocimiento/sesion2_3_factores_calidad_recuperacion.md>) 
4. **Hazlo robusto**: [3.1 RAG no basta](<03 Herramientas y Datos Estructurados/sesion3_1_cuando_rag_no_es_suficiente.md>) + [3.2 Tools](<03 Herramientas y Datos Estructurados/sesion3_2_uso_herramientas_copilot_studio.md>) + [3.4 Agentic RAG](<03 Herramientas y Datos Estructurados/sesion3_4_agentic_rag.md>)  
5. **Cierra con evaluación y gobierno**: [4.1 Evaluación](<04 Evaluación, Seguridad y Gobierno/sesion4_1_evaluacion_calidad.md>) + [4.3 Seguridad](<04 Evaluación, Seguridad y Gobierno/sesion4_3_seguridad_y_gobierno.md>) + [4.4 Trazabilidad](<04 Evaluación, Seguridad y Gobierno/sesion4_4_citaciones_y_trazabilidad.md>)

---
