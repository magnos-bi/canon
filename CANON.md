# CANON — Estándar de arquitectura de frameworks agénticos

> **Versión:** 2.3 · **Estado:** vivo
>
> Documento maestro de **El Canon**: la doctrina transversal que todo framework agéntico
> del ecosistema debe respetar. No es una camisa de fuerza — es un estándar que se hace
> cumplir con auditoría. El **Curador** (agente de solo-lectura) audita los repos contra
> este documento y emite informes; la ejecución la hace cada repo.

## Cómo leer este documento

Cada regla tiene un **ID estable y direccionable** (`CANON-<CAT>-<NNN>`). Al auditar, al
construir o al declarar una desviación, se **cita el ID**. Este fichero está pensado para
ser **inyectado como contexto** cuando se construye un framework nuevo: naces alineado.

### El Canon es GENERAL — la experiencia vive aparte

**Regla de origen:** el `CANON.md` no referencia ninguna experiencia personal, ningún
framework concreto, ninguna ruta ni ningún caso vivido. Solo **principios generales**,
portables, que un agente o una persona sin acceso a nuestras soluciones entienda igual.
Los ejemplos, si hacen falta, son **genéricos**.

La experiencia real (los casos de los que se destilaron estos principios) vive en un
fichero aparte: **`CASUISTICAS.md`**. Allí sí se documenta lo específico. Cada regla del
Canon apunta a su origen con una etiqueta **`Procede de: CAS-xx`** (solo el ID).

**Flujo de destilación:** `CASUISTICAS.md` (experiencia) → *destilación* → `CANON.md`
(principio general). La experiencia propone; el principio general dispone. `CASUISTICAS.md`
**no viaja** con el Canon; `CANON.md` sí.

### Niveles de obligatoriedad (estilo RFC)

- **MUST** — invariante, no negociable. Violarlo es un defecto.
- **SHOULD** — default canónico; admite excepción **declarada y justificada**.
- **MAY** — decisión legítimamente abierta según contexto.

### Categorías

`FORM` Forma/Nomenclatura · `STRUCT` Estructura/Organización · `BEHAV` Comportamiento ·
`CONTR` Contratos/Interfaces · `QUAL` Calidad/Validación · `PROC` Proceso/Decisiones.

### Formato de cada regla

**Condición → Norma.** Una regla es un par *cuándo aplica* → *qué exige*. La inteligencia
está en la condición.

### Etiqueta de fuente (enmienda de método, v2.0)

Toda regla declara de dónde sale su autoridad con una línea **`Fuente:`**:

- **`oficial`** — respaldada por la documentación del host (se cita la página de
  code.claude.com/docs). Cambia cuando la doc cambia (PROC-003).
- **`propia`** — doctrina nuestra, destilada de experiencia (`CAS-xx`). Legítima y
  obligatoria dentro del ecosistema, pero **jamás se presenta como práctica de la
  industria**. Puede ser más estricta que la doc; nunca contradecirla.

**Regla del método:** ninguna regla nueva entra al Canon sin leer primero qué dice la doc
oficial sobre su materia. Si la doc no la cubre → `propia`. Si la contradice → no entra.
Origen: auditoría 2026-08-04 (`informes/2026-08-04-canon-vs-doc-oficial.md`), donde se
detectó que v1.x canonizó como estándar convenciones nacidas de ensayo y error.

### Canal de declaración

Un framework que se desvía de una regla `SHOULD`/`MAY` lo declara en
`<repo>/.canon/deviations.md`, citando el ID, el motivo y la evidencia. Sin declaración,
una desviación es **drift silencioso** (deuda). Con declaración, es un **candidato a regla
nueva**: el drift declarado y repetido en varios frameworks es la señal más fuerte de que
al Canon le falta una regla o una condición.

**Tres estados al auditar un repo:** conformidad · desviación declarada · drift silencioso.

---

## Reglas

### CANON-STRUCT-001 — El fichero del agente ES la fuente única (autocontenido, se edita directo)
- **Nivel:** MUST · **Categoría:** Estructura
- **Fuente:** oficial — code.claude.com/docs/en/sub-agents.md, plugins-reference.md.
- **Condición:** todo agente de cualquier framework.
- **Norma:** la lógica del agente vive en **un único fichero autocontenido**
  `agents/<nombre>.md` — frontmatter (name, description, model, tools, skills…) + doctrina
  en el cuerpo — y **ese fichero se edita directamente**. **Prohibido** mantener una segunda
  copia de las instrucciones bajo cualquier forma: carpeta "fuente" aparte + carpeta
  "generada", espejo en `.claude/agents/`, o generador que compile una en otra. El host
  documenta edición directa (*"edit `.claude/agents/` directly"*, recarga en caliente) y no
  contempla ningún paso de compilación.
- **La metadata del porqué** (escalada, capa, notas de tier) que no es del runtime **no
  ensucia el frontmatter del agente**: se registra en `decisiones/` (PROC-002).
- **Rationale:** elimina la deriva entre copias **eliminando las copias**. v1.x exigía
  fuente + definición generada por script; la auditoría contra la doc oficial
  (2026-08-04) mostró que ese split creaba justo las dos copias que la regla quería evitar.
- **Verificación (Curador):** la existencia de una carpeta `agentes/` fuente junto a
  `agents/`, o de un generador de definiciones en uso, es drift. Un `.claude/agents/` de
  proyecto con nombres homónimos a los del plugin es drift grave: **tapa en silencio** al
  agente del plugin (doc oficial: *"project .claude/agents/ definitions override
  same-named plugin agents"*).
- **Procede de:** CAS-04; enmendada por auditoría 2026-08-04.

### CANON-STRUCT-002 — DEROGADA (v2.0)
- Regulaba el formato del fichero generado (inline vs puntero) del split fuente→generado de
  STRUCT-001 v1.x. Al eliminarse el paso de generación, la regla **queda sin objeto**. El ID
  se conserva por trazabilidad; no se reutiliza.
- **Procede de:** CAS-04 · Derogada por auditoría 2026-08-04.

### CANON-STRUCT-003 — Motor y caso son repositorios distintos
- **Nivel:** MUST · **Categoría:** Estructura
- **Fuente:** propia — CAS-02/03/21/23 (la doc del host no legisla la relación motor/caso).
- **Condición:** siempre.
- **Norma:** el código de un framework (**motor**) y los datos/entregables de una ejecución
  concreta (**caso**) viven en **repos separados**. Un caso **referencia** la versión del
  motor con la que se construyó; **no embebe** una copia del motor. Los casos cerrados se
  archivan en su propio repo, separados del motor.
- **Mecanismo de referencia:** todo caso lleva un manifiesto **`.canon/caso.md`** que
  declara: qué es, **qué motor lo generó** (plugin@versión, o `pre-canon` si nació antes
  del estándar), su estado (`activo` / `cerrado` / `entregado`) y la fecha. Un caso sin
  manifiesto es inclasificable para el Curador.
- **Nomenclatura del caso:** la carpeta del caso se llama **`{motor}.{id-caso}`** — el
  nombre COMPLETO del motor (nunca abreviado, misma regla que FORM-002), un **punto** como
  frontera (el motor ya lleva guiones; el punto espeja el namespace de plugins
  `motor:comando`), y el identificador del caso (código de proyecto o kebab descriptivo).
  Ej.: un caso `S103` del motor `cognos-pbi` vive en `cognos-pbi.S103`. Un caso **sin
  motor** (artefacto manual) conserva su nombre descriptivo sin prefijo — no se finge
  autoría; su manifiesto declara la relación con el caso al que sirve.
- **Ubicación:** todos los casos viven agrupados bajo **`casos/`** en la raíz del
  ecosistema (a escala — decenas de casos por motor — el plano de la raíz no aguanta;
  dentro de `casos/` el orden alfabético agrupa por motor gracias al prefijo, y el nombre
  sigue siendo autoportante si el caso se copia o archiva fuera).
- **Rationale:** la copia embebida del motor dentro de cada caso es una fuente de drift
  físico — cada caso diverge sin decisión consciente.
- **Verificación (Curador):** no basta con detectar las copias — hay que buscar la
  **instrucción que las ordena** (un paso del orquestador, un procedimiento documentado).
  Los síntomas se repiten mientras la causa siga escrita. Y el empaquetado/instalación son
  el mejor test: cobran de golpe la deuda de mezclar motor con entorno.
- **Procede de:** CAS-02, CAS-03, CAS-21, CAS-23.

### CANON-STRUCT-004 — Anatomía canónica de un framework
- **Nivel:** MUST (elementos base) · **Categoría:** Estructura
- **Fuente:** mixta — las carpetas de componentes (`agents/`, `skills/`, `commands/`,
  `hooks/`) son las oficiales del host; las propias (`contratos/`, `normas/`, `decisiones/`,
  `rutinas/`, `scripts/`) son convención nuestra, permitida por el host (CAS-07).
- **Condición:** todo repo que sea un **motor** (framework).
- **Norma:** todo framework tiene una estructura mínima definida; abres cualquiera y sabes
  dónde está cada cosa. Elementos y su rol:

  | Elemento | Rol | Nivel |
  |---|---|---|
  | Punto de entrada del **AGENTE** | Enruta + reglas transversales + "lee X antes de actuar". **En un plugin** (STRUCT-006) son `commands/` y `skills/<n>/SKILL.md`; **en un repo suelto**, `CLAUDE.md` (que se auto-carga como contexto de proyecto). | **MUST** |
  | `agents/` | **Los agentes**: un fichero autocontenido por agente (frontmatter + doctrina), editado directo — es la carpeta nativa del host (STRUCT-001/010). | **MUST** |
  | `rutinas/` | Fuente de las **rutinas** deterministas (código sin modelo; el orquestador las lanza por Bash — STRUCT-010). Convención propia; el host permite carpetas extra. | MUST si hay pasos deterministas |
  | `.canon/deviations.md` | Canal de declaración de desviaciones. | **MUST** |
  | `contratos/*.schema.json` | Frontera entre etapas (CONTR-001). | MUST si pipeline multi-etapa |
  | `normas/patrones.md` | Patrones con verificador; memoria de incidentes del framework (QUAL-002). | SHOULD |
  | `decisiones/ADR-*` | Registro de decisiones (PROC-002). | SHOULD |
  | `scripts/` | Herramienta determinista: validadores, extractores, mediciones (QUAL-001). | SHOULD (MUST si hay algo calculable) |
  | Manifiesto de orden | Orden del pipeline; saca el ordinal de la identidad (FORM-001). | SHOULD |
  | `README.md` | Orientación para el **HUMANO**. | SHOULD |
  | `SKILL.md` / `plugin.json` | Entrada de **invocación/empaquetado** (skill o plugin). | MAY (según empaquetado) |

- **Regla de roles del punto de entrada:** cada fichero tiene **su público** y no compiten —
  **agente** (`commands/` + `skills/` en plugin; `CLAUDE.md` en repo suelto), **humano**
  (`README.md`) e **invocación/empaquetado** (`plugin.json`).
- **Carpetas propias (contratos/, normas/, decisiones/, scripts/, rutinas/):** la doc oficial
  ni las manda ni las prohíbe — su layout de ejemplo incluye `scripts/`, `LICENSE` y
  `CHANGELOG.md`, y las skills admiten ficheros de apoyo. Son **convención propia declarada**:
  equipaje inerte del plugin, accesible en runtime por `${CLAUDE_PLUGIN_ROOT}`.
- **⚠️ Sombra de agentes:** un `.claude/agents/` en el proyecto (o usuario) con nombres
  homónimos **tapa en silencio** a los agentes del plugin (doc oficial). Tras migrar a plugin,
  esas copias se **purgan** (*"remove the original files to avoid duplicates"*). El Curador
  las caza como drift grave.
- **⚠️ Aviso de plataforma:** un `CLAUDE.md` en la **raíz de un plugin NO se auto-carga**
  como contexto — el validador oficial lo advierte. En un plugin, el contexto se envía por
  `skills/<nombre>/SKILL.md`, o se referencia explícitamente desde el `command`
  (`${CLAUDE_PLUGIN_ROOT}/...`). Mantener un `CLAUDE.md` de raíz como *documento
  referenciado* es válido; darlo por auto-cargado, no.
- **Rationale:** si el punto de entrada diverge, un framework nuevo no sabe qué esperar; la
  anatomía canónica es lo que hace al Canon inyectable y auditable.
- **Procede de:** CAS-07.

### CANON-STRUCT-005 — El conocimiento se sirve por tamaño: embeber lo terse, referenciar lo medio, RAG solo lo enorme
- **Nivel:** MUST (no volcar ni copiar) · SHOULD (elección de mecanismo) · **Categoría:** Estructura
- **Fuente:** oficial (mecanismos 1–2: skills.md, memory.md) · propia (mecanismo 3, RAG: CAS-08/25/33).
- **Condición:** todo conocimiento que un agente debe consultar (reglas, corpus, catálogos).
- **Norma base (MUST):** un corpus no se vuelca en el prompt ni se copia en cada framework.
- **Escalera de mecanismos (SHOULD, en este orden — el oficial primero):**
  1. **Terse y pequeño** (decenas de reglas de una línea) → se **embebe/precarga** (campo
     `skills:`; ver corolario).
  2. **Medio** (documentos de referencia, guías) → **ficheros de apoyo junto al `SKILL.md`**,
     referenciados desde él y cargados **solo cuando hacen falta** (*progressive disclosure*,
     el mecanismo nativo del host: *"Move detailed reference material to separate files"*;
     `SKILL.md` < 500 líneas). En repo suelto, además: `.claude/rules/` con `paths:` (reglas
     que se activan por fichero tocado).
  3. **Enorme y multi-consumidor** (miles de reglas, búsqueda por significado imprescindible)
     → **RAG compartido**. El RAG **no es mandato del host** (su doc no lo prescribe): es
     **decisión propia declarada**, justificada solo cuando la búsqueda semántica aporta de
     verdad sobre el grep/referencia. Cuando se opta por él, se organiza así:
     a. **Fuente de verdad versionable** — ficheros de reglas (`*.jsonl`), esquema magro, una
        regla por línea. Es lo ÚNICO que se versiona.
     b. **Índice vectorial regenerable** — una base vectorial embebida (p.ej. ChromaDB)
        poblada desde la fuente de forma idempotente; **gitignored** (se regenera desde la
        fuente, nunca al revés).
     c. **Acceso por MCP** — un servidor expone una búsqueda semántica; los agentes consultan
        **en el momento**, no cargan el corpus.
     d. **Embedder por dominio**; una colección por dominio.
- **Copyright:** si el conocimiento deriva de fuentes protegidas, se **parafrasea** (no
  literal), los originales nunca se versionan y el repo es privado.
- **Rationale:** inyectar un corpus grande es inviable y copiarlo produce deriva.
- **Verificación (Curador):** la copia se evalúa **a nivel de contenido, no de fichero** —
  un fichero local cuenta como copia si sus reglas ya viven dentro de alguna colección de
  la fuente central, aunque no exista un fichero homónimo allí.
- **Corolario (preload de skills):** el mismo principio gobierna **precargar** conocimiento
  en un agente por el campo `skills:` (inyecta el contenido **completo** del skill en cada
  invocación). Solo se **embebe** conocimiento **terse y pequeño** (reglas de una línea, sin
  `---` internos); lo **extenso** se **referencia** (grep a un fichero) o se consulta por
  **RAG**. Embeber un corpus grande infla el contexto en cada corrida y, si tiene `---`,
  **rompe el frontmatter del skill** → metadata vacía en silencio (la falla que caza QUAL-004).
- **Procede de:** CAS-08, CAS-25, CAS-33.

### CANON-STRUCT-006 — Todo framework es un plugin de Claude Code
- **Nivel:** MUST (de casa) · **Categoría:** Estructura
- **Fuente:** oficial como recomendación (*"Use plugins when: You want to share functionality
  with your team"*, plugins.md); el MUST es decisión propia — el host considera igual de
  válido `.claude/` suelto para proyecto único.
- **Condición:** todo framework (motor).
- **Norma:** la forma canónica de empaquetado es un **plugin de Claude Code**
  (`.claude-plugin/plugin.json` + `agents/` · `commands/` · `skills/` · `hooks/` ·
  `.mcp.json`), distribuible por un marketplace.
- **Lo que el plugin resuelve de forma nativa** (por eso simplifica reglas previas):
  - **Namespace** → provee el prefijo de FORM-002/FORM-003 (`{fm}:{agente}`) y resuelve la
    colisión entre fm que interactúan **sin prefijos manuales ni abreviaturas**.
  - **`agents/*.md` son nativos** → el fichero que editas ES el que carga Claude Code
    (STRUCT-001 v2.0); no existe paso de generación.
  - **`${CLAUDE_PLUGIN_ROOT}`** → scripts y hooks referencian ficheros propios **sin rutas
    absolutas** (elimina la fragilidad que STRUCT-002 condena).
  - Instalable, versionado y distribuible.
- **Compatibilidad con STRUCT-004:** la anatomía interna (`contratos/`, `normas/patrones.md`,
  `decisiones/`, `scripts/`, `.canon/deviations.md`) se mantiene dentro del plugin; solo
  cambian el **punto de entrada** (`plugin.json` + `commands/` en vez de `CLAUDE.md` suelto)
  y la capa de agentes (`agents/` nativo en vez de fuente + `.claude/agents/` generado).
- **Alcance:** el plugin empaqueta la **lógica**; el **entorno** (Docker, BDs, servicios)
  queda fuera y se documenta aparte.
- **Puerta principal = skill (SHOULD, matiz corregido v2.0):** un framework-plugin **expone
  una skill** (`skills/<acción>/SKILL.md`, `description` de disparo por lenguaje natural)
  como puerta primaria. Matiz oficial: **commands y skills son hoy el mismo mecanismo**
  (*"Custom commands have been merged into skills"*) — `commands/` sigue soportado pero para
  lo nuevo se usa `skills/`; la puerta **solo-humano** no es una carpeta aparte, es un skill
  con `disable-model-invocation: true`; ante colisión de nombre, gana el skill.
- **Versionado del plugin (trampa documentada):** con `"version"` fija en `plugin.json`,
  nadie recibe updates hasta subirla a mano. Para plugins internos en iteración, la doc
  recomienda **dejar `version` sin declarar** (cada commit cuenta como versión). Nunca
  declarar versión en plugin.json Y en la entrada del marketplace (la primera gana en
  silencio).
- **Aviso de plataforma (campos ignorados en plugin):** un subagente **empaquetado en un
  plugin IGNORA en silencio** los campos de frontmatter `hooks`, `mcpServers` y
  `permissionMode` (doc oficial del host). Ponerlos ahí no da error pero no hace nada. Los
  hooks del framework van en `hooks/hooks.json` (nivel plugin, formato JSON); los tools MCP
  que un agente necesita van dentro de su campo **`tools:`** (p.ej. `mcp__reglas-bi__buscar_reglas`),
  no en `mcpServers`. El **campo `skills:` SÍ** funciona en plugins.
- **Verificación (Curador):** un agente de plugin con `hooks:`/`mcpServers:`/`permissionMode:`
  en el frontmatter es drift silencioso (se ignora).
- **Procede de:** CAS-13, CAS-26, CAS-34.

### CANON-STRUCT-007 — Recurso transversal = fuente única: se consume, no se copia
- **Nivel:** MUST · **Categoría:** Estructura
- **Fuente:** propia el principio DRY (CAS-12/19/22/24); oficiales los mecanismos de consumo
  (dependencies, symlinks en marketplace, MCP — ver abajo).
- **Condición:** todo recurso que más de un framework necesita — normas de plataforma,
  herramientas (generadores, validadores, telemetría), conocimiento, agentes transversales.
- **Norma:** un recurso transversal tiene **una sola fuente** en la capa compartida del
  ecosistema, y los frameworks lo **consumen** (por referencia, instalación de plugin o
  MCP) — **nunca por copia manual**. Una copia manual no es un atajo: es una rama sin
  mantenimiento que va a derivar en silencio.
- **Casos particulares ya legislados:** la lógica de agentes (STRUCT-001), el conocimiento
  extenso (STRUCT-005) y los candados de runtime por plugin instalado global.
- **⚠️ Mecanismos de consumo válidos (corregido v2.0):** un plugin **instalado no puede
  referenciar fuera de su directorio** — la instalación lo copia a una caché y toda ruta
  `../` (la vieja "ruta hermana" a `core/`) **muere** (doc oficial: *"Installed plugins
  cannot reference files outside their directory"*). Los mecanismos sancionados son:
  **`dependencies`** entre plugins (campo oficial con semver), **symlinks dentro del mismo
  marketplace** (se dereferencian al copiar) y **MCP**. La ruta hermana solo vale en
  desarrollo local con `--plugin-dir`.
- **Recurso servido por MCP:** su servidor se **declara en el `.mcp.json` del plugin que lo
  provee** (la capa compartida), no en la configuración de usuario a mano. Instalar el plugin
  = tener el recurso, en cualquier máquina; el lanzador resuelve la ubicación real (variable
  de entorno con *fallback*). Aplicado al RAG `reglas-bi` en `core/` (2026-08-02).
- **Rationale:** el mismo defecto apareció **cuatro veces por caminos independientes** —
  telemetría triplicada, generador duplicado (con el mismo bug en ambas copias), candado de
  validación presente en un solo framework, y normas de plataforma copiadas a mano que
  derivaron hasta causar la ausencia de un protocolo entero. Cuatro síntomas, una causa.
- **Verificación (Curador):** buscar copias manuales de normas/herramientas/conocimiento
  entre frameworks (ficheros marcados "NO editar aquí", contenidos casi-idénticos, versiones
  cortadas de un original).
- **Procede de:** CAS-12, CAS-19, CAS-22, CAS-24.

### CANON-STRUCT-008 — Capacidad compartida entre frameworks → motor compartido + adaptadores + contrato como IR
- **Nivel:** SHOULD · **Categoría:** Estructura
- **Fuente:** propia — CAS-17 (patrón compilador clásico; sin cobertura en la doc del host).
- **Condición de disparo (estricta):** dos o más frameworks convergen en el mismo back-end
  **demostrado** — mismos roles de agente haciendo el mismo trabajo sobre el mismo tipo de
  artefacto (evidencia en tabla comparativa, no intuición).
- **Norma:** la capacidad común se factoriza como **un motor compartido**; cada fuente de
  entrada se convierte en un **adaptador** (front-end) que produce el **contrato común**
  (la representación intermedia). Patrón compilador: adaptadores → contrato/IR → motor.
- **Prohibición explícita (anti sobre-ingeniería):** NO se abstrae por anticipado. Primero
  se alinean los frameworks al Canon (que hace visible y demostrable qué es idéntico);
  solo entonces se extrae lo probado idéntico. Un "motor universal" especulativo es deuda,
  no arquitectura.
- **Rationale:** dos frameworks del ecosistema convergen en "construir modelo semántico +
  informe desde una especificación": la mitad de sus agentes ya se llaman igual y hacen lo
  mismo. La palanca es el contrato: si las fuentes producen el mismo esquema, el back-end
  se comparte gratis.
- **Procede de:** CAS-17.

### CANON-STRUCT-009 — Cero rutas absolutas en artefactos vivos
- **Nivel:** MUST · **Categoría:** Estructura
- **Fuente:** oficial (*"All paths must be relative to the plugin root"*; troubleshooting:
  *"Path errors — Absolute paths used"* — plugins-reference.md) + CAS-23/28.
- **Condición:** todo artefacto que un sistema **ejecuta o carga** — hooks, definiciones de
  agente, comandos, scripts, configuración, manifiestos.
- **Norma:** una ruta a otro punto del ecosistema se expresa **relativa o derivada**, nunca
  absoluta hardcodeada. Mecanismos según el consumidor: `${CLAUDE_PLUGIN_ROOT}` (dentro de un
  plugin), `$CLAUDE_PROJECT_DIR` (relativa al proyecto), derivar de `__file__`/de la
  ubicación del propio fichero (scripts), o el payload del evento (hooks). Una variable de
  entorno con *fallback* cubre el recurso que vive fuera del árbol.
- **Estado mutable (añadido v2.0, oficial):** un plugin **no escribe estado bajo su propia
  raíz** — `${CLAUDE_PLUGIN_ROOT}` cambia con cada update (*"don't write state there"*). Los
  caches, índices y venvs van en **`${CLAUDE_PLUGIN_DATA}`**, el directorio persistente por
  plugin que sobrevive a las actualizaciones.
- **Rationale:** una ruta absoluta es **deuda latente que no molesta hasta que algo se
  mueve** — y las operaciones estructurales (renombrar, mover, empaquetar, instalar) la
  cobran de golpe. Peor: una ruta muerta **en un hook** desactiva el candado **en silencio**
  (el enforcement desaparece sin error). Este defecto se repitió en media docena de sitios
  durante un solo rename.
- **Verificación (Curador):** grep de rutas absolutas (`C:\`, `/home/`, `/c/Users`…) en
  hooks, `.claude/agents`, comandos y configuración vivos; una que no resuelva es drift.
- **Procede de:** CAS-23, CAS-28.

### CANON-STRUCT-010 — Agente y rutina: el juicio lleva modelo, el determinismo es código
- **Nivel:** MUST · **Categoría:** Estructura
- **Condición:** todo paso del workflow de un framework.
- **Norma:** un paso lo ejecuta **un agente** o **una rutina**, y son **especies distintas**
  que no se confunden bajo el mismo techo:
  - **Agente** — aporta **juicio**. SIEMPRE lleva modelo (`model: haiku|sonnet|opus|fable`).
    El orquestador lo invoca con `Agent()`. Un "agente sin modelo" es una contradicción: si
    no razona, no es agente.
  - **Rutina** — aporta **determinismo**. Es **código** (`model: none`, `tipo: rutina`), sin
    juicio; el orquestador la lanza por **Bash** (batch). Su **radio de daño vive en el Bash
    del orquestador** que la ejecuta (BEHAV-003), no en ella — la rutina no tiene `tools`
    propios, no es un actor.
  - **Rutina con respaldo agéntico** — puede declarar `fallback: <tier>`: corre como código y
    **solo si el determinismo falla** escala a un agente. Es la forma operativa de
    "determinismo primero" (QUAL-001).
- **Fuente:** propia (CAS-31), alineada con doctrina oficial (*"The bundled script does the
  work while Claude handles orchestration"*; hooks = control determinista). El host resuelve
  lo mismo con scripts dentro de skills + hooks; la carpeta `rutinas/` y el vocabulario son
  convención nuestra declarada.
- **Anatomía:** los agentes viven en `agents/`, las rutinas en `rutinas/` (STRUCT-004). La
  marca `tipo: rutina` la hace explícita por declaración, no por deducir `model: none` de
  casualidad.
- **Nombre (FORM-001/002):** la rutina se nombra **igual que el agente** —
  `{fm}-{acción}[-{objeto}]`, stem = verbo de acción— pero **no puede vestir un rol de juicio
  que no ejerce**. `auditor`, `diagnosticador`, `verificador`, `mapeador`, `arquitecto` son
  roles de juicio → agentes. Una rutina lleva verbos de recolección o transformación mecánica
  (`extraer`, `contar`, `capturar`, `inventariar`, `parsear`, `recolectar`): un `auditor` sin
  modelo no audita, **recolecta**, y se nombra por lo que hace (`recolector-config`), no por
  el juicio que no tiene.
- **La especie NO va en el nombre:** un prefijo `agn-`/`rut-` repetiría el error del ordinal
  (metadato en la identidad, FORM-001) y es frágil —una rutina con respaldo puede volverse
  agente—. La especie vive en la **carpeta** y en el campo **`tipo: agente|rutina`** del
  frontmatter, que es donde una máquina la lee; el nombre solo dice la **función**. Notación
  húngara descartada por la misma razón que la descarta el software moderno: el tipo ya lo da
  el contexto, y el prefijo se pudre cuando el tipo cambia.
- **Rationale:** meter código determinista en el roster de agentes **miente sobre cuánto
  razona de verdad el sistema**, infla el coste percibido y esconde dónde está el juicio real.
  Separar las especies hace **auditable la frontera juicio/determinismo** — el eje sobre el
  que gira todo el Canon (QUAL-001).
- **Verificación (Curador):** una ficha en `agents/` con `model: none` es drift (es una
  rutina mal ubicada); una ficha con stem de rol-de-juicio y `model: none` es doble drift
  (nombre que miente + especie equivocada).
- **Procede de:** CAS-31.

### CANON-FORM-001 — La identidad del agente es su función, no su posición
- **Nivel:** MUST · **Categoría:** Forma
- **Fuente:** propia — CAS-05 (la doc solo fija formato — kebab, sin `:` — no semántica;
  sus ejemplos, `code-reviewer`/`debugger`, son consistentes con esta regla).
- **Condición:** todo agente.
- **Norma:** el **nombre** del agente identifica su **función**, no su posición en el
  pipeline. El ordinal de secuencia **no forma parte de la identidad**. El orden es
  metadato: va en el front-matter (`orden:`) o en el manifiesto/orquestador.
- **Rationale:** meter la posición en la identidad es frágil (insertar un paso obliga a
  recablear números) y hace que la misma función tenga números distintos entre frameworks,
  rompiendo la consistencia transversal.
- **MAY (ergonomía):** se permite un prefijo numérico **cosmético de banda de fase** (`0x`
  extracción, `1x` modelo, `2x` construcción, `3x` verificación), igual en todos los
  frameworks — nunca un contador global.
- **Procede de:** CAS-05.

### CANON-FORM-002 — Vocabulario canónico de roles compartido entre frameworks
- **Nivel:** MUST · **Categoría:** Forma
- **Fuente:** propia — CAS-05/06/13/27/30/32 (sin cobertura oficial).
- **Condición:** todo agente cuya función tenga un rol canónico definido (Apéndice A).
- **Norma:** la misma función se nombra **igual en todos los frameworks**, con el patrón
  **`{prefijo-proyecto}-{funcion-canonica}`** (kebab-case en la definición generada, mismo
  stem en la fuente). El nombre describe la **función**, nunca el modelo ni el "cómo" (que
  envejecen mal). Cuando un fleet tiene varios agentes del mismo rol, se desambigua con un
  sufijo (`verificador-semantico`), pero el **stem canónico** se mantiene. Si el framework
  se empaqueta como plugin, **el namespace del plugin ya provee el prefijo** de forma nativa.
- **Rationale:** un `extractor` debe llamarse `extractor` en todos los fm; así se razona
  sobre roles, no sobre nombres accidentales.
- **Corolario (mecanismo ≠ agente):** una variación en el **mecanismo** con que un rol
  entrega su función —construir el modelo por conexión viva o escribiéndolo en disco,
  extraer de una fuente u otra, entregar a un destino existente o crearlo desde cero— es un
  **modo** del agente existente (un parámetro de su tarea), **no un agente nuevo**. Un
  `constructor-en-disco` nombraría el "cómo" (que envejece) y multiplicaría agentes que
  hacen lo mismo. Un agente nuevo se justifica **solo por una función nueva**. La
  herramienta que ese modo necesita (p.ej. un scaffolder que emite el artefacto desde el
  contrato) es un **recurso**, no un agente: si sirve a más de un framework, va a la capa
  compartida (STRUCT-007) y, si es la misma capacidad de construcción, al motor compartido
  (STRUCT-008).
- **Condición de escisión (cuándo dos objetos próximos son dos agentes):** dos agentes del
  mismo rol se **escinden** si difieren en al menos uno de estos tres ejes; se **unifican**
  en uno solo (con parámetro) si coinciden en los tres:
  1. **Radio de daño** — distintos `tools` (BEHAV-003). Unificar dos que necesitan
     herramientas distintas **ensancharía el radio** del que menos necesita — prohibido.
  2. **Tipo de artefacto** que producen (p.ej. uno emite pipelines, otro notebooks).
  3. **Candados** que aplican (patrones/validadores disjuntos).
  El **discriminador ya es MUST**: si respetar BEHAV-003 obliga a `tools` distintos, ya hay
  dos agentes. El **calificador del nombre** (`constructor-{qué}`) nombra el eje que los
  distingue — artefacto, capa/fase, tecnología o fuente, el que sea saliente — no está atado
  a "artefacto" (los ejemplos `constructor-tablas`/`-py` son casos, no la definición).
- **El tier NO es un eje de escisión (el juicio requerido es un parámetro, no una identidad).**
  Dos agentes que coinciden en los tres ejes pero difieren en la **dureza de la tarea** (uno
  mecánico → `haiku`, otro con juicio → `sonnet`) **se fusionan igual**. El tier no se
  hornea en la identidad: lo elige el **orquestador al invocar** (guiado por el clasificador),
  o lo resuelve la **escalera de escalada** (BEHAV-002). Partir un agente para abaratar un tier
  mete el "cómo/cuánto cuesta" en el nombre — la fragilidad que FORM-001/002 prohíben. Ejemplo:
  `constructor-tablas-simples` (haiku) + `constructor-tablas-complejas` (sonnet) → un único
  `constructor-tablas` invocado al tier que toque por tabla.
- **Procede de:** CAS-05, CAS-06, CAS-13, CAS-27, CAS-30, CAS-32.

### CANON-FORM-003 — Nomenclatura del framework
- **Nivel:** MUST · **Categoría:** Forma
- **Fuente:** mixta — el kebab-case es requisito duro del sync con el marketplace de
  claude.ai (plugin-marketplaces.md); el resto es propia (CAS-18).
- **Condición:** todo framework (motor).
- **Norma:** el nombre del framework/repo es **kebab-case y descriptivo de su dominio o
  capacidad** (no del "cómo" ni de una tecnología efímera). Un mismo framework tiene **un
  solo nombre canónico**. De ese nombre **deriva el prefijo de sus agentes** (FORM-002): el
  prefijo es el nombre del framework (o su forma corta estable).
- **Rationale:** nombres inconsistentes (PascalCase, variantes del mismo fm, mezcla de
  estilos) rompen la navegación y la derivación del prefijo; el nombre es la identidad
  estable del motor.
- **Procede de:** CAS-18.

### CANON-BEHAV-001 — Modo Sonda: bisección por reconstrucción cuando el error persiste y los gates están en verde
- **Nivel:** MUST · **Categoría:** Comportamiento
- **Fuente:** propia — CAS-01 (lo más cercano en la doc: *"After two failed corrections,
  `/clear` and write a better initial prompt"* — compatible, otro ámbito).
- **Condición (disparador, regla dura):** al **TERCER intento fallido** de corregir el
  MISMO síntoma — o a la SEGUNDA verificación de salud en ROTO sin ningún validador en rojo.
  En ese punto queda PROHIBIDO seguir reintentando o teorizando.
- **Norma:** en vez de parchear hacia delante, se **revierte al último estado válido** y se
  **reconstruye incrementalmente, un solo factor por ciclo**, hasta aislar la causa
  (bisección por reconstrucción, equivalente a `git bisect`). Protocolo:
  1. **Aislar** — quitar piezas por mitades hasta que el estado SANO/ROTO discrimine UNA.
     Trampa: si dos piezas están contaminadas, la "buena conocida" también falla acompañada
     → cada prueba varía UN factor.
  2. **Exonerar el contenido** — sonda mínima que parte de lo trivial y añade una capa por
     escalón (artefacto trivial → +una capa → +otra → hasta el artefacto real completo);
     cada escalón que pasa exonera esa pieza.
  3. **Lo que quede es el culpable** — cuando la sonda es estructuralmente idéntica a lo que
     falla y sí funciona, la diferencia restante ES la causa; el diff final es del **árbol
     COMPLETO**, no solo de la sección "interesante".
  4. **Institucionalizar** — la causa va a un candado/validador + a un patrón documentado.
     Una bisección que no deja candado se repetirá.
- **Controles obligatorios:** re-verificar el estado SANO de control a mitad de bisección
  (descarta degradación del entorno); usar un discriminador para separar clases de fallo.
  Cada intento se registra en telemetría.
- **Rationale:** reintentar en bucle lo mismo esperando otro resultado es el anti-patrón que
  este protocolo elimina; una bisección disciplinada es más barata que teorizar.
- **Procede de:** CAS-01 *(la casuística conserva los parámetros exactos y el caso literal).*

### CANON-BEHAV-002 — Tier de modelo por agente y escalada registrada
- **Nivel:** MUST · **Categoría:** Comportamiento
- **Fuente:** mixta — el routing por coste es oficial (*"Control costs by routing tasks to
  faster, cheaper models like Haiku"*, sub-agents.md); la **escalera de escalada por fallo es
  patrón propio** (la doc solo escala por disponibilidad o por fase, nunca por fallo de
  calidad) — CAS-11.
- **Condición:** todo agente ejecutado por el orquestador.
- **Norma:** cada agente declara su **tier** en el front-matter (`model:`) y el orquestador
  lo respeta. Ante fallo de verificación, la tarea se rehace **un peldaño más arriba**, con
  un máximo de intentos por peldaño acotado; si el tier máximo falla → **PARADA + gate
  humano**. Toda escalada se registra en telemetría.
- **Segundo eje (oficial, MAY):** el campo `effort` del agente permite abaratar sin cambiar
  de modelo (mismo tier, esfuerzo bajo para pasos mecánicos).
- **⚠️ Aviso de plataforma:** la variable `CLAUDE_CODE_SUBAGENT_MODEL` **aplasta el `model:`
  de TODOS los agentes en silencio** (subagentes, teams y workflows). El Curador/doctor debe
  comprobar que no esté definida en los entornos del ecosistema.
- **Rationale:** el tier barato hace lo mecánico sin sacrificar calidad (escala solo cuando
  hace falta), con trazabilidad.
- **Procede de:** CAS-11.

### CANON-BEHAV-003 — Radio de daño: cada agente declara sus `tools` (mínimo privilegio)
- **Nivel:** MUST · **Categoría:** Comportamiento
- **Condición:** todo agente.
- **Fuente:** oficial el principio (*"Limit tool access: grant only necessary permissions
  for security and focus"*, sub-agents.md); la cláusula "sin Bash para no-ejecutores" es
  **endurecimiento propio** (el ejemplo oficial de revisor de solo-lectura sí lleva Bash
  para `git diff`).
- **Norma:** cada agente declara en el front-matter las **herramientas exactas** que su
  función necesita (`tools:`). El que **no ejecuta nada NO lleva `Bash`**; el que construye,
  mide o corre gates lo lleva, y para él la red es el gate, no la puerta.
- **Mecanismos complementarios (oficiales, MAY):** `disallowedTools:` (denylist, se aplica
  antes que `tools:` — más limpio cuando solo se quita escritura o un MCP) y hooks
  `PreToolUse` como candado más fino que la lista de herramientas.
- **Rationale:** los hooks se disparan por HERRAMIENTA. Un agente con `Bash` puede escribir
  por `open().write()` **sin pasar por Write/Edit** — y ningún hook lo ve. Acotar `tools` es
  la **única mitigación real** de esa grieta: quien no puede ejecutar, no puede escaparse de
  los candados. Perder el `tools` (p.ej. un frontmatter que no parsea) es perder esa
  protección en silencio.
- **Procede de:** CAS-22 *(el bug que borraba el `tools`; origen del patrón: odoo-req)*.

### CANON-BEHAV-004 — Los candados se acotan al motor del caso
- **Nivel:** MUST · **Categoría:** Comportamiento
- **Fuente:** propia — CAS-36. Respaldo oficial: los hooks de un plugin se registran para toda la
  sesión (hooks.json del plugin); el host no los limita al framework que se está usando, así que el
  alcance lo tiene que poner el propio hook.
- **Condición:** todo hook (`PreToolUse`/`PostToolUse`…) de un framework que bloquee o modifique.
- **Norma:** un candado actúa **solo sobre el trabajo de su motor**. Antes de aplicar su regla, el
  hook averigua de quién es la ruta: el `.canon/caso.md` más cercano declara el motor
  (STRUCT-003). Función de referencia: `core/scripts/motor_del_caso.py` (`motor_de`); los hooks
  llevan una copia literal marcada «fuente: core/…», porque el plugin instalado no ve `core`.
  - Ruta de **su** motor → regla completa.
  - Ruta de **otro** motor → solo lo que proteja un riesgo real para ese trabajo (p. ej. no pisar
    un `.pbip` abierto en Desktop), nunca la doctrina propia del framework.
  - Ruta **sin caso declarado** → criterio conservador (falla cerrado).
- **Rationale:** la regla de un framework escrita para su contexto (la auditoría no toca el `.pbip`
  del cliente; pbi-stack trabaja con el modelo vivo) se vuelve un bloqueo falso en otro framework
  que hace un trabajo legítimo distinto (cognos-pbi construye el modelo escribiendo TMDL a disco).
  Acotar por tipo de fichero no basta: los `.SemanticModel` son de todos.
- **Procede de:** CAS-36.

### CANON-CONTR-001 — Contratos-como-frontera entre etapas; contrato aprobado = inmutable
- **Nivel:** MUST · **Categoría:** Contratos
- **Fuente:** propia — CAS-15. Respaldo adyacente oficial: los workflows dinámicos tipan la
  salida de cada agente con `schema` (JSON Schema) — el mismo principio, nativo.
- **Condición:** todo traspaso entre etapas/agentes de un pipeline.
- **Norma:** la frontera entre etapas es un **contrato explícito con esquema** (`*.schema.json`);
  un agente trabaja **contra el contrato en disco, no contra su memoria**. Un **contrato
  aprobado se congela** y descongelarlo es **acto humano**.
- **Rationale:** el contrato es el mecanismo anti-olvidos y anti-deriva entre agentes;
  congelarlo evita que un agente aguas abajo reescriba lo pactado.
- **Procede de:** CAS-15.

### CANON-QUAL-001 — Determinismo primero: lo calculable va en script, el LLM pone el juicio
- **Nivel:** MUST · **Categoría:** Calidad
- **Fuente:** oficial (*"Give Claude a check it can run: tests, a build, a screenshot"*;
  *"If you can't verify it, don't ship it"* — best-practices.md) + CAS-14.
- **Condición:** siempre que un resultado sea verificable/medible de forma determinista.
- **Norma:** validadores, extractores y mediciones van en **script**, con delta exacto; el
  LLM aporta **juicio**, no cálculo. **Prohibido iterar a ciegas** contra capturas o salidas
  — cada tipo de error tiene su validador.
- **Rationale:** lo estático no basta, pero lo medible tampoco se deja al juicio del modelo.
- **Corolario (especie del paso):** lo calculable es una **rutina** (`model: none`), no un
  agente; solo el juicio lleva agente (STRUCT-010). Esta regla dice *qué* va a código; STRUCT-010
  dice *cómo se llama y dónde vive* ese código.
- **Procede de:** CAS-14.

### CANON-QUAL-002 — Todo bug corregido se documenta como patrón, en el momento, antes de cerrar
- **Nivel:** MUST · **Categoría:** Calidad
- **Fuente:** propia — CAS-10. (Contrapeso oficial a vigilar: la doc manda PODAR lo que no
  previene errores — el patrón se acumula en `normas/`, no en el contexto siempre-cargado, y
  se poda igual.)
- **Condición:** cada vez que se corrige un bug o se descubre una trampa.
- **Norma:** ANTES de dar el fix por cerrado se añade un patrón (elemento · síntoma · causa
  · fix) en `normas/patrones.md`, **inmediatamente después del fix** con el detalle fresco —
  nunca en lote al cierre (batchear pierde matices). Un fix sin patrón = trabajo incompleto.
- **Rationale:** es lo que hace a los frameworks auto-mejorables; si el mismo bug reaparece,
  es señal de que la regla se saltó.
- **Procede de:** CAS-10.

### CANON-QUAL-003 — Las reglas se imponen por máquina: gates bloqueantes y hooks, no buena voluntad
- **Nivel:** MUST · **Categoría:** Calidad
- **Fuente:** oficial el principio (*"Unlike CLAUDE.md instructions which are advisory,
  hooks are deterministic"*; *"Put guardrails in hooks"* — best-practices.md,
  features-overview.md) + CAS-09/29.
- **Condición:** toda norma verificable de forma determinista.
- **Norma:** una norma con verificador se impone con un **gate** o un **hook**, nunca como
  consejo:
  - **Gate** — checkpoint de calidad **bloqueante**: veredicto VERDE / PARCIAL / RECHAZADO;
    nada se da por cerrado sin pasarlo.
  - **Hook** — disparador **automático** ante una acción (escritura, commit) que **bloquea**
    si la norma no se cumple, con el **delta exacto** en el mensaje.
  - Un bloqueo **no se esquiva: se corrige**. El humano **nunca** es el canal de detección.
- **Estándar de hook (obligatorio para todo hook del ecosistema):**
  **Fuente:** oficial — hooks.md, hooks-guide.md (contrato de E/S corregido en v2.0; la
  cláusula anterior sobre stdout era técnicamente falsa).
  1. **UTF-8 en stdio** siempre (Windows arranca en cp1252; un acento o un emoji mata el
     hook en silencio). `reconfigure(encoding="utf-8")` al inicio.
  2. **Contrato de salida y exit codes (el del host, exacto):**
     - **Bloquear = `exit 2` + motivo por `stderr`** (el stderr llega al agente como error).
       **`exit 1` NO bloquea**: es error no-bloqueante y la acción PROCEDE — un gate que
       devuelve 1 es un candado de papel.
     - **No mezclar canales:** con `exit 2` el JSON de stdout **se ignora**. O bloqueas por
       exit 2 + stderr, o controlas por `exit 0` + JSON (`permissionDecision`, `decision`).
     - **El stdout plano NO alimenta al agente** salvo en tres eventos (`UserPromptSubmit`,
       `UserPromptExpansion`, `SessionStart`); en el resto va al debug log. Contexto para el
       agente → `additionalContext` (JSON); aviso al humano → `systemMessage` (JSON).
     - Tope de 10.000 caracteres por salida; los informes largos van a fichero con preview.
  3. **Auto-limitado:** un hook global actúa solo en su ámbito y **calla fuera** (exit 0 sin
     salida) — un hook que molesta donde no toca es ruido.
  4. **Fallo-seguro:** un hook informativo **jamás** rompe el arranque; ante excepción o
     binario ausente, avisa y sale 0. (Un hook *bloqueante* sí bloquea — con delta exacto.)
  5. **Límites del candado (documentados por el host):** un matcher de Write/Edit **no ve**
     los cambios hechos por Bash (`sed -i`, `open().write()`) — la mitigación oficial es un
     **Stop hook** que escanee el árbol (`git status --porcelain`) una vez por turno. Un Stop
     hook se **anula tras 8 bloqueos consecutivos** (parsear `stop_hook_active`). Para un
     allow/deny duro, el host prefiere el **sistema de permisos** sobre un hook (el filtro
     `if` de hooks "falla abierto"). A favor: los hooks disparan **también dentro de
     subagentes** (con `agent_type` en el input → enforcement por tipo de agente) y
     **aprietan pero nunca aflojan**, incluso en bypassPermissions.
- **Comprobación ADR por ADR (v2.3, CAS-37):** cada ADR declara en su cabecera qué lo hace cumplir:
  `**Candado:** <fichero>[::<prueba>], …` (añadir `; falta — <qué no se intenta romper>` si solo cubre
  una parte) · `**Candado:** ninguno — <motivo>` (deuda a la vista) ·
  `**Candado:** no aplica — <motivo>` (no es una regla). `canon/scripts/candados_adr.py` lo
  comprueba: el fichero existe, **nombra el ADR** (candado y ADR se citan mutuamente) y, con
  `--ejecutar`, la prueba pasa (una omitida no pasa; el framework dice cómo se lanza una prueba en
  `.canon/candados.json`). Un ADR sin la línea, o con un candado roto, es drift silencioso y no se
  puede declarar en bloque en `deviations.md`: la deuda se declara ADR por ADR con «ninguno».
- **Rationale:** los consejos se saltan; una regla sin candado se incumple tarde o temprano.
- **Procede de:** CAS-09, CAS-29, CAS-37.

### CANON-QUAL-004 — El validador oficial de la plataforma manda; validar es parsear, no inspeccionar
- **Nivel:** MUST · **Categoría:** Calidad
- **Fuente:** oficial (*"Run `claude plugin validate`"* antes de publicar; `--strict` para
  CI — plugins.md) + CAS-19.
- **Condición:** siempre que se genere o edite un artefacto que **otro sistema consume**
  (definiciones de agente, manifiestos, configuración, esquemas).
- **Norma:**
  1. **Si la plataforma ofrece un validador oficial, ese es el gate.** Se ejecuta antes de
     dar el artefacto por bueno; un check propio lo complementa, nunca lo sustituye.
  2. **Validar = ejecutar la misma operación que el consumidor** (parsear el formato), no
     inspeccionar su forma. Comprobar "¿están las claves?" o "¿tiene la sangría bien?" es
     superficie: no prueba que el consumidor pueda leerlo.
  3. **Todo generador valida su propia salida** con ese criterio, antes de escribirla.
- **Rationale:** un artefacto puede ser válido "de vista" y **fallar en silencio** al
  cargarse, quedando con metadata vacía y perdiendo su configuración sin ningún aviso. Los
  fallos silenciosos de configuración son los más caros: no rompen nada visible, solo
  degradan el comportamiento durante mucho tiempo.
- **Corolario (QUAL-001):** el determinismo no basta si el check determinista mira la cosa
  equivocada. Un candado que no ejecuta la operación real es una ilusión de candado.
- **Procede de:** CAS-19.

### CANON-PROC-001 — Telemetría obligatoria
- **Nivel:** MUST · **Categoría:** Proceso
- **Fuente:** propia — CAS-12 (el host ofrece OpenTelemetry para uso/coste; nuestra
  telemetría de correcciones/escaladas/gates es otra capa, sin cobertura oficial).
- **Condición:** toda corrección del usuario, escalada de tier y resultado de gate.
- **Norma:** se registra en telemetría. Los eventos de cada proyecto viven en SU repo; el
  resumen agrega entre repos. El motor de telemetría es una **herramienta compartida de
  `core/`** (fuente única, STRUCT-001), no una copia por repo.
- **Rationale:** sin registro no hay evolución medible ni señal de qué regla falta.
- **Procede de:** CAS-12.

### CANON-PROC-002 — Paper trail: ADR para decisiones, commit de cierre para "hecho"
- **Nivel:** MUST · **Categoría:** Proceso
- **Fuente:** propia — CAS-11 (práctica general de ingeniería; sin cobertura en la doc del host).
- **Condición:** toda decisión de arquitectura y todo cierre de trabajo.
- **Norma:** las decisiones van en ADRs (`decisiones/`), la evidencia en el expediente del
  caso. **Un trabajo sin commit de cierre no está cerrado** — commitear al cerrar cada
  bloque convierte una bisección en dos comandos (ver BEHAV-001).
- **Rationale:** trazabilidad del porqué y red de seguridad para revertir.
- **Procede de:** CAS-11.

### CANON-PROC-003 — Revisión periódica de la especificación del host
- **Nivel:** SHOULD · **Categoría:** Proceso
- **Fuente:** propia — CAS-26. La auditoría 2026-08-04 (Canon v2.0) es el caso de uso que
  la valida: reveló 6 reglas desalineadas y 15 capacidades sin usar.
- **Condición:** el ecosistema se apoya en una plataforma anfitriona (Claude Code) que
  evoluciona por su cuenta.
- **Norma:** el **Curador** revisa periódicamente la spec oficial del host y reporta el
  **desajuste**: capacidades nuevas que se están construyendo a mano, y —más grave— doctrina
  propia apoyada en formato **deprecado**. Es un gap-analysis, no una obligación de adoptar
  todo.
- **Rationale:** la plataforma evoluciona más rápido que la doctrina propia. Sin esta
  revisión se descubrió que se usaba ~40% del formato, que los `SKILL.md` estaban en rutas
  que el runtime no carga, y que la puerta que se creía principal (`commands/`) era legacy.
- **Procede de:** CAS-26.

---

## Apéndice A — Vocabulario canónico de roles

**Espinazo** (fleets de construcción): `orquestador → extractor → inventariador → mapeador
→ constructor → verificador → corrector → auditor`.

Roles canónicos (el stem es el mismo en todos los frameworks; el prefijo lo da el proyecto/plugin):

- `orquestador` — coordina el pipeline: lanza a los demás en orden, aplica tiers, gestiona escalada.
- `arquitecto` — diseña la estructura de la solución antes de construir.
- `extractor` — convierte una fuente externa en datos estructurados.
- `descubridor` — explora/reconoce el estado de un sistema o modelo.
- `inventariador` — traduce el diseño/requisito en el contrato exhaustivo (anti-olvidos).
- `mapeador` — propone el mapeo/plan; no ejecuta.
- `clasificador` — categoriza artefactos.
- `contador` — mide cantidades.
- `capturador` — captura señales en tiempo real.
- `ejecutor` — ejecuta un proceso (trace, corrida).
- `parser` — interpreta señales crudas en estructura.
- `constructor` — construye el artefacto (con sufijo por *qué* construye).
- `migrador` — traslada un artefacto de una plataforma a otra.
- `diagnosticador` — determina la causa de un problema.
- `redactor` — redacta el informe/entregable.
- `verificador` — comprueba una etapa contra su criterio.
- `corrector` — aplica el fix al tier de la etapa fallida.
- `auditor` — audita el proceso/config/modelo completo.
- `pulidor` — pulido/QA final.

*(El mapeo de qué framework realiza hoy cada rol vive en `CASUISTICAS.md` → CAS-16.)*

### Decisiones del vocabulario (ratificadas 2026-08-02)

**Principio rector (refina FORM-002):** el *stem* del nombre es **siempre una acción**
(nombre de agente derivado de verbo: extrae→extractor, construye→constructor,
verifica→verificador). El **objeto** sobre el que actúa es un **sufijo calificador**,
nunca el stem. Patrón completo: **`{fm}-{acción}[-{objeto}]`**.

1. **Construcción unificada bajo `constructor-*`:** todo agente que construye es
   `constructor-{qué}` (`constructor-tablas`, `constructor-medidas`,
   `constructor-visuales`, `constructor-relaciones`, `constructor-py`, `constructor-owl`).
   Nombrar por objeto (`medidas-dax`) o solo por tecnología queda no-canónico.
2. **`extractor` con sufijo de fuente:** un solo stem, calificado
   (`extractor-requisitos`, `extractor-mockup`, `extractor-semantico`, `extractor-visual`).
3. **`pulidor`** es el stem canónico del pulido/QA visual final (`pulidor-visual`).
4. **Frontera `verificador` / `auditor`:** el **verificador** comprueba UNA etapa o bloque
   contra su criterio, DENTRO del pipeline (su veredicto abre o cierra el paso). El
   **auditor** examina transversalmente el conjunto (proceso, configuración, modelo) al
   cierre o fuera del pipeline (su producto es un informe). Si decide el paso de una fase,
   es verificador; si examina el todo, es auditor.
5. **Agentes y rutinas comparten convención de nombre, no especie (STRUCT-010):** una
   **rutina** (código determinista, `model: none`) se nombra con el mismo patrón
   `{fm}-{acción}[-{objeto}]`, pero su stem es un verbo **mecánico** (`extraer`, `contar`,
   `capturar`, `inventariar`, `parsear`, `recolectar`), nunca un rol de juicio (`auditor`,
   `diagnosticador`, `verificador`, `mapeador`, `arquitecto` → esos son agentes). Los stems
   `extractor`, `contador`, `capturador`, `ejecutor`, `parser` del Apéndice A son, en la
   práctica, casi siempre **rutinas**.

*La ejecución de los renames en los frameworks existentes es obra de cada fm (desviación
declarada en tránsito); todo framework NUEVO nace ya con estos nombres.*

---

## Apéndice B — Blueprint: cómo nace un framework (orden de montaje)

Al crear un framework nuevo se monta **en este orden**; cada paso cita la regla que lo
gobierna. Es la operacionalización de STRUCT-004: no "qué carpetas hay" sino "qué se hace primero".

0. **Repo propio de motor** (STRUCT-003), que consume `core/` (deps compartidas). No embebe casos.
1. **`CLAUDE.md`** (STRUCT-004) — punto de entrada del agente: enruta + hereda el Canon + "lee X antes de actuar".
2. **`contratos/*.schema.json`** (CONTR-001) — se define la **frontera entre etapas ANTES** de escribir agentes. El contrato es el esqueleto del pipeline.
3. **Vocabulario de agentes** (FORM-001/002) — se nombran por función canónica; el **orden** va en el manifiesto, nunca en el nombre.
4. **`agents/*.md`** (STRUCT-001) — un fichero **autocontenido** por agente: frontmatter del runtime (name/description/model/tools/skills) + doctrina en el cuerpo. Se edita directo; el porqué de cada tier va a `decisiones/` (PROC-002).
5. **`scripts/` validadores** (QUAL-001) — lo calculable primero: cada tipo de error, su validador con delta exacto.
6. **Gates y hooks** (QUAL-003) — se cablean los validadores como gate de cierre y hooks (bloqueo en escritura/commit).
7. **`normas/patrones.md`** (QUAL-002) — nace vacío; se llena con cada bug. Es la memoria viva del framework.
8. **`decisiones/ADR-*`** (PROC-002) — se registran las decisiones desde el día 1 (empezando por el ADR de tier por agente).
9. **Telemetría** (PROC-001) — se conecta la telemetría compartida de `core/`.
10. **Conocimiento extenso → RAG** (STRUCT-005) — si hace falta un corpus grande, se **consume del RAG compartido** de `core/` por MCP; no se copia.
11. **`.canon/deviations.md`** — vacío al nacer; toda desviación del Canon se declara aquí.
12. **`README.md`** (humano) y, si se empaqueta como skill/plugin, su manifiesto de invocación.

---

## Apéndice C — Glosario de conceptos

- **Agente** — paso del workflow que aporta **juicio**; SIEMPRE lleva modelo; vive como fichero autocontenido en `agents/` — el mismo que Claude Code carga (STRUCT-001/010).
- **Rutina** — paso del workflow que aporta **determinismo**: código sin modelo (`model: none`, `tipo: rutina`) que el orquestador lanza por Bash; vive en `rutinas/`. Su radio de daño está en el Bash que la ejecuta, no en ella (STRUCT-010).
- **Rutina con respaldo agéntico** — rutina con `fallback: <tier>`: corre como código y solo escala a un agente si el determinismo falla. La forma operativa de "determinismo primero".
- **Orquestador** — coordina el pipeline: lanza a los demás (agentes por `Agent()`, rutinas por Bash) en orden, aplica tiers, gestiona la escalada.
- **Tier** — el modelo asignado a un agente según la dureza de su tarea.
- **Escalada** — rehacer una tarea fallida un peldaño de modelo más arriba; si el tope falla → parada + gate humano.
- **Contrato** — el dato con esquema que se pasa entre etapas; la frontera estable. El agente trabaja contra el contrato en disco, no contra su memoria.
- **Contrato congelado** — contrato aprobado, inmutable; descongelarlo es acto humano.
- **Gate** — checkpoint de calidad **bloqueante**: VERDE/PARCIAL/RECHAZADO; nada se cierra sin pasarlo.
- **Hook** — disparador **automático** ante una acción (escritura/commit) que **bloquea** si una norma no se cumple, con el delta exacto. Es cómo una norma deja de ser consejo.
- **Patrón** — regla técnica nacida de un incidente real (elemento · síntoma · causa · fix), con verificador; en `normas/patrones.md`.
- **Candado** — el validador/hook que impide que un patrón conocido reaparezca.
- **Validador** — script determinista que comprueba una norma y devuelve un delta exacto.
- **ADR** — Architecture Decision Record: el porqué de una decisión, en `decisiones/`.
- **Manifiesto** — declara el orden del pipeline; saca el ordinal del nombre del agente.
- **Telemetría** — registro de correcciones, escaladas y resultados de gate.
- **Modo Sonda** — bisección por reconstrucción cuando un error persiste con los gates en verde.
- **RAG** — conocimiento extenso indexado en una base vectorial que el agente **consulta por búsqueda semántica en el momento**, en vez de llevarlo en el prompt.
- **Índice vectorial** — la base que guarda los *embeddings* del conocimiento; regenerable desde la fuente, nunca al revés.
- **MCP** (Model Context Protocol) — el servidor estandarizado por el que un agente consulta un recurso.
- **Plugin** — el motor **empaquetado** (agents · commands · skills · hooks · MCP) en una unidad instalable y con namespace; se distribuye por un marketplace.
- **Determinismo primero** — lo calculable va en script; el LLM pone el juicio.
- **Deriva (drift)** — divergencia no decidida entre frameworks; silenciosa (deuda) o declarada (candidata a regla).
- **Casuística** — un caso real documentado en `CASUISTICAS.md`; la materia prima de la que se destila un principio del Canon.
- **Caso** — lo que un motor produce: los datos y entregables de una ejecución concreta (una migración, un requerimiento materializado, un proyecto de cliente). Vive separado del motor y lo referencia por su manifiesto `.canon/caso.md`. *(No confundir con casuística, que es experiencia destilable.)*

---

## Control de versiones

| Versión | Cambio |
|---|---|
| 0.1 | Semilla. STRUCT-001/002/003, FORM-001/002. Apéndice A. |
| 0.2 | +BEHAV-001/002, CONTR-001, QUAL-001/002, PROC-001/002. |
| 0.3 | +STRUCT-004/005, QUAL-003. +Apéndice B (blueprint) y C (glosario). |
| 0.4 | **Refactor de origen:** el Canon pasa a ser 100% general/portable. Toda experiencia personal sale a `CASUISTICAS.md`; cada regla apunta a su origen con `Procede de: CAS-xx`. Ejemplos genericizados. |
| 0.5 | +FORM-003 (nomenclatura del framework; el prefijo de agentes deriva del nombre del fm). +CAS-17 (motor constructor-PBI compartido, *candidata*) y CAS-18 (nomenclatura de frameworks → `cognos-pbi`). |
| 0.6 | **+STRUCT-006 (todo framework es un plugin de Claude Code)** — ratifica CAS-13 (candidata → destilada). Subsume STRUCT-002 (agents nativos) y resuelve prefijos/colisiones (namespace) y rutas absolutas (`${CLAUDE_PLUGIN_ROOT}`). |
| 0.7 | +QUAL-004 (el validador oficial de la plataforma manda; validar es parsear, no inspeccionar). Primera regla nacida **del propio refactor**: el circuito ascendente funcionando (CAS-19). |
| 0.8 | **Corrige STRUCT-004** (CAS-20): el punto de entrada del agente depende del empaquetado — `commands/`+`skills/` en plugin, `CLAUDE.md` en repo suelto; un `CLAUDE.md` en la raíz de un plugin **no se auto-carga**. Resuelve la contradicción STRUCT-004 ↔ STRUCT-006. +CAS-21 (*candidata*): la copia embebida del motor la ordena el propio orquestador. |
| 0.9 | **Primera promoción post-informe del Curador.** +STRUCT-007 (recurso transversal = fuente única — 4 síntomas independientes, una causa). +STRUCT-008 (capacidad compartida → motor + adaptadores + contrato-IR; ratifica CAS-17). Enmiendas: STRUCT-003 gana verificación de causa raíz (CAS-21 destilada); STRUCT-005 gana verificación a nivel de contenido. +`cronista` al vocabulario. Primera candidata **rechazada** (corpus mono-consumidor, CAS-25). |
| **1.0** | **El Canon queda acotado: cero decisiones abiertas.** Vocabulario ratificado (stem = acción, objeto = calificador; `constructor-*`; `extractor-<fuente>`; `pulidor`; frontera verificador=etapa / auditor=conjunto). STRUCT-003 gana el **mecanismo de caso**: manifiesto `.canon/caso.md` (qué es, qué motor lo generó, estado, fecha). +«Caso» al glosario. Los renames en fm existentes quedan como desviación declarada en tránsito; todo fm nuevo nace con los nombres canónicos. |
| 1.1 | **Nomenclatura de casos** (decisión de Magnos: "el nombre delata al padre"): la carpeta del caso = `{motor}.{id-caso}` — motor completo, punto como frontera, id del caso. Casos sin motor: sin prefijo (no se finge autoría). Aplicada al ecosistema entero (6 casos renombrados); resuelve de paso la colisión motor/caso de fabric-stack. Los casos viven agrupados bajo «casos/» (escala) y lo deprecado en «_cuarentena/». |
| 1.2–1.5 | Casos bajo `casos/` y deprecado en `_cuarentena/` (1.2); skills como puerta de invocación por lenguaje natural (1.3); esteroides del gap-analysis contra la spec del host — RAG que viaja con el plugin, hooks SessionStart auto-limitados, tags de release (1.4–1.5). |
| 1.6 | **Auditoría de completitud del banco.** +STRUCT-009 (cero rutas absolutas en artefactos vivos), +BEHAV-003 (radio de daño: cada agente declara `tools`), +PROC-003 (revisión periódica de la spec del host); cláusulas de estándar-de-hook (QUAL-003), skill-es-la-puerta (STRUCT-006) y MCP-en-el-plugin (STRUCT-007). Origen: CAS-26/28/29. |
| 1.7 | **Corolario de escisión en FORM-002** (CAS-30, circuito ascendente desde fabric-stack): dos agentes del mismo rol escinden si difieren en radio de daño/`tools`, tipo de artefacto o candados; se unifican si coinciden en los tres. |
| **1.8** | **La rutina entra al Canon como especie de primera clase.** +STRUCT-010 (agente = juicio + modelo; rutina = código determinista `model: none` en `rutinas/`, lanzada por Bash; su radio de daño vive en el Bash del orquestador; forma con `fallback` agéntico). Corolario en QUAL-001, fila en la anatomía STRUCT-004, punto 5 del vocabulario (la rutina no viste rol de juicio: un `auditor` sin modelo es `recolector`), glosario. **Alinea el número de doctrina con el del plugin** (venía arrastrando 1.1 mientras el texto ya iba por 1.7). Origen: CAS-31. |
| **1.9** | **El tier no es eje de escisión (CAS-32).** Cláusula en el corolario de FORM-002: dos agentes que solo difieren en tier/juicio-requerido se fusionan; el tier lo elige el orquestador al invocar (o la escalada), no la identidad. Aplicado: `constructor-tablas-simples`+`-complejas` → `constructor-tablas` en cognos-pbi. |
| **2.0** | **Auditoría integral contra la doc oficial del host** (16 páginas leídas con cita; `informes/2026-08-04-canon-vs-doc-oficial.md`). **Enmienda de método:** toda regla declara su `Fuente:` (oficial+URL / propia+CAS) y ninguna regla nueva entra sin leer la doc primero. **STRUCT-001 reescrita** (el fichero `agents/*.md` autocontenido ES la fuente; prohibido el split fuente/generado — contradecía el flujo documentado). **STRUCT-002 DEROGADA** (sin generador, sin objeto). STRUCT-004: anatomía con `agents/` único + aviso de sombra de `.claude/agents/`. STRUCT-005: escalera de mecanismos con el oficial primero (embeber terse / referenciar medio / RAG solo enorme, como decisión propia declarada). STRUCT-006: MUST reetiquetado como regla de casa; commands+skills = mismo mecanismo; trampa del versionado. STRUCT-007: muere la "ruta hermana" (la caché de instalación la rompe); mecanismos válidos: dependencies/symlink-en-marketplace/MCP. STRUCT-009: estado mutable → `${CLAUDE_PLUGIN_DATA}`. BEHAV-002: escalada etiquetada patrón propio + aviso `CLAUDE_CODE_SUBAGENT_MODEL`. BEHAV-003: fuente oficial + `disallowedTools`/PreToolUse. QUAL-003: contrato de hooks corregido (exit 2+stderr bloquea, exit 1 NO, JSON ignorado con exit 2, stdout solo 3 eventos, Stop cap 8, bypass de Bash → Stop hook). |
| 2.3 | **QUAL-003 se comprueba ADR por ADR** (CAS-37, 2026-12-07). Antes el check daba «conforme» con que el framework tuviera un hook cualquiera; los 54 ADR de los cuatro frameworks resultaron sin candado declarado. Cada ADR declara el suyo y `candados_adr.py` lo verifica. |
| 2.2 | **+BEHAV-004: los candados se acotan al motor del caso** (CAS-36, 2026-10-18). Origen: la primera construcción real de cognos-pbi con varios plugins instalados chocó con el hook de auditorías (solo lectura del `.pbip` auditado) y con el de pbi-stack (modelo vivo con Desktop). Función común `core/scripts/motor_del_caso.py`. |
| 2.1 | **Retira `cronista` del vocabulario y del ecosistema** (ADR-006 de cognos-pbi, 2026-10-08). Lo sustituye un paso, no un agente: el **registro de casuísticas** del `auditor-proceso` (captura desde señales deterministas, promoción a patrón al verse en 2 casos). Se conserva el principio de pbi-stack P85: el registro lo hace un agente aparte, no la sesión. |

> **Circuito ascendente:** una casuística nueva bien documentada es candidata a destilarse
> en principio. La promoción se registra aquí con su `CAS-xx` de origen. El framework
> propone; el Canon dispone.
