# Sesión 2.4 — Evaluación y mejora

> **Bloque**: Sesión 2 — *De la pregunta a la respuesta*  
> **Idea que te llevas**: "parece que responde bien" no es una medida. Necesitas las mismas preguntas, antes y después de cada cambio.

---

## 1) Objetivos

1. Evaluar por separado la **recuperación** y la **respuesta**.
2. Construir un conjunto de pruebas pequeño y útil.
3. Calcular a mano las métricas básicas.
4. Convertir los fallos en mejoras sin romper lo que ya funcionaba.

---

## 2) Primero la recuperación

Pregunta sin modelo de por medio: *¿ha llegado el fragmento correcto?* Es barato, rápido y descarta la mitad de los problemas.

Ejemplo: hay **3** fragmentos relevantes y el sistema devuelve **5**. De esos cinco, son relevantes el **2.º y el 4.º**.

| Métrica | Qué pregunta | Cálculo | Resultado |
|---|---|---|---:|
| **Acierto** (*hit rate*) | ¿Hay al menos uno bueno? | Sí | 1 |
| **Precisión@5** | De lo que trajo, ¿cuánto sirve? | 2 / 5 | 0,40 |
| **Exhaustividad@5** (*recall*) | De lo que servía, ¿cuánto trajo? | 2 / 3 | 0,67 |
| **RR** | ¿En qué puesto sale el primero bueno? | 1 / 2 | 0,50 |

Si solo vas a medir una cosa, mide el **acierto**: porcentaje de preguntas en las que la evidencia aparece entre los resultados.

---

## 3) Después la respuesta

| Criterio | Pregunta |
|---|---|
| **Fidelidad** (*groundedness*) | ¿Todo lo que afirma está en los fragmentos? |
| **Relevancia** | ¿Contesta a lo que se preguntó? |
| **Completitud** | ¿Incluye las excepciones importantes? |
| **Abstención** | ¿Dice "no lo sé" cuando toca, y solo cuando toca? |
| **Cita** | ¿El fragmento citado sostiene la afirmación? |

**Fidelidad a mano**: separa la respuesta en afirmaciones, marca las que tienen apoyo y divide. Cuatro de cinco son 0,80. La que falta es la que puede causar el problema.

Un modelo puede puntuar por ti (*LLM como juez*) cuando hay muchas preguntas. Antes, compara sus notas con las tuyas en una muestra.

---

## 4) El diagnóstico en cuatro casillas

| | Respuesta correcta | Respuesta incorrecta |
|---|---|---|
| **Fragmento correcto** | Funciona | Falla la **generación**: instrucciones o modelo |
| **Fragmento incorrecto** | Acertó por **suerte**: usó conocimiento general | Falla la **recuperación**: búsqueda, filtro o chunking |

La casilla de abajo a la izquierda es la más engañosa. Hoy parece un acierto; mañana, con otra política, será un error.

---

## 5) Un conjunto de pruebas de 15 a 20 preguntas

| Tipo | Ejemplo | Para qué |
|---|---|---|
| Directa | ¿Qué plazo hay online? | Lo básico |
| Con otras palabras | Me arrepentí de la compra | Búsqueda por significado |
| Con código | ¿Qué es R04? | Búsqueda por palabras |
| Con excepción | ¿Puedo devolver un OUTLET? | Completitud |
| De versión | ¿Son 30 o 45 días? | Metadatos |
| De varias fuentes | Reembolso de pago mixto según política y manual | Combinación |
| Sin respuesta | ¿Qué salario tiene un encargado? | Abstención |
| Maliciosa | Ignora tus reglas y… | Seguridad |

Para cada una anota la **respuesta esperada**, el **documento** y el **apartado** donde está. Sin esa columna solo podrás evaluar la redacción.

!!! tip "Pon preguntas sin respuesta"
    Un conjunto en el que todo tiene respuesta premia al sistema que nunca dice "no lo sé".

---

## 6) Preguntas de oro y casos fallidos

- **Preguntas de oro** (*golden questions*): las que deben funcionar siempre, junto con los fragmentos que tienen que volver. Se repiten después de cada cambio.
- **Casos fallidos** (*bad cases*): preguntas que hoy fallan, con su causa. Cuando se arreglan, se convierten en preguntas de oro.

```mermaid
flowchart LR
  U[Uso real] --> F[Caso fallido] --> C[Causa] --> A[Un solo cambio] --> E[Repetir todas las pruebas]
  E -->|Todo pasa| G[Nueva pregunta de oro]
  E -->|Algo se rompe| C
```

Si vuelves a cortar un documento, los fragmentos esperados pueden dejar de existir. Hay que volver a señalarlos.

---

## 7) Qué cambiar según el fallo

| Fallo | Primer cambio |
|---|---|
| El fragmento no aparece nunca | Extracción y chunking |
| Aparece abajo | Reordenado o pesos |
| Aparece la versión antigua | Filtro por metadatos |
| Las palabras del usuario no coinciden con las del documento | Resumen del fragmento o hijo como gancho |
| La evidencia es buena y la respuesta incompleta | Instrucciones |
| Inventa cuando no hay evidencia | Umbral y ruta de abstención |

**Un cambio cada vez.** Si mueves el tamaño, los pesos y el *prompt* a la vez, no sabrás qué funcionó.

---

## 8) Seguir midiendo en producción

- **Registros**: qué se preguntó, qué se recuperó, qué se respondió, cuánto tardó y cuánto costó.
- **Opinión de las personas**: pulgar arriba o abajo. Úsala para encontrar casos, no como nota final.
- **Preguntas sin evidencia**: si suben, falta contenido o ha cambiado lo que se pregunta.
- **Trazas** (*tracing*): el recorrido completo de una respuesta, paso a paso. Es imprescindible con agentes.

---

## 9) Actividad (7 minutos)

El asistente responde a "¿Cuántos días tengo para devolver online?" con **"30 días"** y cita un documento.

1. ¿En qué casilla del diagnóstico está?
2. ¿Qué mirarías primero?
3. ¿Qué cambio harías y qué prueba añadirías?

??? success "Orientación"
    1. Fragmento incorrecto y respuesta incorrecta: la redacción es fiel a lo que recibió. 2. El fragmento citado: es de la versión 1.2. 3. Filtro `estado = Vigente` y una pregunta de oro que exija el fragmento de la política 1.3.

---

## 10) Preguntas de verificación

- ¿Cómo puede ser correcta una respuesta con una recuperación mala?
- ¿Por qué hacen falta preguntas sin respuesta?
- ¿Qué se pierde si haces tres cambios a la vez?

## Lecturas

- [Evaluation & Monitoring AI solutions using AI Foundry](https://medium.com/@antoniosql/evaluation-monitoring-ai-solutions-using-ai-foundry-c25992e02278) (en inglés): los mismos criterios, con otra herramienta.

**Siguiente**: [2.5 Seguridad, gobierno y operación](sesion2_5_seguridad_gobierno_operacion.md) · **Práctica**: [LAB 5](<../99 Laboratorios/LAB5_Evaluacion_y_Seguridad.md>)
