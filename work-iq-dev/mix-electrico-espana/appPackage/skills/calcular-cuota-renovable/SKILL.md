---
name: calcular-cuota-renovable
description: Calcula con Python la cuota renovable de un mes a partir de una respuesta JSON de la API de Red Eléctrica o de un archivo de datos del taller.
---

# Calcular la cuota renovable

Guarda en un archivo el objeto JSON completo del mes que devuelve la acción `obtener_mix_mensual`. La lista `included` contiene las tecnologías y la serie del total. Conserva los valores numéricos, la clasificación y las fechas con el desfase horario de origen. El script lee esa estructura directamente.

Ejecuta el script desde esta carpeta, pasando la ruta del JSON. El script usa la biblioteca estándar de Python y trabaja con datos locales.

```console
python scripts/calcular_cuota.py mes.json
```

Devuelve el mes, los MWh renovables, los MWh totales y el porcentaje que imprime el script. Identifica los ejemplos ficticios. Para datos reales, cita la consulta de REData con los parámetros enviados por el agente. Si los datos están incompletos o la ejecución falla, explica el motivo que devuelva el script.
