# Lecciones operativas de SAD DOM

El *relato* de cada incidente: qué pasó, cuándo y por qué. **La regla operativa está
en `SKILL.md`; esto es el detalle para no volver a tropezar**, y vive acá porque el job
carga `SKILL.md` completo en cada corrida: cada párrafo de más encarece todas las
corridas siguientes.

### Nadie se entera si el pipeline no corre: el vigía
El pipeline sí avisa cuando deja un borrador (`notificar.py` en cada compuerta de `pipeline.py`).
Pero **ese aviso lo manda el propio pipeline**: si la corrida muere antes de llegar ahí, no hay
quien avise. Así estuvo el sistema **cuatro días sin producir** (09→13 de octubre de 2026) sin un
solo mensaje — el error quedó en el log del planificador y el único síntoma era la ausencia de
artículos, que es justo lo que nadie mira todos los días.

**Los jobs se crean con `--deliver local`**, así que su respuesta final —el reporte de 15 líneas que
pide cada prompt— se guarda en disco y no llega a ningún lado. Por eso:

- **`scripts/vigia.py`** (job `sad-dom-vigia`, L-V 09:00, **sin modelo**): revisa corridas fallidas en
  las últimas 26 h, días sin piezas nuevas, radar vacío y fuentes caídas. Imprime **solo si hay
  problema** y avisa por el webhook. Patrón vigía: sin salida no manda mensaje, así que cuando llega
  un aviso significa algo.
- **`scripts/avisar.py`**: manda un texto libre a #sad-dom. Todo job tiene que cerrar con
  `bin/py scripts/avisar.py --prefijo 'SAD DOM · <job>' "<reporte>"`, o su reporte se pierde.

Un job que falla en silencio es peor que no tener el job: se cree que está trabajando.

### El job dice «ok» y no produjo nada: la corrida que se pierde explorando
El 13-10-2026 una corrida de **37 minutos terminó en `ok` sin escribir una sola línea**. Lo que hizo:
reclamó **tres tareas** a la vez, nunca se decidió por ninguna, se fue a buscar ejemplos en artículos
vivos (volcó un post de 109 KB a JSON, escribió 30 scripts de inspección sueltos en `data/`), y quedó
releyendo el mismo archivo hasta que el **guardián de bucles de Hermes la cortó**:

```
Blocked read_file: this read-only call returned the same result 5 times.
```

El agente entonces **pidió ayuda** y cerró. El job quedó registrado como `ok`, porque la corrida no
falló: terminó. **Es la falla más difícil de ver de todas** — mirar solo las corridas `failed` no la
detecta.

Tres contramedidas, las tres puestas:
- **Una tarea, un reclamo.** Reclamar tres «por si acaso» es no decidir.
- **Prohibido explorar.** El sistema visual está en `prompts/sistema.md` y se lee una vez. No se va a
  buscar ejemplos al blog publicado ni al HTML de artículos vivos, y los temporales van a `tmp/`.
- **El vigía cruza «corrió» contra «dejó algo»:** si el productor corrió después de la última pieza y
  pasaron más de 3 horas, avisa. Sin eso, el silencio vuelve a parecer normal.

La causa de fondo es de tamaño: el prompt pesa **67.000 caracteres** porque el job carga la skill
completa, y la corrida llegó a **~150.000 tokens** con una compresión de contexto en el medio. Un
modelo al que se le reescribe la historia a mitad de camino pierde el hilo y se pone a divagar. **Si
vuelve a pasar, el arreglo es partir la producción en etapas** (investigar / redactar / verificar),
cada una como corrida aparte, en vez de pedirle siete pasos en una sola.

### La portada no puede ser siempre la misma foto
La plantilla de imagen **fijaba el sujeto** —«un empresario o empresaria latinoamericano de mediana
edad, con camisa clara y expresión seria, trabajando en una oficina moderna y luminosa con
escritorio, documentos y una computadora portátil abierta»— así que el tema cambiaba y la escena no:
**todas las portadas del blog salieron siendo la misma foto**. Dana lo vio en «Lo más reciente»:
tres artículos distintos, tres veces el mismo hombre barbudo frente a una laptop. Medido con huella
perceptual, distancias de 0,25 a 0,35 entre todas: no eran idénticas, eran variaciones del mismo
arquetipo, que a la vista es lo mismo.

**El sujeto no se prescribe: se deriva del tema.** Ahora `imagen.py` recibe `--escena` (qué se ve,
leído del artículo) y arma el prompt con tres cosas: la plantilla obligatoria de la owner, las
reglas de estilo (hiperrealista, sin caricaturas, sin texto ni logos) y las **reglas de variedad**
—cinco enfoques posibles: una persona trabajando; dos personas revisando algo juntas; solo las manos
y el objeto; el lugar sin nadie; un detalle del objeto— variando también quién aparece y el lugar.

Además `data/imagenes_usadas.json` guarda las escenas ya publicadas y el prompt las **nombra como
prohibidas**. Un «no te repitas» genérico no alcanza: el modelo necesita saber qué no repetir.

**Sin `--escena` el script avisa** («esta portada puede parecerse a las anteriores») pero no falla:
generar una imagen genérica es mejor que no tener portada.

### El cliente de WordPress no lanza excepciones: hay que mirar el código
`WordPress._req` y `get_post` **nunca levantan excepción**: devuelven una tupla `(codigo, cuerpo)`, y
`_req` ya antepone `/wp-json/wp/v2` a la ruta. Dos formas de romperse en silencio, ambas vividas:

- Envolver la llamada en `try/except` **no protege nada**: el 404 no se levanta, así que el `except`
  nunca corre y el script informa «✓ actualizado» sin haber cambiado un solo campo. Pasó el
  13-10-2026 al cambiar la palabra clave del borrador 231184: el script dijo que había actualizado
  el slug, el título y el cuerpo, y en WordPress no había cambiado nada.
- Pasar la ruta completa (`/wp-json/wp/v2/posts/231184`) la duplica → 404 silencioso. Va `/posts/231184`.

**Regla: comprobar el código, y releer después.** Un `200` en la respuesta no prueba el cambio; la
prueba es volver a leer el campo desde el sitio y compararlo. Todo script que escriba en WordPress
tiene que terminar releyendo.

### El artículo NO cabe en una sola respuesta del modelo
Un borrador pesa entre 25.000 y 38.000 caracteres. Si el productor lo escribe de una sola vez, el
modelo **se corta a la mitad** y la corrida muere sin guardar nada:

```
Job 'sad-dom-producir' failed: The model's reply was cut off before it finished
(it hit its output length limit). Nothing was changed.
```

Pasó el 13-10-2026 y costó cuatro días sin artículos producidos, porque el error se ve recién en el
log del planificador: el job simplemente no deja borrador y nada avisa a Dana.

**Regla: escribir el borrador en tandas.** Primero el esqueleto del JSON con los primeros dos bloques,
y después dos o tres secciones por llamada, verificando que el archivo siga siendo JSON válido después
de cada una. Lo mismo vale para `task_XXX_verificacion.json`, que también pasa los 20.000 caracteres.

### Concurrencia: dos productores pueden escribir el mismo artículo
El planificador **recupera corridas perdidas** (`cron.catch_up_missed: true`), así que un job puede
arrancar a cualquier hora del día, no solo en su horario. Combinado con una corrida manual, eso
produce **dos borradores del mismo tema** en WordPress (vistos: posts 231182 y 231184, misma tarea
`dom-cola1-003`, 9 minutos de diferencia) — que después compiten entre sí en Google: canibalización.

**Regla: reclamar la tarea antes de escribirla.** `scripts/reclamar.py --ver <task_id>` devuelve 0 si
quedó reclamada por este proceso y 1 si ya la tiene otro; el productor debe elegir la siguiente del
plan. El reclamo vive en `data/reclamos/<task_id>.json` y **vence solo a las 6 horas**, para que un
productor que murió a mitad de camino no condele la tarea para siempre. Se libera con `--liberar`.

Marcar la tarea como hecha *después* de publicar no alcanza: entre que dos productores eligen la
misma tarea y el primero publica pasan 10-15 minutos, y en esa ventana el segundo también la elige.

### La palabra clave se elige con datos, no por lo que suena bien
`condonación de cargas sociales` suena más correcto —es el término que usa la TSS— pero en República Dominicana **no tiene volumen de búsqueda**. Lo que la gente escribe es `condonación de deudas TSS`
(10/mes, y 30/mes la variante con año). Escribir 2.500 palabras detrás de una frase que nadie busca
es trabajo perdido, y no se nota hasta meses después.

**Antes de escribir, validar la frase**: Ahrefs (por el MCP, 484 unidades por consulta de términos)
para el volumen, y GSC (`scripts/gsc.py --consulta <texto>`) para ver si el blog ya rankea por algo
parecido. Si Ahrefs no devuelve la frase, la frase no existe para el buscador.

### El peso de la fuente NO es el impacto en el negocio
Una consulta pública de DGII pesa 10/10 como fuente y **no cambia ninguna obligación**: es un
borrador que quizá nunca salga. Una condonación de la TSS pesa 9/10 y es plata que el lector puede
ahorrar con fecha límite. Ordenar por peso ponía las consultas públicas por encima de la condonación
—el peor orden posible—. Ahora la urgencia de la Cola 1 sale de un puntaje de **impacto**: suma si
caduca (`con_plazo`) y si toca el bolsillo (condonación, multas, intereses, salarios, impuestos), y
**resta 4 si es proyecto o consulta** porque todavía no obliga a nadie.

### El radar es diario; el plan tiene que serlo también
El radar corre L-V 07:00 y escribe `data/radar_latest.json`, pero el plan se regeneraba **solo los
lunes**. Medido: de 5 novedades frescas del radar, **0 habían llegado al plan**. Una norma detectada
un martes esperaba una semana, y las que tienen plazo se enfriaban. `sad-dom-plan` ahora es **L-V
07:30**, media hora después del radar: **07:00 radar → 07:30 plan → 08:00 producir**.

### Despliegue en el VPS
`deploy/DEPLOY.md` (guía completa) y `deploy/bootstrap.sh` (idempotente). El pipeline es **Python
stdlib puro**: no hay nada que instalar con `pip`. Solo necesita `curl`, `openssl`, `git` y Hermes.

**Antes de migrar, correr `bin/py scripts/pre_vuelo.py`.** Verifica lo que rompe una migración y no
se nota hasta que falla allá: que ningún script importe algo que haya que instalar con `pip`, que no
queden rutas de Windows clavadas, que el kit de despliegue esté completo y que los **6** jobs estén
definidos. Tiene que terminar en «PAQUETE LISTO PARA MIGRAR».

Trampas que costaron tiempo y que hay que respetar al portar:

- **`bin/py` existe porque `python` y `python3` no son lo mismo en cada sistema.** Linux suele traer
  solo `python3`; Windows solo `python`. Los prompts invocan `bin/py` y no el binario directo.
  **Y no alcanza con `command -v`**: en Windows `python3` existe como alias falso de la Microsoft
  Store —está en el PATH y falla al ejecutarse—, así que hay que **probarlo** (`-c "import sys"`).
- **Nunca `source` del `.env`.** Las Application Passwords de WordPress vienen como 6 grupos de 4
  caracteres **separados por espacios**: `source` intenta ejecutar el segundo grupo como comando y
  el script muere con «command not found». Se lee clave por clave con `sed`.
- **No exportar `SAD_DOM_HOME` desde el shell.** En Windows/MSYS `pwd` devuelve `/c/Users/...` y el
  Python nativo no traduce esa ruta. Cada script resuelve su ruta desde su propio archivo, que es
  más confiable. La variable es solo una anulación manual, y en Linux sí sirve.
- **Los horarios se mueven con la zona del host.** Al migrar hay que fijar la zona
  (`timedatectl set-timezone`) **y revisar cada `Next run`** con `hermes cron list`. Es el error más
  silencioso del despliegue: nada se toca y todo cambia de hora.
- **No dejar los jobs activos en los dos lados.** PC y VPS corriendo el mismo cron producen dos
  borradores del mismo tema. Al migrar, `hermes cron pause <job_id>` en la PC.
- **`MCP_IE_CRI_*` ya no es un requisito.** El `bootstrap.sh` viejo lo exigía por error: el pipeline
  entra por REST y las abilities se ejecutan por REST con la Application Password.

### GSC no podía crear tareas: `continue` antes de la señal (2026-10-22)
En `decidir.py` la señal de GSC se calculaba **después** de `if not razones: continue`. Consecuencia:
GSC solo enriquecía tareas que ya existían por otra señal — **nunca podía originar una**. Mientras
la señal falsa de nomenclatura inflaba la Cola 2, el hueco no se notaba; al corregirla, la Cola 2
quedó en **0 ACTUALIZAR** y ahí salió a la luz.

El comentario del propio script ya describía el diseño correcto («la prioridad de una actualización
sale de las impresiones que se pueden recuperar»), pero el código no lo implementaba. **Lección:**
cuando una señal está documentada como criterio de decisión, verificar que esté *antes* de cualquier
`continue`, no solo que se lea. Corregido: potencial ≥ 80 clics/mes recuperables ⇒ ACTUALIZAR
(ALTA desde 250). Con eso la Cola 2 pasó de 0 a **79 tareas** con evidencia medida.

### `decidir.py` escribía el plan sin atomicidad
Volcaba directo sobre `data/plan_editorial.json`. Dos corridas solapadas (una lenta de ~4 min) o
una edición manual en paralelo pueden dejar el archivo truncado o pisar trabajo reciente. Ahora
escribe a `.tmp`, hace `fsync` y `os.replace`. Si una corrida tarda, **no relanzarla**: esperar el
notify. Un plan de 10 KB en vez de 88 KB es la señal de que la corrida se cortó, no de que no había
tareas.

### La señal `nomenclatura_obsoleta` fabricaba tareas URGENTE falsas (2026-10-22)
`decidir.py` tenía a `IR-1`, `IT-1` e `IR-2` en `PATRONES_NOMBRE` como si fueran nomenclatura
obsoleta, cuando son los formularios **oficiales vigentes** de la DGII. Eso fabricó la tarea
`dom-cola2-005` (y potencialmente otras) acusando de obsoleto lo que está bien, y el texto falso
se coló en `razones` → el aviso de Google Chat repetía la premisa equivocada. **Lección:** los
patrones de «nomenclatura de otro país» solo deben listar nombres EXTRANJEROS (D-101/D-150, ATV,
TRIBU-CR). La lista de formularios DOM válidos está en `qa.py` (`FORMULARIOS_RD`) y en
`regulatory-facts.md`; `decidir.py` debe coincidir con ellas. Corregido en los tres sitios (y la
sección 6 de `SKILL.md` arrastraba la misma basura de CR).

### Cifras «correctas antes, derogadas hoy» no las pilla el determinista
La capa determinista (`hechos.py`) persigue la cifra que **no está en ninguna fuente**. Pero el
artículo vivo de ISR (228000) tenía tasas que SÍ estaban en una fuente —solo que en la versión
vieja del Código Tributario. La Ley 30-26 las cambió y el determinista no podía verlo:
- honorarios a independientes 10%→**15%** (art. 309.b), alquiler a personas físicas 10%→**15%**
  definitivo (art. 309.a), ganancia de capital inmobiliario de PF 27%→**10%** definitivo
  (art. 296-1), recargo por mora 10%→**3%** (art. 252), intereses «art. 305-A»→**306 bis**.
Solo la capa semántica, yendo al PDF de la ley y leyendo el articulado, las destapó. **Lección:**
cuando una tarea es de «actualización normativa», hay que descargar la ley modificadora y releer
el articulado, no solo el texto que ya existe en el corpus.


### El QA aprobaba artículos planos: faltaba el sistema visual
El QA daba VERDE a artículos cuyos "componentes" eran `div` con `border-left` y nada más.
El HTML tenía los `data-ie` correctos y todos los bloques contaban, así que pasaba 26/26 —
pero al leerse en el navegador era un texto corrido con una raya de color al lado, sin la caja
con cabecera navy ni la rejilla de tarjetas que tienen los artículos CRI. **Lección:** un
componente no es su marcador, es su estructura. `qa.py::es_caja_rica()` ahora exige cabecera
con degradado navy **y** `display:grid` dentro de la respuesta rápida, y pide al menos un
bloque de fórmula, pasos o checklist. El HTML exacto de los 11 componentes está en
`references/componentes-visuales.md` — se copia de ahí, no se improvisa.

La paleta es la de DOM (`#0d1f3c`, `#00c9a7`, `#e0f7f4`, `#fffbe6`), **nunca la de CRI**
(`#123047`, `#009F95`, `#A8E62E`, `#00D6BC`): esos cuatro no aparecen en ninguno de los 101
artículos dominicanos de 2026 y delatarían el artículo como copiado de otro país.

### Con 4 columnas el importe se recorta en pantalla, y el HTML está perfecto
El artículo del salario mínimo (229875) salió publicado con `RD$16,993.20` bien escrito en
el HTML, pero en pantalla se leía `RD$16,993.2`: el contenedor tiene `overflow:hidden`, la
columna del blog deja ~115 px útiles por tarjeta en `repeat(4,minmax(0,1fr))` y el importe a
23 px necesita ~166 px. Además las tarjetas de título corto («Microempresa») quedaban más
altas que las de dos líneas. **Lección:** el QA no puede validar solo que el marcador exista;
tiene que validar que el componente **quepa**. `qa.py::rejilla_cabe()` rechaza más de 2
columnas, cifras sin `clamp()` y tarjetas sin `min-width:0`. La plantilla de
`componentes-visuales.md` ya viene en 2×2, y los tres artículos vivos que tenían el patrón
(229875, 228652, 228000) quedaron corregidos. Antes de dar por buena una cifra grande,
calcular: ancho de columna ≈ 115 px por tarjeta; un importe RD$ XX,XXX.XX a 23 px ≈ 166 px.
