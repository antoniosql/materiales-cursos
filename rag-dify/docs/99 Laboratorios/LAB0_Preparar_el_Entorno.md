# LAB 0 — Preparar el entorno

| | |
|---|---|
| **Objetivo** | Tener una cuenta con modelos funcionando y conocer sus límites |
| **Tiempo** | 20 min |
| **Al terminar tendrás** | Un espacio de trabajo con modelo de razonamiento y de *embeddings*, y los materiales descargados |

## 1) Crear la cuenta

1. Entra en [cloud.dify.ai](https://cloud.dify.ai/signin) y regístrate. Si tienes correo de la universidad, **usa ese**: lo necesitarás en el paso 2.
2. Comprueba que ves el menú principal con **Studio**, **Knowledge** e **Integrations**.

## 2) Pedir el plan educativo (recomendado)

Dify ofrece gratis el plan Professional anual a estudiantes y docentes mayores de edad con un correo de su centro.

1. Abre **Settings** > **Billing** > **Get Education Verified**.
2. Escribe el nombre completo de tu centro, elige tu rol y acepta las condiciones. La respuesta es inmediata.
3. Si la aceptan, pulsa **Use education discount** y completa el proceso con el plan **anual**.

!!! warning "Elige el anual"
    El descuento solo se aplica al plan **Professional anual**. Si seleccionas el mensual, se cobra el precio completo. Antes de confirmar, comprueba que el importe es cero.

Si no la aceptan, sigue con **Sandbox**, el plan gratuito. Los laboratorios están pensados para él.

| Límite | Sandbox | Educativo |
|---|---|---|
| Créditos de IA | 200, **una sola vez** | 200, **una sola vez** |
| Documentos | 50 | 500 |
| Archivos por subida | 1 | 50 |
| Tamaño por archivo | 15 MB | 50 MB |
| Aplicaciones | 5 | 50 |
| Ejecuciones de aplicaciones | 500 al mes | Sin límite mensual |
| Peticiones a bases de conocimiento | 10 por minuto | Más; consulta la página de precios |

*Verificado en la documentación oficial en diciembre de 2026.*

## 3) Configurar los modelos

1. Ve a **Integrations** > **Model Provider**.
2. Instala un proveedor compatible con los créditos de IA. No hace falta clave para empezar.
3. Pulsa **Default Models** y elige:

| Modelo | Para qué | Cuál elegir |
|---|---|---|
| **System Reasoning Model** | Responder y clasificar | Uno pequeño: gasta menos créditos |
| **Embedding Model** | Buscar por significado | Uno que admita español |
| **Rerank Model** | Reordenar resultados | Necesario en el LAB 6; opcional en los demás |

!!! tip "Gasta los créditos con cabeza"
    Cada respuesta de un modelo consume créditos, y los modelos grandes gastan más. **Previsualizar un chunking no genera respuestas**: prueba ahí todo lo que quieras. Si se acaban, puedes añadir tu propia clave de API en la tarjeta del proveedor. En ese caso, pon antes un límite de gasto en la web del proveedor.

## 4) Conocer el freno

En Sandbox, el espacio admite **10 peticiones por minuto** a las bases de conocimiento. Cuentan las subidas de documentos y las pruebas de recuperación. Si ves un error de límite, **espera un minuto completo**: los reintentos también cuentan y alargan el bloqueo.

## 5) Descargar los materiales

Descarga [materiales.zip](https://github.com/antoniosql/materiales-cursos/raw/main/rag-copilot-studio/materiales/materiales.zip) y los ficheros CSV del [índice](00_indice.md#materiales).

## Comprobación

- [ ] Entras en Dify y ves **Knowledge**.
- [ ] Hay un modelo de razonamiento y uno de *embeddings* por defecto.
- [ ] Sabes cuántos créditos te quedan (**Settings** > **Billing**).
- [ ] Tienes los documentos descomprimidos.

**Siguiente**: [LAB 1](LAB1_Chunking.md)
