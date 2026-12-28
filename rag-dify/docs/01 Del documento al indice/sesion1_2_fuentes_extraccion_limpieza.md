# Sesión 1.2 — Fuentes, extracción y limpieza

> **Bloque**: Sesión 1 — *Del documento al índice*  
> **Idea que te llevas**: lo que se indexa no es tu documento, sino el **texto que alguien ha extraído de él**. Si esa extracción sale mal, nada de lo que hagas después lo arregla.

---

## 1) Objetivos

1. Elegir qué fuentes entran en una base de conocimiento y cuáles no.
2. Saber qué se pierde al extraer texto de cada formato.
3. Aplicar una limpieza que ayude y no borre información.
4. Entender qué es una canalización de conocimiento (*knowledge pipeline*).

---

## 2) De dónde sale el conocimiento

| Tipo de fuente | Ejemplos | Cómo se actualiza | Vigila |
|---|---|---|---|
| **Archivos subidos** | DOCX, PDF, Markdown, hojas de cálculo | A mano: se sustituye el archivo | Copias duplicadas con el mismo nombre |
| **Documentos en línea** | Wikis y espacios de notas | Por sincronización | Páginas borrador que nadie revisó |
| **Sitio web** | Centro de ayuda, web pública | Rastreo (*crawling*) | Menús, pies y páginas que no quieres |
| **Unidad en la nube** | Carpetas compartidas | Por sincronización | Permisos que se pierden al copiar |
| **Base externa** | Un buscador que ya existe en la empresa | La gestiona su dueño | Solo la consultas, no la controlas |

### Rastrear una web

Cuatro decisiones delimitan un rastreo: si se siguen las **subpáginas**, hasta qué **profundidad**, qué **rutas** se incluyen o excluyen, y si se extrae **solo el contenido principal**. Sin esa última opción, el menú de la web acaba repetido en cada página del índice.

### Base de conocimiento externa

A veces la empresa ya tiene un buscador con sus documentos. En ese caso no hace falta copiarlos: la aplicación envía la pregunta por una API y recibe fragmentos con su puntuación. Ganas una única fuente de verdad. A cambio, no puedes tocar cómo se cortaron ni cómo se buscan.

---

## 3) Qué fuentes merecen entrar

No indexes una carpeta entera "por si acaso". Para cada documento, comprueba:

- [ ] Tiene **dueño** y alguien lo mantiene.
- [ ] Es la **versión vigente**, o está marcado como lo que es.
- [ ] Responde a preguntas que la gente **hace de verdad**.
- [ ] Todas las personas que usarán el asistente **pueden leerlo**.
- [ ] No contradice a otro documento de la base.

Conviene empezar con pocos documentos representativos y añadir el resto cuando la recuperación funcione. Corregir ocho documentos es fácil; corregir ochocientos, no.

---

## 4) Extracción: de archivo a texto

| Formato | Qué suele salir bien | Qué se puede perder |
|---|---|---|
| **Markdown** | Títulos, listas y tablas, porque ya es texto con estructura | Poco |
| **DOCX** | Párrafos y tablas | La jerarquía de títulos, las cajas de texto |
| **PDF digital** | El texto | El orden en páginas a dos columnas, las tablas, los encabezados repetidos |
| **PDF escaneado** | Nada sin OCR | Todo: es una imagen |
| **Hoja de cálculo** | Filas y columnas simples | Fórmulas, celdas combinadas |
| **Presentación** | El texto de los cuadros | La relación entre los elementos de la diapositiva |

### Imágenes

Hay tres formas de tratarlas, de menos a más:

1. **Ignorarlas** y quedarse con el pie de foto o el texto alternativo.
2. **Adjuntarlas** al fragmento en el que aparecen, para devolverlas con él.
3. **Hacerlas buscables** con un modelo que represente imágenes y texto en el mismo espacio (bloque 1.4).

El consejo más rentable es el más simple: escribe buenos pies de foto y textos alternativos.

### Extractores

El **extractor** es el componente que convierte el archivo en texto. Los hay generales y especializados: con OCR, con detección de la disposición de la página o por tipo de elemento. Si tus documentos son PDF complejos, cambiar de extractor mejora más que cambiar de modelo.

---

## 5) Limpieza: qué quitar y qué no

| Regla | Ayuda porque… | Cuidado con… |
|---|---|---|
| Unificar espacios, saltos de línea y tabuladores | Evita cortes raros y texto vacío | Los saltos dobles suelen separar secciones: no los elimines todos |
| Eliminar URL y correos | Reducen ruido | En un directorio de contactos, **son** la información |
| Quitar encabezados y pies repetidos | No aportan y se repiten en cada página | A veces ahí está la versión |
| Quitar duplicados | Evita que el mismo texto ocupe todos los resultados | Una cláusula repetida a propósito |

!!! example "FraSoHome"
    El manual de tienda (FS-KB-04) incluye `finanzas@frasohome` y canales como `POS-SOPORTE`. Si activas la eliminación de correos en documentos con direcciones completas, el asistente dejará de saber a quién escalar. La limpieza se decide mirando los documentos, no por costumbre.

---

## 6) La canalización de conocimiento

Una canalización ordena estos pasos y permite cambiarlos por separado:

```mermaid
flowchart LR
  D[Fuente] --> X[Extractor] --> T[Troceador] --> K[Base de conocimiento]
  U[Datos que pide al usuario] -.-> X
  U -.-> T
```

| Pieza | Decisión |
|---|---|
| **Fuente** | Una o varias, de tipos distintos |
| **Extractor** | Según el formato |
| **Troceador** (*chunker*) | General, padre-hijo o pregunta-respuesta |
| **Base de conocimiento** | Estructura de fragmento, método de índice y búsqueda |
| **Formulario de entrada** | Qué puede ajustar quien sube el documento, como el tamaño máximo |

Una configuración estándar basta para documentos parecidos entre sí. La canalización compensa cuando tienes formatos muy distintos, un paso intermedio propio (por ejemplo, convertir a Markdown o generar preguntas con un modelo) o varias personas subiendo documentos con el mismo criterio.

---

## 7) Actividad (5 minutos)

Decide si cada documento entra en la base del asistente de FraSoHome y qué harías antes.

1. Política de devoluciones v1.3, vigente.
2. Política de devoluciones v1.2, obsoleta.
3. PDF escaneado de un contrato de transporte de 2019.
4. Exportación de conversaciones de atención al cliente.
5. Hoja con las preguntas frecuentes de tienda.

??? success "Orientación"
    1. Entra. 2. Fuera, o marcada con metadatos si hay un motivo para conservarla. 3. Solo si sigue en vigor, y con OCR revisado. 4. No: no es documentación, son hechos que cambian y contienen datos personales (bloque 2.2). 5. Entra y encaja en formato pregunta-respuesta (bloque 1.3).

---

## 8) Preguntas de verificación

- ¿Por qué dos archivos idénticos a la vista pueden dar índices muy distintos?
- ¿Cuándo prefieres conectar una base externa en lugar de copiar los documentos?
- ¿Qué limpieza quitarías en una base de contactos de soporte?

**Siguiente**: [1.3 Chunking](sesion1_3_chunking.md)
