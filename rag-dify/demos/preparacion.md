# Preparación antes de grabar

## Comprobar con una cuenta nueva

Usa una cuenta **Sandbox recién creada**: es lo que verá el alumnado.

- [ ] ¿Los créditos de IA cubren el modelo de *embeddings*? La documentación no lo aclara.
- [ ] ¿Cubren un modelo de *rerank*? Si no, el LAB 6 necesita una clave o la alternativa con bases clásicas.
- [ ] ¿Cuántos créditos se gastan en los LAB 1 a 6? Anótalo y ponlo en el LAB 0.
- [ ] ¿El correo de la UCM que recibe el alumnado pasa la verificación educativa?
- [ ] ¿Los fragmentos coinciden? 51, 18 y 18 padres (LAB 1); 74 (LAB 2); 6 (FS-KB-02).
- [ ] ¿El campo de solapamiento admite `1`?
- [ ] ¿La vista previa admite `3000` de longitud máxima?
- [ ] ¿La plantilla **Simple Q&A** cuenta las columnas desde 0 o desde 1?
- [ ] ¿**Tidy** detecta la contradicción entre 30 y 45 días?
- [ ] ¿Las bases **Agent** siguen en beta?

## Plan B si se agotan los créditos

Una clave de API del docente, con **límite de gasto**, en un espacio de trabajo propio. Nunca se reparte la clave: se hace la demo y se comparte el resultado.

## Dejar montado

| Para el vídeo | Ya preparado |
|---|---|
| 1 | Las tres bases del LAB 1 procesadas, para no grabar esperas |
| 2 | `FS-Conocimiento` con los ocho documentos, y el umbral sin fijar |
| 3 | `FS-Conocimiento` con el umbral fijado |
| 4 | El Chatflow del vídeo 3 y FS-KB-02 subido sin etiquetar |
| 5 | El Chatflow del vídeo 4 publicado, con conversaciones en **Logs** |
| 6 | Las dos bases agénticas en **Ready** |
| 7 | Nada: se empieza de cero |

## Al grabar

- Interfaz en inglés, zoom del navegador al 125 % y sin avisos ni datos personales a la vista.
- Oculta las claves de API. Si se ve una, revócala.
- En Sandbox, deja un minuto entre bloques de pruebas para no llegar al límite de diez peticiones.
- Un fallo que se arregla en pantalla enseña más que una toma perfecta.
- Ensaya la pregunta conflictiva del vídeo 4: el resultado cambia según el modelo. Busca una redacción que enseñe el problema y no afirmes lo que no se vea.
