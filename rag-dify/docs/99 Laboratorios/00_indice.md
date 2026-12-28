# Laboratorios: el asistente de FraSoHome en Dify

**FraSoHome** es una cadena ficticia de muebles y decoración con tiendas físicas y venta online. Su plantilla pierde tiempo buscando políticas, definiciones y procedimientos repartidos en documentos. Vas a construir un asistente que responda con evidencia y sepa callarse cuando no la tiene.

En la teoría no hemos usado ninguna herramienta. Aquí trabajamos con **Dify**, que permite ver y ajustar cada pieza sin programar.

## Recorrido

| Lab | Qué construyes | Teoría | Tiempo |
|---|---|---|---|
| [LAB 0](LAB0_Preparar_el_Entorno.md) | Cuenta, modelos y límites | — | 20 min |
| [LAB 1](LAB1_Chunking.md) | La misma política cortada de tres formas | 1.3 | 60 min |
| [LAB 2](LAB2_Indices_y_Recuperacion.md) | La base de conocimiento y su búsqueda, calibrada | 1.4 y 2.1 | 75 min |
| [LAB 3](LAB3_Primer_Chatflow_RAG.md) | Un asistente con citas y abstención | 2.2 | 60 min |
| [LAB 4](LAB4_Metadatos_Versiones_y_Rutas.md) | Control de versiones y rutas por tema | 2.1 y 2.2 | 60 min |
| [LAB 5](LAB5_Evaluacion_y_Seguridad.md) | Pruebas, mejora y ataques | 2.4 y 2.5 | 90 min |
| [LAB 6](LAB6_Agentic_RAG.md) | Base agéntica y agente | 2.1 y 2.3 | 75 min |
| [LAB 7](LAB7_Knowledge_Pipeline.md) (opcional) | Canalización de preguntas y respuestas | 1.2 y 1.3 | 40 min |
| [Proyecto final](PROYECTO_Final.md) | El mismo método con tus documentos | Todo | — |

Los labs 1 a 5 se encadenan. El 6 y el 7 crean sus propias bases.

¿No encuentras cómo se llama algo en Dify? Consulta el [mapa de conceptos](mapa_de_conceptos.md).

## Materiales

**Documentos** (los mismos del seminario de RAG con Copilot Studio):

- [materiales.zip](https://github.com/antoniosql/materiales-cursos/raw/main/rag-copilot-studio/materiales/materiales.zip): descomprímelo y usa la carpeta `Documentos_Knowledge_Clasificados`.

**Ficheros propios de este curso**:

| Fichero | Uso |
|---|---|
| [FS_TestSet_RAG.csv](https://github.com/antoniosql/materiales-cursos/raw/main/rag-dify/materiales/FS_TestSet_RAG.csv) | 18 preguntas con respuesta, documento y apartado esperados (LAB 5) |
| [FS_Metadatos_Documentos.csv](https://github.com/antoniosql/materiales-cursos/raw/main/rag-dify/materiales/FS_Metadatos_Documentos.csv) | Valores de los metadatos (LAB 4) |
| [FS_FAQ_QA.csv](https://github.com/antoniosql/materiales-cursos/raw/main/rag-dify/materiales/FS_FAQ_QA.csv) | Preguntas frecuentes en dos columnas (LAB 7) |
| [Plantilla_Registro_Pruebas.csv](https://github.com/antoniosql/materiales-cursos/raw/main/rag-dify/materiales/Plantilla_Registro_Pruebas.csv) | Para anotar resultados antes y después (LAB 5) |

### Documentos del caso

| Código | Documento | Estado | Se usa en |
|---|---|---|---|
| FS-KB-01 | Política de devoluciones v1.3 | Vigente | LAB 1 en adelante |
| FS-KB-02 | Política de devoluciones v1.2 | **Obsoleta** | LAB 4 y LAB 6 |
| FS-KB-03 | Diccionario de KPI | Vigente | LAB 1 en adelante |
| FS-KB-04 | Manual de tienda, caja y pagos mixtos | Vigente | LAB 2 en adelante |
| FS-KB-05 | Guía de conciliación de pagos | Vigente | LAB 2 en adelante |
| FS-KB-06 | Taxonomía de catálogo y SKU | Vigente | LAB 2 en adelante |
| FS-KB-07 | Guía de fidelización | Vigente | LAB 2 en adelante |
| FS-KB-08 | Política de datos y permisos del asistente | Vigente | LAB 2 en adelante |
| FS-KB-09 | Preguntas frecuentes internas | Vigente | LAB 2 en adelante |
| FS-KB-10 | Prueba de *prompt injection* | **Solo pruebas** | LAB 5 |

El FS-KB-11 no se usa en este curso.

## Sobre los resultados esperados

- Los **números de fragmentos** se han calculado aplicando el código abierto del troceador de Dify (28/12/2026) a estos documentos. Si tu cuenta usa otra versión, pueden variar un poco.
- Las **puntuaciones** y la **redacción** dependen del modelo que elijas. Por eso no damos cifras: te decimos qué comprobar.

!!! note "Interfaz en inglés"
    Los pasos usan los nombres en inglés, que son los de la documentación oficial. Para cambiar el idioma, abre el menú de tu avatar, **Preferences** > **Display Language**. Dify se actualiza a menudo: si un botón ha cambiado de sitio, busca el mismo concepto en el [mapa](mapa_de_conceptos.md).
