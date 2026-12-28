# Escaleta de los directos

En los directos no se abre ninguna herramienta. Se proyectan los apuntes: diagramas, ejemplos de FraSoHome y actividades.

## Sesión 1 — Del documento al índice (120 min)

| Tiempo | Min | Bloque | Qué se hace | Mensaje que debe quedar |
|---|---:|---|---|---|
| 0:00 | 8 | Apertura | Pregunta al grupo: "¿Cuántos días hay para devolver un sofá en FraSoHome?". Nadie lo sabe; un modelo tampoco, pero contesta | El modelo no conoce tu empresa |
| 0:08 | 17 | 1.1 Qué es RAG | Diagrama de los dos procesos. Tabla "dónde mirar cuando falla" | Son dos sistemas |
| 0:25 | 5 | Actividad 1.1 | Instrucciones, RAG o herramienta. Por encuesta | No todo es RAG |
| 0:30 | 17 | 1.2 Fuentes | Tabla de formatos; el caso de los correos borrados | Se indexa el texto extraído, no el documento |
| 0:47 | 3 | Preguntas | | |
| 0:50 | 27 | 1.3 Chunking | Los dos cortes de la política y la tabla de KPI partida. Dejar 30 segundos para que encuentren el fallo | Un fragmento bueno se entiende solo |
| 1:17 | 8 | Actividad 1.3 | Elegir estructura, en grupos | No hay tamaño universal |
| 1:25 | 5 | **Pausa** | | |
| 1:30 | 20 | 1.4 Embeddings | Tabla de tres dimensiones. Lo que un *embedding* no sabe. Qué guarda una base vectorial | Cerca no es correcto |
| 1:50 | 5 | Actividad 1.4 | ¿Qué índice lo encuentra? | Hacen falta los dos |
| 1:55 | 5 | Cierre | Resumen y aviso: hacer el LAB 0 antes de la sesión 2 | |

**Si vas justo**: deja como lectura el rastreo web, la canalización de conocimiento y los *embeddings* multimodales.  
**No recortes**: el corte de la política, el de KPI y "lo que un *embedding* no sabe". La sesión 2 se apoya en ellos.

## Sesión 2 — De la pregunta a la respuesta (120 min)

| Tiempo | Min | Bloque | Qué se hace | Mensaje que debe quedar |
|---|---:|---|---|---|
| 0:00 | 5 | Repaso | Tres preguntas de verificación de la sesión 1 | |
| 0:05 | 27 | 2.1 Recuperación | El embudo. Cálculo de pesos en directo. El aviso "OBSOLETA" que se queda en otro fragmento | Filtra, combina y ordena |
| 0:32 | 6 | Actividad 2.1 | ¿Qué ajuste cambiarías? | El orden de diagnóstico |
| 0:38 | 20 | 2.2 Generación | Abstención como ruta. Tipos de aplicación. Memoria frente a RAG | La abstención se diseña |
| 0:58 | 7 | Actividad 2.2 | Dibujar el flujo con cuatro reglas | |
| 1:05 | 5 | **Pausa** | | |
| 1:10 | 14 | 2.3 Agentic RAG | Tabla clásico / rutas / agéntico. Descripciones que ayudan y que no | Flexibilidad a cambio de previsibilidad |
| 1:24 | 16 | 2.4 Evaluación | Calcular precisión y exhaustividad con el ejemplo. Las cuatro casillas | Mide la recuperación primero |
| 1:40 | 5 | Actividad 2.4 | El caso de los 30 días | |
| 1:45 | 10 | 2.5 Seguridad y operación | Permisos que se pierden al copiar; de dónde viene el coste | La seguridad empieza en lo que indexas |
| 1:55 | 5 | Cierre | Cinco ideas finales, vídeos, laboratorios y proyecto | |

**Si vas justo**: deja como lectura las piezas del flujo, las profundidades de recuperación y la publicación.  
**No recortes**: el umbral, los metadatos, la abstención y las cuatro casillas.

## Preguntas que suelen salir

| Pregunta | Respuesta corta |
|---|---|
| "Con ventanas de contexto enormes, ¿sigue haciendo falta RAG?" | Para un documento, quizá no. Con muchos documentos, permisos y versiones, sí: pagas por lo que envías y necesitas saber de dónde salió |
| "¿Qué tamaño de fragmento uso?" | El que deje enteros los apartados de tu documento más difícil. Se comprueba en la vista previa |
| "¿Cuál es la mejor base vectorial?" | Con unos miles de fragmentos, la que ya traiga tu herramienta. La calidad se decide antes |
| "¿Puedo subir los datos de mi empresa?" | En el curso, no. En real, después de mirar dónde se procesan, quién accede y cuánto se guardan |
