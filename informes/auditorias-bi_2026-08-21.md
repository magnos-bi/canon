# Informe de conformidad — auditorias-bi · 2026-08-21

**Framework auditado:** `magnos-bi/auditorias-bi` (plugin `auditorias-bi`, rama `refactor/canon`)
**Base determinista:** `verificar_conformidad.py --json` → **15 conforme · 0 desviacion_declarada · 0 drift_silencioso · 0 info**
**Canon:** v2.0 (801 líneas) · **Informe previo:** `informes/auditorias-bi_2026-08-02.md` (DRIFT DETECTADO → D1/D2/D3, todas resueltas y confirmadas por el script de hoy)

**Veredicto global: CONFORME CON DESVIACIONES**

El framework superó de lejos al de hace tres semanas: el script determinista pasa limpio en
las 15 reglas que puede medir, el protocolo de bisección existe y es correcto (`normas/patrones.md`),
la escalera de tiers está completa en los 12 agentes/rutinas, y las tres desviaciones
pre-existentes en `.canon/deviations.md` siguen siendo legítimas. Esta auditoría no encontró
ningún MUST roto en lo que el framework **ejecuta**. Lo que sí encontró — respondiendo al
encargo explícito de Magnos de auditar "bulto" y duplicación — es una **familia de drift
silencioso puramente documental**: nomenclatura ordinal retirada (`A1…A9`, `A6v`, `A6r`) que
sobrevive en 9 contratos + tests + plantilla + esqueleto LangGraph a pesar de que FORM-001/002
se declaran "✅ resueltas"; un fichero de 1.925 líneas (`METODOLOGIA_AUDITORIA_TECNICA_POWERBI.md`)
que documenta un flujo manual retirado (prompts para pegar en "Cowork con Claude") y duplica
contenido ya vigente en otros 3 sitios; y un `SKILL.md` de raíz que se anuncia como "punto de
entrada" sin serlo funcionalmente. Nada de esto rompe la corrida; todo diluye la señal de qué
es doctrina viva.

---

## Foco especial: los 4 puntos que pidió Magnos

### 1 · `docs/METODOLOGIA_AUDITORIA_TECNICA_POWERBI.md` (1.925 líneas)

**Veredicto: archivar. Casi nada de lo vigente no está ya en otro sitio mejor.** Verificado
sección por sección:

| Sección del documento | ¿Vigente? | Dónde vive ya lo vigente |
|---|---|---|
| L1–124: "Herramienta: Cowork con Claude", "Prompt Maestro" para pegar a mano, prompts 1.1–4.2 | **No.** El propio README dice "el pipeline v1... quedó archivado... y NO se usa". Ahora corre `scripts/recoger.py` + agentes. | `skills/auditar-informe/orquestador.md`, `docs/RUNBOOK.md` |
| L14–31: Política de fuentes (Fuente 1/2/3, RAG) | **No — duplicado literal.** Mismo contenido, casi palabra por palabra, ya vive en `decisiones/ADR-008-politica-de-fuentes.md`. | ADR-008 |
| L185–195: "Arquitectura de 2 capas" (semantic model / report) | **No — superado y mejor explicado.** `docs/ACERCA_DE_ESTA_AUDITORIA.md` explica lo mismo en lenguaje llano, con los nombres de agente ACTUALES (diagnosticador/verificador-sintesis/redactor). | ACERCA_DE_ESTA_AUDITORIA.md |
| L756–900: checklist de doble rol, relaciones, Power Query/folding, incremental refresh | **No — ya extraído hoy.** Confirmado por grep: `docs/BPA_Rules_ES.json` ya trae `"Tabla actúa como hechos y como dimensión a la vez (doble rol)"`, reglas de many-to-many, `List.Generate`/folding y actualización incremental como reglas BPA ejecutables. | BPA_Rules_ES.json (consumido por `scripts/auditar-modelo.ps1`) |
| L1776–1925: "Pipeline Python" (`extract_report.py`→`build_queries.py`→`benchmark.py`→`analyze.py`→`report.py`) | **No, y además inexacto.** Describe exactamente los 4 scripts que hoy viven en `scripts/legacy_v1/` como si fueran el pipeline vigente — y cita un quinto (`report.py`) que **ni siquiera existe** en `legacy_v1/` (solo hay 4 ficheros). Doc con drift interno, no solo externo. | `scripts/recoger.py` + `docs/RUNBOOK.md` |
| L1704–1756: Glosario general de términos Power BI | Neutro — no hace daño, pero tampoco lo usa nadie ni está enlazado desde ningún flujo. | — |

**Referencias activas a este fichero antes de tocarlo (verificado con grep, no hay más):**
- `agents/diagnosticador.md:15` — cita decorativa: *"Es el corazón de la metodología 360° (ver `docs/METODOLOGIA_AUDITORIA_TECNICA_POWERBI.md`)"*. La frase ya se explica sola; la cita es prescindible o se puede retargetear a `ACERCA_DE_ESTA_AUDITORIA.md`.
- `docs/METODOLOGIA_AUDITORIA_TECNICA_POWERBI.v1.2.bak.md` — un tombstone de 3 líneas ("Obsoleto... el histórico vive en git") que a su vez es cruft: si el histórico vive en git, el tombstone no necesita persistir como fichero versionado.
- `scripts/legacy_v1/analyze.py:409` — un string interno que menciona el nombre del fichero; no es una dependencia funcional (no lo lee, solo lo nombra en un mensaje).

**Recomendación concreta (sin romper nada):** eliminar el `.md` y su `.bak.md` (git conserva
el histórico completo, tal como el propio tombstone reconoce); cambiar la línea 15 de
`agents/diagnosticador.md` para que apunte a `docs/ACERCA_DE_ESTA_AUDITORIA.md` o quitar el
paréntesis. Si se prefiere no perder ni el nombre del archivo por si alguien lo busca, la
alternativa consistente con el resto del ecosistema es moverlo a `_cuarentena/` (patrón ya
usado en `magnos-bi/_cuarentena/2026-08-04-colapso-doble-folder/`, citado en
`decisiones/registro-tiers.md:19`) en vez de dejarlo en `docs/`.

### 2 · Duplicación de doctrina de flujo (orquestador / RUNBOOK / comando / skill)

**Hay una separación correcta y una duplicación real que sí conviene resolver — son dos cosas distintas.**

- **Correcta (STRUCT-004):** `skills/auditar-informe/orquestador.md` (doctrina para el agente:
  política de tiers, flujo con gates, telemetría) y `docs/RUNBOOK.md` (procedimiento para el
  operador humano: qué comando correr, qué hacer ante cada exit code) tienen **públicos
  distintos y contenido complementario, no igual** — el runbook explica *qué hacer si el gate
  da 10*, el orquestador explica *qué es el gate y cuándo correrlo*. Esto no es duplicación,
  es la separación agente/humano que STRUCT-004 pide.
- **Real y evitable:** `commands/auditar.md` (comando) y `skills/auditar-informe/SKILL.md`
  (skill) — los **dos** puntos de invocación — repiten, con redacción independiente, la MISMA
  lógica: la pregunta local/nube con el mismo aviso de "no navegues", la misma lista de 3
  documentos a leer antes de actuar, y una lista de "principios innegociables" que en cada
  fichero tiene una redacción distinta de las mismas 5-6 ideas. La propia skill dice, en su
  primera línea de cuerpo: *"El flujo es EXACTAMENTE el del comando `/auditorias-bi:auditar` —
  no dupliques doctrina: síguela de la fuente"* — y acto seguido **sí la duplica** (vuelve a
  explicar modo y principios en vez de solo enlazar). Si mañana se añade un principio o cambia
  el aviso de "no navegues", hay que recordar tocar los dos ficheros — exactamente el mecanismo
  de deriva que el Canon combate en otros contextos (STRUCT-007, DRY).
- **Juicio:** no hay un ID del Canon que prohíba explícitamente esto (STRUCT-007 habla de
  recursos compartidos **entre frameworks**, no de dos puntos de entrada del mismo framework),
  así que no lo marco como violación — lo marco como **candidata a consolidación** (ver
  Recomendaciones). Dado que STRUCT-006 ya dice que comandos y skills son "hoy el mismo
  mecanismo" y que la skill es la puerta principal para lo nuevo, el camino natural es dejar
  el contenido completo en **un solo sitio** (la skill, o el propio `orquestador.md` al que
  ambas ya remiten) y que el otro quede como un puntero de una línea.

### 3 · Otras carpetas/ficheros con olor a legado

| Ítem | Estado real | Veredicto |
|---|---|---|
| `scripts/legacy_v1/` (4 scripts, ~40 KB) | Claramente rotulado, documentado en el README como retirado ("NO se usa; referencia histórica"), pequeño. | **Bien como está** — no es el bulto. Es archivo declarado, no drift silencioso. |
| `_molde/ESTADO.md` | Plantilla viva que se copia a cada proyecto auditado. Usa la nomenclatura ordinal **retirada** (`A1…A9`, `A6v`, `A6r`) en 2 tablas completas, a pesar de que FORM-001/002 están marcadas "✅ resuelta" en `.canon/deviations.md` desde el 2026-08-02. | **Drift silencioso** (ver sección dedicada abajo) — cada auditoría nueva sigue propagando los nombres retirados. |
| `_higiene-backup/` (312 KB, gitignored) | Snapshot acumulado de al menos 4 fechas distintas (30-jul a 13-ago): copias de `.canon/`, `.claude/`, `contratos/`, `decisiones/`, `docs/`, `langgraph/`, `pruebas/`, `rutinas/`, `scripts/`, `README.md`, `SKILL.md`. No tiene ningún fichero que documente qué es o cuándo se puede borrar. | **Drift silencioso con riesgo real** (ver sección dedicada) — estar en `.gitignore` NO lo protege del empaquetado del plugin (CAS-23: *"el instalador copia el árbol del plugin... pero no respeta `.gitignore`"*). |
| `docs/METODOLOGIA_AUDITORIA_TECNICA_POWERBI.v1.2.bak.md` | Tombstone de 3 líneas, versionado en git. | Cruft menor — ver punto 1. |
| `langgraph/` (grafo.py, README, requirements.txt, langgraph.json, `.env.ejemplo`) | **No es cruft** — es un esqueleto declarado como tal ("STUB marcado", nodos LLM sin cablear), reutiliza los scripts reales sin reimplementar lógica, con su propio ADR de diseño (`docs/DISENO_LANGGRAPH.md`). Legítimo trabajo en curso. | **Bien como está**, salvo que también arrastra nomenclatura `A1/A9/A6v` en su README (mismo drift del punto anterior, menor). |
| `contratos/` — 9 `*.schema.json` | Estructura correcta (CONTR-001 conforme), pero **8 de 9** tienen en su campo `description` nombres de agente retirados (`A1`…`A9`, `A6`, `A6v`, `A6r`) y `diagnostico.schema.json` además cita un fichero de conocimiento que ya no existe (`conocimiento/reglas-dax.jsonl`, retirado el 2026-08-02). | **Drift silencioso** — ver sección dedicada. No rompe la validación (son solo metadatos descriptivos), pero es la documentación de la frontera más importante del pipeline y dice algo falso. |
| `README.md` (raíz) | Línea 31 sigue listando `conocimiento/ reglas-dax.jsonl (núcleo compartido, cat Rendimiento)` como si el fichero existiera. Se retiró hace tres semanas (`conocimiento/README.md` lo documenta correctamente como tombstone). | **Drift silencioso** menor — un README que describe una estructura que ya no es cierta. |

### 4 · `agents/cronista.md` y `pruebas/` — confirmado: no son el problema

- **`agents/cronista.md`**: fichero autocontenido, `tools`/`model`/`memory: project` correctos,
  doctrina clara (separa bitácora de proyecto vs. aprendizaje reusable de wiki, sin datos de
  cliente en lo reusable). Su única particularidad ya está **declarada** en
  `.canon/deviations.md` (CANON-STRUCT-007: es copia manual sincronizada del agente
  transversal de `core/_transversal`, en tránsito hasta que exista `magnos-core`) — es una
  desviación legítima, con plan, no una excusa. Confirmo lo que Magnos ya sabía: no es el
  "bulto".
- **`pruebas/`**: `probar.py` (351 líneas) + `fixtures/` (JSON/DAX mínimos, README). Exactamente
  del tamaño y forma que pide QUAL-001/P24 (cada corrección determinista trae su prueba con
  fixture, corrida por `hook_pruebas_commit.py` en cada commit). Único hallazgo cosmético: una
  línea de comentario (`probar.py:254`) menciona "A1 y A8" en un docstring — no afecta la
  lógica de la prueba (usa nombres de fichero reales, no los ordinales). Confirmo: no es el
  problema de bulto.

---

## Scorecard (verificador determinista + juicio del curador)

| Regla | Estado (script) | Evidencia | Juicio del curador |
|---|---|---|---|
| CANON-STRUCT-001 | conforme | fuente única en `agents/*.md`, sin doble carpeta ni generador | Confirmado con lectura directa: 4 agentes autocontenidos, sin sombra en `.claude/agents/`. |
| CANON-STRUCT-003 | (no en script; verificado a mano) | `SKILL.md` §Restricciones: salidas del proyecto en `<proyecto>/Auditoria/_agente/` | Conforme. `scripts/legacy_v1/` es código propio v1, no un caso embebido. |
| CANON-STRUCT-004 | conforme (anatomía) | `commands/auditar.md` + `skills/auditar-informe/SKILL.md` + `README.md` | **Matiz que el script no ve:** `SKILL.md` de **raíz** (fuera de `skills/`) no es una skill funcional del host (la ruta canónica es `skills/<nombre>/SKILL.md`, confirmada por STRUCT-004/006) — pero `README.md` y `CHANGELOG.md` lo llaman "punto de entrada". Ver Drift silencioso. |
| CANON-STRUCT-005 | conforme | sin copias de conocimiento extenso | Confirmado y **mejor que la vez pasada**: `conocimiento/reglas-dax.jsonl` fue retirado (documentado en `conocimiento/README.md`), todo pasa por MCP `reglas-bi`. Pendiente: barrer las referencias textuales al fichero retirado (README.md, contratos/README.md, diagnostico.schema.json). |
| CANON-STRUCT-006 | conforme (x3 checks) | plugin válido, sin campos ignorados, sin version fija | Confirmado. |
| CANON-STRUCT-007 | conforme (script) + 1 desviación declarada | sin copias transversales nuevas | `agents/cronista.md` sigue declarado como copia manual del transversal — legítimo, en tránsito (ver §4). |
| CANON-STRUCT-009 | conforme | sin rutas absolutas muertas | Confirmado; hooks usan `${CLAUDE_PLUGIN_ROOT}`. |
| CANON-STRUCT-010 | conforme | 0 `model: none` en `agents/`, rutinas correctamente separadas | Confirmado; los ex-`auditor_*` ahora son `recolector-config/-modelo/-refresh` — verbo mecánico correcto (STRUCT-010 lista "recolectar" como verbo válido de rutina). |
| CANON-FORM-001 | conforme (identidad) | "4 agentes sin ordinal" | **Cierto para `agents/`/`rutinas/`, falso para el resto del repo.** Ver Drift silencioso — la nomenclatura ordinal retirada (`A1…A9`, `A6v`, `A6r`) sigue viva en 8 de 9 `contratos/*.schema.json`, `_molde/ESTADO.md`, `langgraph/`, `pruebas/probar.py`. La fila "✅ resuelta" de `.canon/deviations.md` es optimista. |
| CANON-FORM-002 | conforme | vocabulario alineado con Apéndice A | Confirmado; `recolector-*` es verbo canónico de rutina (STRUCT-010), no un rol inventado. |
| CANON-FORM-003 | conforme | carpeta y plugin = `auditorias-bi` | Confirmado, sin el residuo `auditoria-bi` (singular) que señalaba el informe anterior. |
| CANON-BEHAV-001 | (no cubre script; verificado a mano) | `normas/patrones.md` líneas 10-17 | **Conforme, y bien resuelto.** El protocolo "Sonda Mínima" (disparador exacto del tercer intento / segunda verificación en ROTO) está completo, con cita a la fuente única y enlazado a telemetría (`--intento`) y a un candado mecánico (P24 + `hook_pruebas_commit.py`). Corrige por completo el D2 del informe anterior. |
| CANON-BEHAV-002 | (no cubre script; verificado a mano) | `model:`/`escalation:` en 12/12 fichas; tabla de tiers en `orquestador.md` y roster en `SKILL.md`; `decisiones/registro-tiers.md` | Conforme. Nota menor: el campo de fallback en rutinas se llama `escalation:` (igual que en agentes) en vez de `fallback:` (el nombre que STRUCT-010 sugiere para rutinas) — funcionalmente correcto, terminología no estandarizada entre agente/rutina. Candidata a casuística (ver abajo). |
| CANON-BEHAV-003 | conforme | 4/4 agentes declaran `tools` | Confirmado. |
| CANON-CONTR-001 | conforme | 9 schemas + hook que valida parseando + gate de contrato | Estructuralmente conforme. Ver nota de higiene: 8/9 `description` de esos mismos schemas citan agentes retirados. |
| CANON-QUAL-001 | (no cubre script directamente; verificado a mano) | `scripts/recoger.py` codifica fases 1-9; 8 rutinas en `model: none` | Conforme y ejemplar. Único matiz: el paso de descarga en modo nube (`mcp__fabric__get_item_definition`) lo invoca el orquestador (LLM) en vez de un script — ya está **declarado** en `.canon/deviations.md` sin código asignado; le asigno **CANON-QUAL-001** (con corolario STRUCT-010) — ver Desviaciones declaradas. |
| CANON-QUAL-002 | conforme | `normas/patrones.md` con P17-P26 propios, `hook_pruebas_commit.py` bloqueante | Confirmado; corrige el D3 del informe anterior (ya no es copia sin declarar de `pbi-stack/normas/patrones.md` — el fichero actual declara explícitamente en su cabecera que los patrones de plataforma se consultan en la fuente única). |
| CANON-QUAL-003 | conforme | `hooks/hooks.json` con `${CLAUDE_PLUGIN_ROOT}`, gates con exit code | Confirmado. Nota: `.claude/settings.json` (tracked) registra **los mismos tres hooks** por separado con `$CLAUDE_PROJECT_DIR` — no es drift de lógica (son los mismos scripts), pero es una segunda fuente de verdad para la MISMA configuración de hooks que alguien puede olvidar sincronizar. Ver Drift silencioso. |
| CANON-QUAL-004 | conforme (declarado resuelto) | `.canon/deviations.md`: candado global vía plugin `magnos-core` | No re-verificado en profundidad (vive fuera de este repo, fuera del alcance de esta auditoría) — acepto la declaración por ser específica y consistente con el patrón ya visto en otros frameworks del ecosistema. |
| CANON-PROC-001 | (no cubre script; verificado a mano) | `orquestador.md` §Telemetría, `RUNBOOK.md` §Telemetría, declarado en `.canon/deviations.md` | Los eventos SÍ se registran (hitos, gates, escaladas, intervenciones). Desviación de mecanismo declarada y legítima (ver abajo) — pero el mecanismo concreto (`../core/telemetria/telemetria.py`, ruta relativa "hermana") es exactamente el patrón que STRUCT-007 v2.0 dice que **muere** al instalar el plugin. Ver Desviaciones declaradas. |
| CANON-PROC-002 | conforme | ADR-005 a ADR-016 + `decisiones/README.md` + `registro-tiers.md` | Paper trail sano y con más profundidad que la auditoría anterior. |

---

## Drift silencioso (deuda a resolver)

### D1 · Nomenclatura ordinal retirada (`A1`…`A9`, `A6v`, `A6r`) sigue viva fuera de `agents/`/`rutinas/`

- **Evidencia (grep de todo el repo, excluyendo `_higiene-backup/` e histórico legítimo):**
  - **8 de 9** `contratos/*.schema.json` (`config_auditoria`, `diagnostico`, `inventario_visuales`,
    `modelo`, `modelo_auditoria`, `queries`, `refresh_auditoria`, `senales`, `timings`) tienen
    el ordinal retirado en su campo `description`.
  - `_molde/ESTADO.md` — 2 tablas completas (`## Contratos` y `## Progreso por fase`) etiquetan
    cada fase con `A1`…`A9`/`A6v`/`A6r`. Este fichero **se copia a cada proyecto auditado**, así
    que cada auditoría nueva sigue naciendo con la nomenclatura retirada.
  - `langgraph/README.md:11,22` y `langgraph/grafo.py:5,187,193` — mismo patrón.
  - `pruebas/probar.py:254` y `pruebas/fixtures/reconstruccion/README.md:3` — comentarios/documentación,
    no lógica.
  - `README.md` (raíz) no usa ordinales pero sí describe una estructura desactualizada (ver D2).
  - Como contraste correcto: `.canon/deviations.md:16` y `CHANGELOG.md` SÍ usan `A0`/`A9`/`A6v` —
    pero ahí es apropiado, porque son registro **histórico** de la desviación ya resuelta
    (tachado/citado como "antes era así"), no doctrina viva.
- **Por qué importa:** `.canon/deviations.md` marca FORM-001/FORM-002 como **"✅ resuelta"**
  (2026-08-02: "Renombrados al vocabulario canónico… El orden vive en el orquestador"). Esa
  fila describe con precisión lo que pasó en `agents/`/`rutinas/` — pero no en el resto del
  árbol. La declaración de "resuelto" quedó incompleta sin que nadie lo notara, que es
  exactamente la definición de drift silencioso.
- **Acción concreta:** barrido de `A[0-9](v|r)?` en `contratos/*.schema.json` (solo campos
  `description`, no toca la estructura del schema — cero riesgo de romper validación),
  `_molde/ESTADO.md`, `langgraph/`. Reemplazar por los nombres canónicos actuales
  (`descubridor-sesion`, `inventariador-visuales`, `recolector-config`, `capturador-queries`,
  `ejecutor-trace`, `parser-senales`, `recolector-modelo`, `recolector-refresh`,
  `diagnosticador`, `verificador-sintesis`, `redactor`). Dejar intactas las menciones
  históricas en `CHANGELOG.md` y `.canon/deviations.md`.

### D2 · Referencias vivas a `conocimiento/reglas-dax.jsonl`, retirado hace 3 semanas

- **Evidencia:** `README.md:31` ("`conocimiento/ reglas-dax.jsonl` (núcleo compartido, cat
  Rendimiento)"), `contratos/README.md:18` (describe a diagnosticador consumiendo ese fichero),
  `contratos/diagnostico.schema.json:5,77` (`description` cita el fichero y lo usa para explicar
  el campo `reglas`). El fichero fue retirado el 2026-08-02 (CANON-STRUCT-005) y
  `conocimiento/README.md` documenta correctamente el retiro y el reemplazo por el MCP
  `reglas-bi` — pero esas 4 referencias no se actualizaron.
- **Por qué importa:** es la misma familia de drift que D1 (documentación que no siguió al
  refactor), pero más engañosa porque el fichero **ya no existe** — alguien que siga la
  referencia literal encontrará un 404, no una versión antigua.
- **Acción concreta:** en las 3 ubicaciones, sustituir la referencia al `.jsonl` por "MCP
  `reglas-bi` (`buscar_reglas`)", como ya hace correctamente `agents/diagnosticador.md`.

### D3 · `_higiene-backup/` — snapshot acumulado sin fecha de caducidad, con riesgo de empaquetado

- **Evidencia:** 312 KB, gitignored, con contenido fechado entre 2026-07-30 y 2026-08-13 (al
  menos 4 momentos de captura distintos mezclados en el mismo árbol: `.canon/`, `.claude/`,
  `contratos/`, `decisiones/`, `docs/`, `langgraph/`, `pruebas/`, `rutinas/`, `scripts/`,
  `README.md`, `SKILL.md`, más un `claude-settings.json.bak` y un `a_contenido.py.bak-param`
  sueltos). Ningún fichero explica qué es, quién lo generó ni cuándo se puede borrar.
- **Por qué es más que higiene estética:** estar en `.gitignore` protege del repositorio git,
  **no del empaquetado del plugin** — es la lección exacta de CAS-23 (*"el instalador copia el
  árbol del plugin (excluye `.git`, pero no respeta `.gitignore`)... todo lo que comparta raíz
  con el motor entra en el paquete"*), que en aquel caso costó 916 MB de un framework distinto.
  Aquí son solo 312 KB — barato hoy, pero es la misma causa raíz (entorno/backups mezclados con
  la raíz del motor) que el Canon pide separar (STRUCT-006: *"el plugin empaqueta la lógica; el
  entorno queda fuera"*).
- **Acción concreta:** borrar `_higiene-backup/` (su contenido más reciente por fichero ya está
  reflejado en el árbol vivo, y lo superado no aporta nada que git no conserve ya), o si se
  quiere conservar como red de seguridad de una operación de "higiene" en curso, moverlo **fuera
  del directorio del framework** (p. ej. a un `_cuarentena/` de ecosistema, o al directorio de
  scratch del operador) para que deje de compartir raíz con el plugin.

### D4 · `SKILL.md` de raíz se anuncia como "punto de entrada" sin serlo funcionalmente

- **Evidencia:** `README.md:1` dice *"Punto de entrada del agente: `SKILL.md` →
  `skills/auditar-informe/orquestador.md`"*; `CHANGELOG.md` lo repite. Pero STRUCT-004/006 son
  explícitos: en un plugin, la skill que el host reconoce vive en **`skills/<nombre>/SKILL.md`**
  — un `SKILL.md` en la **raíz** del plugin no está en esa ruta y no es lo que dispara la skill
  por lenguaje natural (eso ya lo hace, correctamente, `skills/auditar-informe/SKILL.md`) ni lo
  que registra el comando (`commands/auditar.md`). El `SKILL.md` de raíz, en la práctica, es un
  **segundo README** — más técnico (roster de tiers, política de fuentes, relación con el
  ecosistema) — con nombre y frontmatter de skill que nunca se ejecutan como tal.
- **Por qué importa:** STRUCT-004 pide que cada fichero de entrada tenga **su público y no
  compita** — agente (`commands/`+`skills/`), humano (`README.md`). Este fichero mezcla ambos
  roles bajo un nombre que promete ser lo que no es, y el propio `README.md` refuerza la
  confusión llamándolo "punto de entrada del agente".
- **Acción concreta (elegir una, no ambas):** (a) renombrarlo a algo que no choque con el
  vocabulario de skills (`ROSTER.md`, `DOCTRINA.md`, o fusionar su contenido único —roster de
  tiers, política de fuentes— dentro de `README.md`); o (b) si de verdad se quiere que funcione
  como skill, moverlo a `skills/auditorias-bi/SKILL.md` (o análogo) y podar drásticamente para
  cumplir el < 500 líneas de progressive disclosure de STRUCT-005. Cualquiera de las dos rompe
  la ambigüedad; dejarlo como está no.

### D5 · Doble fuente de verdad para los mismos 3 hooks

- **Evidencia:** `hooks/hooks.json` (nativo del plugin, usa `${CLAUDE_PLUGIN_ROOT}`) y
  `.claude/settings.json` (tracked en git, usa `$CLAUDE_PROJECT_DIR`) registran **los mismos
  tres hooks** (`hook_prohibiciones.py`, `hook_pruebas_commit.py`, `hook_validar_contrato.py`)
  sobre los mismos matchers (`Bash|Write|Edit|NotebookEdit` / `Write|Edit`).
- **Juicio:** no es duplicación de LÓGICA (llaman a los mismos scripts) y probablemente exista
  a propósito para que los hooks funcionen tanto si el repo se abre como proyecto suelto
  (`$CLAUDE_PROJECT_DIR`) como si se instala como plugin (`${CLAUDE_PLUGIN_ROOT}`) — un caso
  razonable de "dos superficies, un backend". Pero nadie lo declara así, y son dos ficheros que
  hay que recordar tocar a la vez si cambia un matcher o se añade un cuarto hook.
  Severidad baja; lo marco como drift silencioso menor, no como hallazgo urgente.
- **Acción concreta:** una línea de comentario (o en `README.md`) explicando por qué existen
  las dos wirings, para que la próxima persona no las trate como redundancia a borrar sin
  pensar dos veces.

---

## Desviaciones declaradas (y si son legítimas)

| Regla | Desviación (de `.canon/deviations.md`) | Juicio del curador |
|---|---|---|
| CANON-STRUCT-007 | `agents/cronista.md` es copia manual del agente transversal de `core/_transversal`, sincronizada a mano hasta que exista `magnos-core`. | **Legítima, en tránsito.** Tiene plan concreto (migrar cuando el plugin transversal exista) y no es una excusa — es exactamente el patrón correcto de "declarar mientras no se puede resolver aún". |
| CANON-PROC-001 | Telemetría compartida por copia, no desde `core/` (CAS-12, deuda de ecosistema). | **Legítima como alcance** (no es un problema que un solo framework pueda resolver), **pero incompleta como diagnóstico:** el mecanismo real que usan `orquestador.md`/`RUNBOOK.md` es una ruta relativa "hermana" (`../core/telemetria/telemetria.py`), que es precisamente el patrón que **CANON-STRUCT-007 v2.0** declara muerto para un plugin instalado (*"Installed plugins cannot reference files outside their directory"*). Recomiendo añadir `CANON-STRUCT-007` a esta misma fila (no crear una nueva) para que el plan de resolución incluya explícitamente cambiar el mecanismo de consumo (dependency/symlink/MCP), no solo "esperar a que `core/` esté listo". |
| *(sin código, ADR-015 modo nube)* | La descarga de `getDefinition` en modo nube la hace el orquestador (LLM) directamente vía MCP, no un script — único paso no-determinista de la recogida. El propio fichero pide: *"Pendiente que el Curador le asigne código al auditar este framework."* | **Código asignado: CANON-QUAL-001** (determinismo primero), con su corolario en **CANON-STRUCT-010** (lo calculable es una rutina, no un agente). **Legítima y bien argumentada como está declarada:** es de solo lectura, se materializa a disco de inmediato (`descargar-pbir.py`) y el resto del pipeline vuelve a ser determinista; el volumen de auditorías en nube hoy es bajo. El propio plan de salida (llamada REST directa con service principal) es correcto: convertiría el paso en una rutina real. Mantener declarada hasta que el volumen lo justifique. |

---

## Reglas no evaluables y por qué

- **CANON-QUAL-004** (validador oficial): la resolución declarada depende de un candado
  **global** provisto por el plugin `magnos-core`, que vive fuera de `auditorias-bi` y fuera
  del alcance de "solo lectura sobre el framework auditado" de esta auditoría puntual. Acepto
  la declaración (es específica: nombra el mecanismo y el plugin que lo provee) pero no la
  re-verifico aquí — sería objeto de una auditoría del propio `magnos-core`.
- **BEHAV-001 en ejecución real** (¿se sigue el protocolo en corridas reales, no solo en
  doctrina?): solo auditable revisando telemetría de corridas pasadas con escaladas por fallo
  repetido, que no forma parte de este repo (vive en los logs de proyecto, fuera de git por
  diseño). La doctrina está completa y correcta (ver Scorecard); su cumplimiento en vivo queda
  fuera del alcance estático de esta auditoría.

---

## Candidatas a casuística (señal ascendente)

- **C1 · El Canon no legisla cuándo/cómo se archiva un documento de doctrina superado.**
  `docs/METODOLOGIA_AUDITORIA_TECNICA_POWERBI.md` (v1, 1.925 líneas) y su tombstone
  `.v1.2.bak.md` muestran dos intentos distintos de resolver esto (dejarlo con nota de
  actualización al principio; luego un tombstone de 3 líneas) y ninguno de los dos evitó que
  el fichero grande siguiera viviendo íntegro en `docs/`. El ecosistema ya tiene un patrón
  (`_cuarentena/`, usado en `magnos-bi/_cuarentena/2026-08-04-colapso-doble-folder/`) pero el
  Canon no lo menciona como mecanismo estándar para "doctrina de framework retirada por
  refactor" (solo aparece en el control de versiones del propio `CANON.md`, v1.2, como
  convención de "lo deprecado"). Propongo ratificar `_cuarentena/` (o un tombstone de una sola
  línea sin conservar el cuerpo, apoyándose en que el histórico ya vive en git) como el
  mecanismo canónico, en vez de dejarlo a criterio de cada framework.
- **C2 · Nombre del campo de fallback en rutinas: `escalation:` vs `fallback:`.**
  STRUCT-010 sugiere literalmente el nombre `fallback: <tier>` para una "rutina con respaldo
  agéntico". `auditorias-bi` usa `escalation:` uniformemente en agentes y rutinas (ambos
  correctos semánticamente, pero sin distinguir por nombre de campo la especie que declara la
  escalada). Es un caso menor, pero si aparece en un segundo framework valdría la pena que el
  Canon zanje si `fallback:` es prescriptivo o solo un ejemplo del glosario.
- **C3 · `_higiene-backup/`-style: snapshots locales de seguridad que el Canon no contempla.**
  El patrón de crear una carpeta `_algo-backup/` gitignored antes de una operación de limpieza
  parece razonable como red de seguridad humana, pero STRUCT-006/CAS-23 ya establecieron que
  `.gitignore` no protege del empaquetado. Ningún ID del Canon dice hoy "las carpetas de
  respaldo local van fuera del árbol del plugin, nunca dentro aunque estén gitignoradas" —
  sería una cláusula barata de añadir a STRUCT-009 o STRUCT-006 dado que ya hay dos casos
  reales (el 916 MB de CAS-23 y este de 312 KB).

---

## Recomendaciones priorizadas (máx 5)

1. **[D3] Borrar o sacar `_higiene-backup/` de la raíz del framework.** Es el único hallazgo
   con riesgo de coste real (empaquetado, precedente CAS-23) en vez de solo ruido documental.
   Acción de un comando; cero impacto funcional porque está gitignored (nada lo referencia).
2. **[Foco 1] Archivar `docs/METODOLOGIA_AUDITORIA_TECNICA_POWERBI.md` + su `.bak.md`.**
   Retargetear la única referencia viva (`agents/diagnosticador.md:15`) a
   `docs/ACERCA_DE_ESTA_AUDITORIA.md` o eliminar el paréntesis. El contenido que seguía siendo
   válido ya se extrajo hoy a `docs/BPA_Rules_ES.json`; lo demás está duplicado o describe un
   flujo retirado con datos internamente inconsistentes (cita un `report.py` que no existe).
3. **[D1+D2] Barrido de nomenclatura retirada y de la referencia a `reglas-dax.jsonl`.**
   Solo toca campos `description` de 8 `contratos/*.schema.json`, `_molde/ESTADO.md`,
   `langgraph/`, `README.md` y `contratos/README.md` — cero riesgo de romper validación de
   contratos (la estructura no cambia). Cierra la brecha entre lo que `.canon/deviations.md`
   declara "✅ resuelto" y lo que el repo dice de verdad.
4. **[Foco 2] Consolidar `commands/auditar.md` ↔ `skills/auditar-informe/SKILL.md`.**
   Elegir uno como fuente completa (recomendado: la skill, por ser la puerta principal según
   STRUCT-006) y dejar el otro como puntero de una línea, en vez de mantener dos redacciones
   independientes de "modo local/nube" y "principios innegociables".
5. **[D4] Resolver la ambigüedad del `SKILL.md` de raíz.** Renombrarlo (p. ej. a `ROSTER.md`)
   o moverlo a `skills/<nombre>/SKILL.md` si de verdad debe invocarse como skill — y dejar de
   llamarlo "punto de entrada del agente" en `README.md`/`CHANGELOG.md` si se opta por lo
   primero.

---

*Emitido por el Curador · solo-lectura sobre el framework auditado · Canon v2.0 · verificador
determinista (`verificar_conformidad.py`, 15/15 conforme) + juicio documentado con evidencia
citada.*
