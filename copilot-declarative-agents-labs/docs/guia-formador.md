# Guía del formador

## Antes de la sesión

Reserve una cuenta y un tenant de formación, compruebe políticas de carga de aplicaciones y prepare la carpeta de documentos. Complete la ingesta y el consentimiento administrativo con antelación: los tiempos de indexación no deben ser el cuello de botella de la clase. Ejecute `npm run check`, `npm run check:northwind` y los pasos de instalación real de cada solución en ese tenant. Mantenga las soluciones en una ventana separada de las copias del alumno.

## Guion propuesto

Los tiempos siguientes son una propuesta de impartición, no las duraciones oficiales de Learn. Reserve pausas aparte; ajuste el ritmo según experiencia y preparación del tenant.

| Bloque | Demo del docente | Trabajo del alumno | Tiempo orientativo |
|---|---|---|---|
| 1 | Recorrer manifiesto, instrucciones, conocimiento y acción | Identificar responsabilidades | 15 min |
| 2 | Crear agente, añadir Products y mostrar iniciadores | Repetir las tres etapas | 45 min |
| 3 | Enseñar requisitos y matriz de evaluación | Resolver el reto de documentos | 35 min |
| 4 | Consultar menú por HTTP y desde Copilot; confirmar pedido | Conectar OpenAPI y plugin | 50 min |
| 5 | Comparar JSON de API y tarjeta | Construir las dos plantillas | 30 min |
| 6 | Contrastar cliente/pedidos con Northwind | Resolver contrato, agente, acción y tarjetas | 60 min |
| 7 | Mostrar ingesta, esquema, ACL y cita | Desplegar y conectar políticas IT | 45 min |
| 8 | Ejecutar dry-run y revisar un externalItem | Completar el reto e investigar indexación | 50 min |

Total propuesto: 5 h 30 min sin pausas. Para una sesión más corta, deje los tres retos como trabajo posterior y complete previamente la parte administrativa de los conectores.

## Preguntas de contraste

- ¿La respuesta está respaldada por una cita o solo parece plausible?
- ¿Por qué las instrucciones no sustituyen a los permisos de acceso?
- ¿Cuándo un `operationId` mal escrito impide que se ejecute una acción?
- ¿Por qué el array de platos usa `$.dishes` y un pedido usa `$`?
- ¿Por qué no se puede calcular un total empresarial con la primera página de Northwind?
- ¿Qué diferencia hay entre conexión creada, esquema registrado, contenido ingerido e indexado?
- ¿Qué tendríamos que cambiar en las ACL para usar políticas internas reales?

## Evaluación común

Pida a cada alumno la carpeta del proyecto sin secretos y una tabla de cinco pruebas: consulta válida, información ausente, consulta fuera de alcance, error de servicio y acceso con permisos insuficientes cuando aplique. En APIs, añada cuerpo de petición, estado HTTP y respuesta. En conocimiento, añada la fuente que justifica cada respuesta. No evalúe solo capturas de una respuesta acertada.

## Plan de contingencia

Si el tenant o la indexación no están disponibles, continúe con manifiestos, contratos, pruebas locales, tarjetas y dry-run; deje constancia de que la prueba de Copilot queda pendiente. Si Northwind no responde, use los fixtures únicamente para explicar estructuras y tarjetas: no los presente como consulta al servicio. Si falta consentimiento administrativo, no intente sortearlo con credenciales personales de otro tenant.
