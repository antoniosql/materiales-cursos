# materiales-cursos — taller de cursos y seminarios

@C:/repos/brain/_sistema/contenidos.md

Una carpeta autocontenida por curso o seminario. Lo que sé, mis artículos y lo que dicen los
libros está en `brain`: consúltalo con la skill `consultar-brain`.

## Cada curso
- README con agenda y requisitos, que **empieza por el bloque `brain:`** de `contenidos.md`
  (`tipo: curso`). Todo en español.
- `demos/` lo que se ejecuta en clase; `laboratorios/` o `labs/` lo que resuelve el alumnado;
  `datos/` o `materiales/` los datasets. Notebooks ejecutables en local y en Colab.
- Los cursos con `mkdocs.yml` se publican solos (`.github/workflows/webs-cursos.yml`).
- Lo que cambia por centro (IFFE, UCM, USC…) se resuelve dentro del curso, no duplicando la
  carpeta. Plantilla de cada centro según `brand.lock` y `scripts/`.
- Cada edición se etiqueta `<curso>-<curso académico>` (ej.: `intro-python-2025-26`).

## Contenido
- Los laboratorios reutilizan FraSoHome (`frasohome-demos`) y las demos de
  `materiales-sesiones` y `fabric-demos`, referenciadas, sin copiar código.
- Lecturas: mis artículos y, si aplica, el capítulo de *La IA Real*.
- El caso Tiendas 24h de *Introducción a la Analítica de Datos* es el dataset de
  `IntroBigData` y `cursoml`.
- Nada entra en un curso sin haberse contado antes en una charla o un artículo; si falta,
  dilo como hueco.

## Al terminar
- Actualiza el bloque `brain:` del curso.
- Un commit por operación. No hagas push.
