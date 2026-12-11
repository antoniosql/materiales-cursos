# Taller de Work IQ · El mix eléctrico de España

¿Qué porcentaje de la electricidad generada en España en mayo de 2024 fue renovable? Este plugin de Microsoft 365 Copilot responde con el porcentaje, los MWh y la fuente. El agente llama directamente a la API pública de Red Eléctrica mediante una acción OpenAPI. La consulta funciona sin clave, registro ni servidor propio. [API REData](https://www.ree.es/es/datos/apidatos)

Puedes usar el ZIP de demostración en tu tenant o reconstruirlo siguiendo los cuatro pasos en una carpeta hermana llamada `mi-mix-electrico`. La práctica local y el empaquetado funcionan sin iniciar sesión. [ZIP de demostración, versión 1.1.0](dist/mix-electrico-espana-1.1.0.zip)

## Prepara tu copia de trabajo

Abre PowerShell 7 **en la carpeta de esta guía**. Necesitas Python 3.10 o posterior, Work IQ Dev Tools y acceso a Internet para consultar datos reales. Python utiliza únicamente su biblioteca estándar. El taller se probó con `wiqd` 1.4.0. [Instalación de Work IQ Dev Tools](https://microsoft.github.io/wiqd/getting-started/installation/)

```powershell
wiqd.cmd --version
py -3 --version

$modelo = (Get-Location).Path
$practica = Join-Path (Split-Path $modelo -Parent) 'mi-mix-electrico'
if (Test-Path $practica) { throw 'Elige un nombre de carpeta de práctica que esté libre.' }
New-Item -ItemType Directory -Path $practica | Out-Null
Set-Location $practica
New-Item -ItemType Directory -Path appPackage, env | Out-Null
Copy-Item "$modelo\m365agents.yml","$modelo\.gitignore" .
Copy-Item "$modelo\env\.env.demo" .\env
$editor = Get-Content .\env\.env.demo | Where-Object { $_ -like 'PUBLISHER_*' }
@('TEAMSFX_ENV=dev','AGENT_SCOPE=shared','TEAMS_APP_ID=') + $editor | Set-Content .\env\.env.dev -Encoding utf8
Copy-Item "$modelo\appPackage\*.png" .\appPackage

$base = Get-Content "$modelo\appPackage\manifest.json" -Raw | ConvertFrom-Json -AsHashtable
foreach ($campo in 'agentSkills','validDomains','copilotAgents') { $base.Remove($campo) }
$base | ConvertTo-Json -Depth 20 | Set-Content .\appPackage\manifest.json -Encoding utf8
```

Tienes un manifiesto con el nombre y los iconos de la aplicación. Todavía no contiene componentes. Esta preparación permite empezar en local incluso si `wiqd plugin create` pide iniciar sesión. Mantén abierta esta terminal para los cuatro pasos.

## 1. Enseña al plugin a interpretar una cuota

Registra la primera skill y sustituye las instrucciones de plantilla por las del ejercicio. Abre el archivo y fíjate en `name`, que coincide con la carpeta, y en `description`, que ayuda a Copilot a elegir cuándo usarla. [Skill interpretar-mix](appPackage/skills/interpretar-mix/SKILL.md)

```powershell
wiqd.cmd plugin add skill --name interpretar-mix
$ficha = 'appPackage\skills\interpretar-mix\SKILL.md'
Copy-Item "$modelo\$ficha" $ficha
Get-Content $ficha
Get-ChildItem .\appPackage -Recurse -Name
wiqd.cmd plugin show
```

El manifiesto registra la carpeta de la skill en `agentSkills`. En el inventario verás **una skill, cero conectores y ningún agente**.

```text
appPackage/
├── manifest.json
├── color.png
├── outline.png
└── skills/
    └── interpretar-mix/
        └── SKILL.md
```

**Pregunta de prueba.** «La eólica pasó del 20 % al 25 % de la generación. ¿Cuánto subió su cuota?». Las instrucciones permiten responder **5 puntos porcentuales**, equivalentes a un aumento relativo del **25 %**. Aún faltan los MWh totales de ambos periodos para comparar cuánta energía se produjo.

## 2. Calcula la cuota renovable con Python

La segunda skill añade un archivo ejecutable en `scripts/`. Lee un desglose mensual, suma los MWh de las tecnologías clasificadas como `Renovable` y divide por la fila `total`. Usar esa fila como denominador evita contar dos veces la generación. [Skill de cálculo](appPackage/skills/calcular-cuota-renovable/SKILL.md) · [Script Python](appPackage/skills/calcular-cuota-renovable/scripts/calcular_cuota.py)

```powershell
wiqd.cmd plugin add skill --name calcular-cuota-renovable
$skill = 'appPackage\skills\calcular-cuota-renovable'
Copy-Item "$modelo\$skill\*" $skill -Recurse
Copy-Item "$modelo\ejemplos" . -Recurse
$calculo = Join-Path $skill 'scripts\calcular_cuota.py'
py -3 $calculo .\ejemplos\mes-didactico.json
```

**Resultado esperado con el ejemplo ficticio.** La eólica aporta 300 MWh y la solar 100 MWh. Sobre un total de 1.000 MWh, el script devuelve `cuota_renovable_pct = 40.0`. Para probar el control de errores, quita una tecnología de una copia del archivo y repite el cálculo. El script te indicará que el desglose ya no suma el total. [Datos del ejercicio](ejemplos/mes-didactico.json)

## 3. Consulta un mes real con OpenAPI

El contrato OpenAPI describe una operación, `obtener_mix_mensual`. Su servidor es `https://apidatos.ree.es`, y admite una consulta GET con las fechas de inicio y fin del mes y `time_trunc=month`. En el manifiesto de la acción, `runtimes` selecciona `OpenApi`, indica acceso anónimo y referencia ese contrato. [Contrato OpenAPI](appPackage/apiSpecificationFile/redata.json) · [Manifiesto de la acción](appPackage/ai-plugin.json)

```powershell
Copy-Item "$modelo\appPackage\apiSpecificationFile" .\appPackage -Recurse
Copy-Item "$modelo\appPackage\ai-plugin.json" .\appPackage
$api = Get-Content .\appPackage\apiSpecificationFile\redata.json -Raw | ConvertFrom-Json -AsHashtable
$manifiesto = Get-Content .\appPackage\manifest.json -Raw | ConvertFrom-Json -AsHashtable
$manifiesto['validDomains'] = @(([uri]$api.servers[0].url).Host)
$manifiesto | ConvertTo-Json -Depth 20 | Set-Content .\appPackage\manifest.json -Encoding utf8
```

Prueba la operación en la misma terminal. Guarda la respuesta original para que el script lea `included`, donde REData devuelve el grupo y los MWh de cada tecnología. El argumento `-OutFile` conserva también las fechas con el desfase horario de origen.

```powershell
$ruta = '/es/datos/generacion/estructura-generacion'
$consulta = "$($api.servers[0].url)${ruta}?start_date=2024-05-01T00%3A00&end_date=2024-05-31T23%3A59&time_trunc=month"
Invoke-WebRequest -Uri $consulta -Headers @{ Accept = 'application/json' } -OutFile .\mayo-2024.json -ErrorAction Stop
py -3 $calculo .\mayo-2024.json
```

**Resultado observado.** REData devolvió 17 series, incluida la del total. Las renovables aportaron **13.334.174,716 MWh** de **20.869.037,839 MWh** generados. Su cuota fue del **63,89 %**. Los datos históricos pueden revisarse. [Consulta de mayo de 2024](https://apidatos.ree.es/es/datos/generacion/estructura-generacion?start_date=2024-05-01T00%3A00&end_date=2024-05-31T23%3A59&time_trunc=month)

## 4. Reúne las dos skills y la acción en un agente

Crea el agente declarativo. Su propiedad `actions` carga `ai-plugin.json` y `agent_skills` reutiliza las dos carpetas del taller. Las instrucciones le indican cómo construir las fechas, pasar el JSON al script y citar la consulta realizada. [Manifiesto del agente](appPackage/declarativeAgent.json) · [Instrucciones](appPackage/instruction.txt)

```powershell
wiqd.cmd plugin add agent --name 'Analista del mix eléctrico'
foreach ($archivo in 'declarativeAgent.json','instruction.txt') {
    Copy-Item "$modelo\appPackage\$archivo" ".\appPackage\$archivo"
}
wiqd.cmd plugin show
wiqd.cmd plugin validate --mode source --env dev
```

**Qué comprobar.** Deben aparecer dos skills y el agente «Analista del mix eléctrico». En la salida JSON de `plugin show`, la acción `redata` aparece en `data.agent.actions`. El contador `connectorCount` muestra cero porque cuenta los conectores independientes del manifiesto principal. La acción REST pertenece al agente. [Acciones de API en Microsoft 365](https://learn.microsoft.com/en-us/plugins/build-api-plugins-existing-api)

**Pregunta para probar en Copilot.** «¿Qué porcentaje de la electricidad generada en España en mayo de 2024 fue renovable? Muéstrame el cálculo y la fuente». Contrasta su respuesta con la del paso 3 y abre el enlace que cite.

## Genera el ZIP y publícalo en el catálogo de tu organización

El perfil `demo` contiene un identificador fijo para que las sucesivas versiones del ZIP actualicen la misma aplicación. El editor ficticio es **Aula del Mix (demo)**. Los enlaces de muestra llevan a la web y la licencia del material docente y al aviso de privacidad de Red Eléctrica como proveedor de datos. Para distribución bajo el nombre de una organización, usa sus propios datos y textos de privacidad y uso. [Perfil de la demo](env/.env.demo) · [Perfil de desarrollo](env/.env.dev)

Para reproducir el archivo distribuible en local, ejecuta desde la raíz de tu copia lo siguiente.

```powershell
New-Item -ItemType Directory -Path .\dist -Force | Out-Null
$zip = Join-Path $PWD 'dist\mix-electrico-espana-1.1.0.zip'
wiqd.cmd plugin package --env demo --output $zip
```

Cuando quieras distribuir esta demo, inicia sesión con una cuenta autorizada en el tenant. La validación de paquete envía el ZIP al servicio de Microsoft. Si pasa, el último comando envía **ese mismo archivo** al catálogo de la organización para aprobación administrativa. [Guía de publicación de Microsoft](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/isv-publisher-guide)

```powershell
wiqd.cmd auth login --interactive
wiqd.cmd plugin validate --mode package --env demo --package-file $zip
if ($LASTEXITCODE -eq 0) { wiqd.cmd plugin publish --package-file $zip }
```

Para que cada alumno pruebe su propia instalación antes de solicitar la publicación, personaliza `env/.env.dev`, inicia sesión y ejecuta `wiqd.cmd plugin provision --env dev`. Abre el enlace de Chat que devuelve el comando y prueba la pregunta del paso 4. Para distribuir esa instalación, empaqueta con `--env dev`, valida el ZIP de ese entorno y envíalo con `wiqd.cmd plugin publish --package-file` seguido de su ruta. [Prueba y aprovisionamiento con Work IQ](https://microsoft.github.io/wiqd/getting-started/build-a-plugin/)
