# CASUISTICAS — banco de experiencia del ecosistema

> **Qué es esto.** El registro de los **casos reales** de los que se destilaron los
> principios generales del [`CANON.md`](CANON.md). Aquí SÍ se documenta lo específico:
> frameworks concretos, rutas, parámetros exactos, lo que pasó de verdad.
>
> **No viaja con el Canon.** El `CANON.md` es general y portable; este fichero es la
> materia prima local. Relación: **casuística → destilación → principio general**. Cada
> entrada tiene un ID `CAS-xx` al que las reglas del Canon apuntan con `Procede de:`.
>
> **Cómo crece.** Cuando un framework descubre algo por necesidad (un bug, una trampa, un
> patrón que funciona), se anota aquí como caso. Si el caso se repite o generaliza, se
> **destila** en una regla del Canon (o refina una existente).

## Ciclo de vida de una casuística

`CASUISTICAS` recoge los casos de los distintos fm y **sugiere** institucionalizarlos; el
Canon (la constitución) **dispone**. La promoción es acto deliberado, no automático: el
framework propone, el Canon ratifica. Cada caso declara su **`Estado:`** en ese circuito:

- **`candidata`** — propone una regla nueva; **pendiente de ratificar** en el Canon. *(Aquí
  aterriza el drift declarado y repetido en varios fm — la señal de regla faltante.)*
- **`destilada`** — ya institucionalizada → apunta a la regla del Canon (`CANON-xxx`).
- **`local`** — se queda como caso de su framework; no generaliza (no toca el Canon).
- **`rechazada`** — evaluada y **no** elevada, con motivo *(para no re-proponerla en bucle)*.

Transiciones: `candidata → (ratifica) destilada` · `candidata → (rechaza) local | rechazada`.
El Curador audita el circuito (p.ej. "¿hay candidatas repetidas sin resolver?").

---

## CAS-01 — «Sonda Mínima»: bisección cuando el error persiste y los gates están en verde
**Estado:** destilada → CANON-BEHAV-001
**Origen:** `pbi-stack/normas/patrones.md` → **P66** (nombre oficial de Magnos), método con
el que se halló P65.

**Texto literal a conservar (no reconstruir de memoria):**
> **P66 · «SONDA MÍNIMA» — protocolo de bisección cuando un error persiste y los gates
> están en verde.** *DISPARADOR (regla dura):* al **TERCER intento fallido** de corregir el
> MISMO síntoma — o a la SEGUNDA sonda P60 en ROTO sin ningún validador en rojo — queda
> PROHIBIDO seguir reintentando o teorizando: se entra en Sonda Mínima y cada intento se
> registra en telemetría con `--intento`. El protocolo, un solo factor por ciclo
> cerrar→purgar(P57)→abrir→sonda(P60): **(1) Aislar el archivo** — quitar visuales por
> mitades hasta que el estado SANO/ROTO discrimine UN visual; si dos archivos están
> contaminados, el "bueno conocido" también falla acompañado, cada prueba varía UN factor.
> **(2) Exonerar el contenido** — sonda mínima con el MISMO visualType: spec trivial →
> +transforms → +proyecciones reales → +spec real completo → +tamaño/posición reales →
> +visualContainerObjects reales; cada escalón que pasa exonera esa pieza. **(3) Lo que
> quede es el culpable** — cuando la sonda es estructuralmente idéntica al visual que falla
> y carga, la diferencia restante ES la causa; el diff final debe ser del árbol COMPLETO de
> claves. **(4) Institucionalizar** — la clave/estructura culpable va al candado del
> catálogo correspondiente (P62) y el caso a patrones.md; una bisección que no deja candado
> se repetirá. *Controles:* re-verificar el estado SANO de control a mitad de bisección;
> consultar la DMV `$SYSTEM.DISCOVER_COMMANDS` en ROTO (motor ocioso = fallo de documento,
> consulta colgada = fallo de datos). *Coste real del caso P65: 11 ciclos ≈ 25 min.*

Complementos operativos: **P60** (sonda de salud tras cada apertura/reload) y **P57** (purga
de AutoRecovery). El caso P65 que lo originó: `sortDefinition` en un visual Deneb tumbaba el
reporte entero sin dejar Frown ni rastro.

---

## CAS-02 — El motor duplicado dentro del caso
**Estado:** destilada → CANON-STRUCT-003
**Origen:** `S103/01-cognos-to-pbi-agent` es una **copia embebida** de
`Framework_Cognos2PBI/01-cognos-to-pbi-agent`. Cada caso de migración se llevó su fotocopia
del motor → divergen sin decisión consciente.

## CAS-03 — Motor y casos mezclados en un mismo repo
**Estado:** destilada → CANON-STRUCT-003
**Origen:** `requerimientos/` contiene el engine **y** los casos cerrados `2026-07_*`. Debe
partirse: engine a `frameworks/`, casos a un repo de archivo.

## CAS-04 — Puntero vs inline en la definición generada
**Estado:** destilada → CANON-STRUCT-001, CANON-STRUCT-002
**Origen:** los dos fleets compilan `.claude/agents/` desde una fuente única con
`generar_subagentes.py`. `pbi-stack` emite un **stub-puntero** ("lee tus instrucciones en
`…/03_agentes/NN.md`"); `odoo-req` emite **inline** (preámbulo + doctrina completa). Fuente
única ya cumplida por ambos (STRUCT-001); inline gana por fiabilidad de entrega (STRUCT-002,
migrar el puntero de pbi-stack). El stub de pbi-stack declara él mismo el motivo anti-deriva
("la única fuente de verdad es el `.md` del framework").

## CAS-05 — Divergencia de nomenclatura de agentes
**Estado:** destilada → CANON-FORM-001, CANON-FORM-002
**Origen:** orquestador = `00_orquestador` (S103, odoo-req, pbi-stack) vs `A0_orquestador`
(AuditoriasBI); `inventariador` = `04` en pbi-stack pero `02` en odoo-req; normas =
`MIGRATION_PATTERNS.md` (~40 "Patrón NN") vs `patrones.md` (P01–P16).

## CAS-06 — La capa `.claude/agents/` ya convergió con prefijo
**Estado:** destilada → CANON-FORM-002
**Origen:** las definiciones generadas usan `{prefijo}-{NN}-{funcion-kebab}`: `cog-`, `req-`,
`aud-`, `odoo-`. Es el patrón ya realizado, con prefijo de proyecto.

## CAS-07 — Divergencia del punto de entrada
**Estado:** destilada → CANON-STRUCT-004
**Origen:** tabla de enrutado de `AI_BI/CLAUDE.md` — se entra por `CLAUDE.md`
(Cognos2PBI/requerimientos/odoo-req), por `SKILL.md` (AuditoriasBI) o por `README.md`
(pbi-stack); AuditoriasBI y pbi-stack no tienen `CLAUDE.md` a nivel raíz.

## CAS-08 — El RAG compartido: `pbi-core`
**Estado:** destilada → CANON-STRUCT-005
**Origen:** `pbi-core` = base de conocimiento consumible por RAG (Cognos2PBI · pbi-stack ·
AuditoriasBI). **1.996 reglas** en `reglas/*.jsonl` (fuente de verdad versionable, 4
dominios), índice **ChromaDB** embebido regenerable (gitignored), servidor MCP
`reglas_bi_mcp.py` (`buscar_reglas`/`estado_reglas`), embedder por dominio. Copyright:
reglas parafraseadas de libros protegidos, PDFs nunca versionados, repo privado. Deriva
detectada: `pbi-stack/conocimiento` **duplica** reglas de pbi-core.

## CAS-09 — Hooks bloqueantes y gate G0
**Estado:** destilada → CANON-QUAL-003
**Origen:** `odoo-req` impone por **hooks** que bloquean (`addons-prod/` solo-lectura,
producción intocable, "no código sin inventario", contrato inmutable) + gate `G0`
(`validar_pipeline.py`, veredictos VERDE/PARCIAL/RECHAZADO). `pbi-stack` tiene candados por
patrón (`validar_instancia_p49.py`). Motivo vivido: `pylint-odoo` dio 9,38/10 con un fallo
de seguridad y otro de rendimiento dentro — lo estático no basta.

## CAS-10 — Documentar el patrón en el momento, no al cierre
**Estado:** destilada → CANON-QUAL-002
**Origen:** `pbi-stack/normas/patrones.md` R0 «REGLA MADRE» — documentar cada fix
*inmediatamente*, con el detalle fresco; batchear al cierre pierde matices (aprendido en
vivo: los patrones batcheados tuvieron que reconstruirse y se escaparon detalles). El agente
`10_auditor_proceso` verifica que todo fix reciente tenga su patrón.

## CAS-11 — Tier por agente y escalada (ADR-001)
**Estado:** destilada → CANON-BEHAV-002, CANON-PROC-002
**Origen:** `ADR-001` presente en los 4 fleets (`decisiones/ADR-001-*`). Escalera
Haiku→Sonnet→Opus, `MAX_INTENTOS_POR_PELDAÑO=1`, parada + gate humano si el tope falla;
toda escalada al log de estado.

## CAS-12 — Telemetría triplicada
**Estado:** destilada → CANON-PROC-001
**Origen:** el motor de telemetría vive copiado en `AI_BI/telemetria/`,
`requerimientos/telemetria/` y `odoo-req/telemetria/`; `telemetria.py` + `generar_*.py`
duplicados por repo. Corolario: debe ser herramienta única de `core/` (STRUCT-001).

## CAS-13 — Empaquetado como plugin de Claude Code
**Estado:** destilada → **CANON-STRUCT-006** (ratificada 2026-08-01: *todo framework es un
plugin de Claude Code*); refina también CANON-FORM-002.
**Origen:** un marketplace de plugins de cliente (`.claude-plugin/marketplace.json`); dentro,
un maquetador corporativo empaquetado como **plugin**
nativo (`plugin.json`, `agents/`, `commands/`, `skills/`). Sus agentes ya cumplen FORM-001
(`extractor-contenido`, `maquetador`, `verificador`, `auditor`, sin ordinal) y el **namespace
del plugin provee el prefijo** de FORM-002 gratis. Vive en carpeta SharePoint y sin git (doble
riesgo).

## CAS-14 — Determinismo primero
**Estado:** destilada → CANON-QUAL-001
**Origen:** regla transversal de `AI_BI/CLAUDE.md`; gates `G0` con validadores en pbi-stack
y odoo-req; el caso pylint 9,38/10 con defectos dentro (ver CAS-09).

## CAS-15 — Contratos-como-frontera, contrato congelado
**Estado:** destilada → CANON-CONTR-001
**Origen:** `contratos/*.schema.json` en pbi-stack, Cognos2PBI, AuditoriasBI, odoo-req; P16
de odoo-req ("Contrato aprobado = inmutable", `frozen.json`, descongelar = acto humano).

## CAS-16 — Mapeo actual rol → framework (materia prima de FORM-002)
**Estado:** destilada → CANON-FORM-002 (material de apoyo del vocabulario)

| Rol canónico | Cognos2PBI | AuditoriasBI | pbi-stack | odoo-req |
|---|---|---|---|---|
| orquestador | 00_orquestador | A0_orquestador | 00_orquestador | 00_orquestador |
| arquitecto | 01_arquitecto_paquete | — | — | — |
| extractor | 02_extractor_semantico · 03_extractor_visual | — | 01_extractor_requisitos · 02_extractor_mockup | — |
| descubridor | — | A1_descubridor | 03_descubridor_modelo | — |
| inventariador | — | A2_inventariador_visuales | 04_inventariador | 02_inventariador |
| mapeador | — | — | 05_mapeador | 03_mapeador |
| clasificador | 05_clasificador | — | — | — |
| contador | 04_contador_filas | — | — | — |
| capturador | — | A3_capturador_queries | — | — |
| ejecutor | — | A4_ejecutor_trace | — | — |
| parser | — | A5_parser_senales | — | — |
| constructor | 06_tablas_simples · 07_tablas_complejas · 08_medidas_dax · 09_relaciones | — | 06_medidas_dax · 07_visuales | 04_constructor_py · 05_constructor_owl |
| migrador | 10_migrador_visual | — | — | — |
| diagnosticador | — | A6_diagnosticador | — | — |
| redactor | — | A6r_redactor | — | — |
| verificador | 11_verificador_semantico · 13_verificador_final | A6v_verificador | 08_verificador_qa | 06_verificador |
| corrector | 12_corrector | — | 09_corrector | 07_corrector |
| auditor | 14_auditor_proceso | A7_auditor_config · A8_auditor_modelo · A9_auditor_refresh | 10_auditor_proceso | 08_auditor_proceso |
| pulidor | — | — | 11_qa_visual_render | 09_pulidor_visual |

## CAS-17 — El motor constructor-PBI es compartido entre fuentes (patrón compilador)
**Estado:** destilada → **CANON-STRUCT-008** (ratificada 2026-08-02, con su cláusula
anti-abstracción-prematura dentro).
**Origen:** `pbi-stack` (fuente = requisito Word+mockup) y `Cognos2PBI` **Fase 2** (fuente =
metadata Cognos de la Fase 1) convergen en el mismo back-end: *construir modelo semántico +
informe PBI desde una especificación estructurada, verificar, corregir*. Evidencia del
solape en los espinazos (ver CAS-16): `medidas_dax` se llama **igual** en ambos; también
coinciden `relaciones`/`tablas` (construcción de modelo), `corrector`, `verificador`,
`auditor`. **Núcleo fuerte:** el constructor del modelo semántico (TMDL) + el sustrato PBIR
(catálogo de sintaxis, validadores, sonda, hooks). **Costura:** la capa de informe difiere —
`pbi-stack` diseña desde mockup, `Cognos2PBI` migra visuales existentes (`migrador_visual`).
**Palanca:** el **contrato** es el IR; hoy difieren (`inventario`/`mapeo` vs
`arquitectura_paquete`) — convergerlos unifica el back-end. Patrón compilador: front-ends
(adaptadores de fuente) → contrato/IR → back-end compartido. Regla de oro: **alinear primero
(refactor de conformidad), extraer el núcleo después** (evitar abstracción prematura).

## CAS-19 — El validador propio miraba la superficie; el oficial cazó el bug silencioso
**Estado:** destilada → **CANON-QUAL-004** (refina QUAL-001)
**Origen:** al convertir `pbi-stack` a plugin, `claude plugin validate` (el validador oficial
de la plataforma) reportó: *"YAML frontmatter failed to parse… At runtime this agent loads
with **empty metadata** (all frontmatter fields silently dropped)"*.

**Causa:** una `description` que contiene `": "` (dos puntos + espacio) dentro de un escalar
YAML **sin comillas** rompe el parseo del frontmatter. El fichero es un `.md` válido, el
texto se lee perfectamente, y el agente **carga sin metadata** — se pierde el `model:` (el
tier del ADR-001) **sin que nadie avise**. Mismo patrón en un `argument-hint` que empezaba
por `[`: YAML lo interpretaba como secuencia de flujo y fallaba.

**Alcance:** 3 agentes afectados (`04-inventariador`, `05-mapeador`, `11-qa-visual-render`)
en **los tres destinos** (agents/ del plugin y `.claude/agents` de dos repos). Bug
**pre-existente**, no introducido por el refactor: llevaban tiempo corriendo sin su tier —
justo la avería que el generador existía para evitar.

**Por qué no lo cazó el generador:** su autocomprobación verificaba *"¿están las claves
`name`/`description`/`model`?"* y *"¿está el frontmatter sin sangrar?"* — comprobaciones de
**superficie**. Nunca intentó **parsear el YAML**, que es la operación que el runtime hace de
verdad. Una comprobación que no ejecuta la misma operación que el consumidor no es un
candado, es una ilusión de candado.

**Fix:** `yaml_escalar()` en `generar_subagentes.py` entrecomilla siempre la `description`
(escapando `\` y `"`) en los dos modos; la autocomprobación ahora **rechaza** cualquier valor
sin comillas que contenga `": "`. Verificado: `claude plugin validate` → *Validation passed*.

**Lección destilada:** cuando la plataforma ofrece un **validador oficial**, ese es el gate —
no un check casero que aproxima. Y un validador debe **ejecutar la misma operación que el
consumidor** (parsear), no inspeccionar su forma.

## CAS-20 — Un `CLAUDE.md` en la raíz de un plugin no se auto-carga
**Estado:** destilada → corrige **CANON-STRUCT-004**
**Origen:** al validar `cognos-pbi` como plugin, el validador oficial avisó: *"CLAUDE.md at
the plugin root is not loaded as project context. To ship context with your plugin, use a
skill (skills/<name>/SKILL.md) instead."*

**Conflicto que destapó:** STRUCT-004 exigía `CLAUDE.md` como punto de entrada del agente
(MUST), pero STRUCT-006 obliga a empaquetar como plugin — **y en un plugin ese fichero no se
carga**. Las dos reglas del Canon se contradecían: cumplir una rompía la otra en silencio (el
framework habría quedado sin su contexto de entrada creyendo que lo tenía).

**Resolución:** el punto de entrada del agente depende del empaquetado — `commands/` +
`skills/` en un plugin, `CLAUDE.md` en un repo suelto. Un `CLAUDE.md` de raíz sigue siendo
válido como **documento referenciado explícitamente** desde el comando
(`${CLAUDE_PLUGIN_ROOT}/CLAUDE.md`), que es como quedó `cognos-pbi`; lo que no vale es darlo
por auto-cargado.

**Lección:** una regla del Canon puede ser correcta en abstracto y **falsa contra la
plataforma**. Aplicarla de verdad —y pasar el validador oficial (QUAL-004)— es lo que lo
revela. Segunda regla corregida por el propio refactor, después de CAS-19.

## CAS-22 — El bug del frontmatter era SISTÉMICO: dos generadores independientes cayeron igual
**Estado:** destilada → refuerza **CANON-QUAL-004**
**Origen:** el mismo fallo de CAS-19 (descripción con `": "` sin comillas → frontmatter que
no parsea → agente con **metadata vacía**) apareció **también** en el generador de otro
framework, escrito por separado y con otro diseño. Allí afectaba a **8 de 8 agentes**, y lo
que se perdía era aún más grave: además del `model` (tier), el `tools` — es decir el **radio
de daño** del agente, su única mitigación real de que un agente con `Bash` escriba sin pasar
por los hooks.

**Por qué importa:** no fue un descuido puntual de un script. **Dos autores/momentos
distintos produjeron el mismo defecto**, porque generar YAML por interpolación de cadenas
sin escapar es una trampa estructural: funciona hasta que un texto lleva `": "`, y entonces
falla **en silencio**. Ninguna de las dos autocomprobaciones caseras lo vio.

**Lección destilada:** un defecto que aparece en implementaciones independientes no se
arregla caso por caso — indica que **falta un candado transversal**. Refuerza QUAL-004 (el
validador oficial es el gate) y apunta a `core/`: si el generador fuera una herramienta
compartida (STRUCT-001), el fix habría sido uno, no dos.

## CAS-21 — La copia embebida del motor la ordena el propio orquestador
**Estado:** destilada → enmienda a **CANON-STRUCT-003** (ratificada 2026-08-02: el Curador
busca la instrucción que ordena la copia, no solo sus síntomas). Fix aplicado: el PASO 0 del
orquestador de cognos-pbi ya no copia el kit — escribe el manifiesto del caso.
**Origen:** el PASO 0 de `00_orquestador.md` de cognos-pbi instruye literalmente *"copia el
kit completo (normas, 03_Agentes, contratos, decisiones, scripts, configurador,
referencias)"* al workspace del proyecto. **Ese es el mecanismo** que produjo la copia
embebida de S103 (CAS-02): no fue un descuido, estaba en el diseño.

**Por qué existía:** sin empaquetado, la única forma de que un caso tuviera el motor a mano
era copiarlo. Con el motor como **plugin instalado y versionado** (STRUCT-006) la copia deja
de tener sentido: el caso referencia la versión.

**Pendiente:** actualizar el PASO 0 del orquestador para que no copie el kit. No se tocó en
este refactor por disciplina de *un factor por ciclo* — cambia comportamiento en runtime.

**Lección destilada:** cuando un anti-patrón aparece en varios sitios, conviene buscar la
**instrucción que lo ordena** antes de limpiar sus copias una por una. Los síntomas se
repiten mientras la causa siga escrita.

## CAS-23 — Violar STRUCT-003 cuesta 916 MB: el empaquetado hace visible la mezcla motor/entorno
**Estado:** destilada → refuerza **CANON-STRUCT-003** con su coste concreto
**Origen:** al empaquetar como plugin un framework cuyo repo mezcla **motor** (la lógica) con
**entorno y casos** (código de terceros espejado, backups, módulos, expedientes), el paquete
instalado pesó **916 MB**. La lógica real ocupa un par de MB: el resto es entorno que no
tiene por qué viajar.

**Por qué pasa:** el instalador copia el árbol del plugin (excluye `.git`, pero **no respeta
`.gitignore`**). Todo lo que comparta raíz con el motor entra en el paquete — aunque el repo
lo ignore para git.

**Lo que demuestra:** `CANON-STRUCT-003` (motor y caso en repos distintos) no es higiene
estética. Mientras el motor no está empaquetado, mezclarlo con su entorno **no duele**: el
coste está latente. El empaquetado lo hace visible y medible de golpe. **El empaquetado es
un revelador de deuda estructural.**

**Resolución hacia adelante:** separar el motor (`framework/`) de su entorno para que el
plugin empaquete solo lógica. Mientras tanto queda **declarado**: el plugin funciona
correctamente (agentes, comando, hooks y rutas verificados), solo pesa de más.

**Lección destilada:** una regla que "no molesta" puede estar acumulando coste invisible.
Empaquetar, publicar o instalar son operaciones que **cobran de golpe** esa deuda — y por eso
son buenos tests de arquitectura, no solo pasos de entrega.

## CAS-24 — Las normas de plataforma copiadas a mano derivan en silencio (y el hueco duele)
**Estado:** destilada → **CANON-STRUCT-007**
**Origen:** primer informe del Curador (auditorias-bi, 2026-08-02). El framework de
auditoría tenía `normas/patrones.md` como **copia manual** del de pbi-stack (marcada "NO
editar aquí"), **sin declarar** en su canal de desviaciones. La copia se quedó congelada en
el patrón P24 mientras el original siguió creciendo — así que el protocolo de bisección
(«Sonda Mínima», P66) **nunca llegó**: la deriva de la copia causó directamente la ausencia
de un protocolo obligatorio entero. Cuarto caso del mismo patrón (telemetría triplicada,
generador duplicado, candado en un solo fm) → se generalizó en regla: *recurso transversal
= fuente única; se consume, no se copia*.

## CAS-25 — ¿Un corpus de conocimiento con un solo consumidor debe centralizarse?
**Estado:** **rechazada** (2026-08-02) — primera candidata rechazada del ciclo de vida.
**Origen:** primer informe del Curador. Al evaluar las copias de conocimiento de
auditorias-bi, surgió la duda: si un corpus lo consume UN solo framework, ¿obliga la regla
del RAG compartido a centralizarlo?
**Motivo del rechazo:** el caso concreto que la originó no existe — el contenido en
cuestión (las reglas de storytelling) **ya vive** dentro de la colección viz de la fuente
central; era una copia a nivel de contenido, no un corpus exclusivo. Sin un caso real de
corpus genuinamente mono-consumidor, legislar sería doctrina especulativa. **Se re-propone
si aparece uno de verdad.** Subproducto ratificado: la verificación de copias se hace a
nivel de CONTENIDO, no de fichero (enmienda a la regla del RAG compartido).

## CAS-26 — Usábamos el 40% del formato del host (y la puerta principal era otra)
**Estado:** destilada → **CANON-PROC-003** (revisión periódica de la spec del host) y
**CANON-STRUCT-006** (cláusula: la skill es la puerta principal; commands es legacy).
**Origen:** Magnos preguntó por qué sus soluciones no tenían skills; la investigación de la
doc oficial (2026-08-02) reveló: (a) los SKILL.md existían pero en rutas que el runtime NO
carga — funcionaban como doctrina interna sin saberlo; (b) `commands/` está marcado LEGACY
en la doc — la puerta que creíamos principal era la secundaria; (c) el formato ofrece mucho
más de lo usado: ~25 eventos de hooks (usábamos 2), hooks tipo prompt/agent, .mcp.json por
plugin, tools por agente, userConfig, context:fork, tags de release…
**Lección destilada:** la plataforma anfitriona evoluciona más rápido que la doctrina
propia; sin una revisión periódica de su spec, se construye a mano lo que el host ya regala
— o peor, se construye sobre lo deprecado. Candidata: revisión de la spec del host como
tarea recurrente del Curador (¿trimestral?).

## CAS-27 — La capacidad "construir desde cero" existía y estaba probada, pero no sistematizada
**Estado:** destilada → **CANON-FORM-002 (corolario: mecanismo ≠ agente)** para la pregunta
"¿agente dedicado o tarea de uno existente?" (respuesta: MODO de los constructores, no agente
nuevo); y → **CANON-STRUCT-008** (motor compartido) para dónde vive el scaffolder. La
*ejecución* —extraer `_scaffold/gen_*.py` al motor/back-end compartido, parametrizado y con
rutas relativas— queda como obra pendiente, no como regla.
**Origen:** Magnos pidió que el motor de requerimientos ofrezca construir el PBIP desde cero
cuando no hay Desktop destino. Verificación del caso `pbi-stack.control-documental-sgc`
(2026-07-14): **el agente SÍ lo hizo** — `_scaffold/gen_modelo.py`+`gen_datos_ejemplo.py`+
`gen_reporte.py` generaron `.SemanticModel` (TMDL, estrella) + `.Report` (PBIR) desde cero,
gate G0 en verde, en modo demo con datos inline. PERO: (a) los scripts viven en el CASO, no
en el motor — se re-improvisarían en el siguiente; (b) `gen_modelo.py` tenía la ruta raíz
HARDCODEADA (`AI_BI/…`), el antipatrón de siempre.
**Matiz doctrinal aclarado:** la regla "no escribir TMDL en disco sin Desktop" (ADR-004)
aplica a MODIFICAR un modelo vivo (Desktop lo pisa al guardar) — NO a CREAR uno que aún no
existe (no hay nada vivo que pisar). Ese es el "bootstrap sin Desktop" que la propia doctrina
permite, con el marcador `PERMITIR_TMDL_DISCO` que crea el humano.
**Lección destilada:** distinguir *modificar* de *crear* en las reglas de plataforma; y
promover al motor la capacidad que un caso demostró (con rutas relativas), en vez de dejarla
como scaffold huérfano por caso. Pendiente: extraer `_scaffold/gen_*.py` a un scaffolder del
motor (`scripts/`), parametrizado y sin rutas absolutas.

## CAS-28 — El rename como detector de rutas absolutas muertas (enforcement en silencio)
**Estado:** destilada → **CANON-STRUCT-009** (cero rutas absolutas en artefactos vivos)
**Origen:** el rename del ecosistema (`AI_BI`→`magnos-bi`) y de sus carpetas destapó rutas
absolutas hardcodeadas en media docena de sitios, TODAS latentes hasta que algo se movió:
`embedders.py` (config que consume el MCP en runtime) con la raíz clavada; los **3 hooks de
auditorias-bi** apuntando a la carpeta vieja → quedaron MUERTOS, es decir el enforcement
**desactivado en silencio** (sin error, los candados simplemente dejaron de disparar); el
comando `/reset-intento`; los punteros de requerimientos; una referencia relativa muerta en
`telemetria.py`. El barrido de verificación (6 auditores) confirmó cero funcionales tras
arreglarlas. **Lección destilada:** una ruta absoluta es deuda que no molesta hasta que algo
se mueve; renombrar/mover/empaquetar/instalar la cobran de golpe. Y una ruta muerta EN UN
HOOK es lo peor: quita el candado sin avisar. Refuerza y complementa el coste medido de
CAS-23 (los 916 MB del empaquetado).

## CAS-29 — Estándar de hooks: el saludo invisible, el emoji asesino y el cd que no disparaba
**Estado:** destilada → **CANON-QUAL-003** (cláusula "estándar de hook")
**Origen:** montar el hook de bienvenida del ecosistema destapó, uno tras otro, tres modos
de fallo silencioso de los hooks en Claude Code + Windows: (a) el stdout plano de
SessionStart **alimenta el contexto del agente pero NO se ve en pantalla** — el humano no
recibía saludo aunque el agente sí; se arregla emitiendo JSON con `systemMessage`; (b) al
meter un emoji, el hook **murió** porque Windows arranca en cp1252 (hay que forzar UTF-8 en
stdio — la misma trampa ya vista con `claude.CMD` y con los JSON acentuados); (c) SessionStart
solo dispara al ARRANCAR: un `cd` posterior al ecosistema no relanzaba nada → se cableó
también `CwdChanged`, leyendo el cwd del payload del evento. **Lección destilada:** un hook
tiene cuatro obligaciones no obvias — UTF-8 en stdio, salida al humano por `systemMessage`,
auto-limitarse a su ámbito, y ser fallo-seguro. Todas descubiertas probando como usuario real.

## CAS-30 — El primer recién nacido del Canon expuso un hueco: ¿cuándo dos objetos próximos son dos agentes?
**Estado:** destilada → **CANON-FORM-002 (corolario: condición de escisión)**, ratificada
2026-08-02: dos agentes del mismo rol se escinden si difieren en tools/artefacto/candados;
el discriminador ya es MUST (BEHAV-003). Resuelve también el eje del calificador (el nombre
apunta al eje saliente — capa, artefacto, tecnología o fuente).
**Origen:** `fabric-stack`, primer motor construido DESDE el Canon (circuito descendente,
2026-08-02). Tanto el constructor como el Curador chocaron con la misma ambigüedad:
`constructor-bronze` vs `constructor-silver` comparten rol (transformación Spark en el
Lakehouse) y difieren solo por la **capa**. El corolario de FORM-002 distingue *mecanismo*
(un modo, no agente nuevo) de *objeto* (`constructor-{qué}` sí admite agentes distintos) —
pero **no da criterio** para cuándo dos objetos tan próximos (dos capas del mismo motor)
deben ser **dos agentes** o **un agente con parámetro `capa`**.

**Resolución del Curador (más fuerte que la del constructor):** el argumento "son capas
distintas = el qué" es débil y circular. El de verdad: los dos agentes divergen en **tres
ejes**, y unificarlos violaría reglas ya MUST — (a) **radio de daño** (bronze lleva
`postgres.query`, silver no; unificar ensancharía el radio en corridas Silver, prohibido por
BEHAV-003); (b) **tipo de artefacto** (bronze emite pipelines, silver notebooks); (c)
**candados disjuntos** (patrones distintos). Regla propuesta: *dos agentes del mismo rol se
escinden si difieren en tools/radio de daño, tipo de artefacto o candados; se unifican solo
si coinciden los tres.* Lo elegante: **el test ya está latente en el Canon — BEHAV-003 es el
discriminador** — solo falta conectarlo a la pregunta agente-vs-modo.

**Segunda ambigüedad hermana:** el Canon ejemplifica `constructor-{qué}` por **artefacto**
(`constructor-py`/`owl`/`tablas`), pero fabric-stack calificó por **capa** (bronze/silver/
gold). El Canon **no adjudica el eje del calificador** (fase/capa vs artefacto). Pendiente de
ratificar.

**Lección:** el circuito descendente cumplió su promesa doble — nació un motor conforme (11/0
drift) Y el nacimiento **destapó un hueco real del Canon** que la arqueología no había visto.
La constitución aprende construyendo, no solo mirando atrás.

## CAS-18 — Nomenclatura divergente de frameworks
**Estado:** destilada → CANON-FORM-003
**Origen:** el mismo framework aparece con nombres inconsistentes: `Framework_Cognos2PBI`,
`MIgracionCognosPBI`, `CognosDev` (todos = migración Cognos→PBI); otros ya son kebab
(`pbi-stack`, `fabric-stack`, `odoo-req`) y otros PascalCase (`AuditoriasBI`). **Decisión de
Magnos:** el framework de migración Cognos se llama **`cognos-pbi`** (kebab, descriptivo del
dominio); de ese nombre **deriva el prefijo de sus agentes** (`cog-`/`cognos-`). Nombres
canónicos del resto: **pendientes de ratificar** (p.ej. `auditorias-bi`, y el nombre del
motor de requerimientos vs su zona de casos).

## CAS-31 — La rutina: un paso determinista no es un agente (y algunos mentían con nombre de juicio)
**Estado:** destilada → **CANON-STRUCT-010** (agente = juicio + modelo; rutina = código
determinista, `model: none`, en `rutinas/`, lanzada por Bash), con corolario en QUAL-001,
fila en la anatomía STRUCT-004 y punto 5 del vocabulario. Ratificada 2026-08-02.
**Origen:** al renombrar los agentes de `cognos-pbi` (obra de FORM-001/002), Magnos preguntó
por `contador-filas`: tiene `model: none` — *"¿al no tener modelo no es agente?"*. Y remató la
lógica: *"si el orquestador lo ejecuta, lo ejecuta un agente (el orquestador); entonces el paso
que corre por bash, ¿qué es?"*. El orquestador **es** un agente (la sesión principal); el script
que lanza **no** lo es. La carpeta de agentes estaba mezclando **dos especies**: actores con
juicio (modelo) y trozos de código determinista.

**Escaneo del ecosistema (la deuda era grande):** 14 fichas declaradas como "agente" eran en
realidad rutinas (`model: none`). El caso extremo: **auditorías-bi, 8 de 12** — es un batch de
sondeo con una cabeza pensante encima (solo diagnostica y redacta con modelo). cognos-pbi 3
(los dos extractores + contador), pbi-stack 3 (dos extractores + descubridor de modelo).
fabric-stack nació limpio (0).

**Filo extra — nombres que mienten:** en auditorías, `auditor_config`, `auditor_modelo`,
`auditor_refresh` se llaman "auditor" pero tienen `model: none`. **Un auditor sin modelo no
audita: recolecta.** El nombre mentía dos veces (ordinal + rol de juicio inexistente). El
juicio real vive en el diagnosticador. Y varias rutinas llevan `fallback: sonnet` → **rutina
con respaldo agéntico**: determinismo primero, agente solo si el código falla.

**Decisión de Magnos:** la rutina es **categoría de primera clase del Canon** — definición,
verbo y convención de nombre igual que el agente (compuesto, stem = verbo que dice qué hace),
pero sin vestir roles de juicio. Y se identifica en TODOS los frameworks con su nombre canónico.

**Lección:** el eje que sostiene todo el Canon es **juicio (LLM) vs determinismo (código)**;
tenerlos sin distinguir en el mismo roster ocultaba cuánto razona de verdad cada sistema. La
pregunta ingenua ("¿esto sin modelo qué es?") destapó una taxonomía que faltaba. El agente
propone, el Canon dispone — y a veces el que dispone la regla es Magnos con una pregunta de tres
palabras.

## CAS-32 — ¿El tier es un cuarto eje de escisión? No: es un parámetro
**Estado:** destilada → **CANON-FORM-002 (corolario, cláusula de tier)**, ratificada 2026-08-03.
El tier/juicio requerido **no** escinde agentes; se elige al invocar (orquestador + clasificador)
o por la escalera de escalada. Dos agentes que solo difieren en tier se **fusionan**.
**Origen:** al re-taxonomizar cognos-pbi (STRUCT-010), quedaron dos constructores de tablas que
coinciden en los tres ejes de CAS-30 —mismas `tools`, mismo artefacto (TMDL), mismos candados—
pero corren a tier distinto: `constructor-tablas-simples` en **haiku** (una tabla 1:1 sin lógica,
p.ej. `DIM_MONEDA`) y `constructor-tablas-complejas` en **sonnet** (columnas calculadas, claves
compuestas, nulos, role-playing, p.ej. `FACT_POLIZAS`). CAS-30 diría "fusionar", pero un agente
tiene **un** modelo: fusionar en sonnet derrocha en las simples, en haiku chapucea las complejas.
**La duda:** ¿añadir el tier como cuarto eje para poder mantenerlos separados?
**Decisión de Magnos ("que prevalezca la regla"):** no se añade eje. El tier es un **parámetro de
la tarea** (encaja con "mecanismo ≠ agente"): el orquestador, que ya tiene el veredicto del
clasificador (simple/compleja), invoca **un solo `constructor-tablas`** al tier que toca en cada
llamada; la escalera de escalada cubre el borde. **Lección:** la tentación de partir un agente
"para abaratar" mete el coste en la identidad — justo lo que FORM-001/002 combaten. El tier es
configuración de la corrida, no quién eres.

## CAS-33 — Preload de skills: embeber solo lo terse, referenciar lo extenso
**Estado:** destilada → **CANON-STRUCT-005 (corolario preload)**, 2026-08-04.
**Origen:** al enganchar las reglas a los agentes por el campo `skills:` (que inyecta el
contenido COMPLETO del skill en cada invocación), embeber el `patrones.md` de cognos (1600
líneas, 52 `---` internos) **rompió el frontmatter del skill** → "YAML parse error, metadata
vacía" (la falla silenciosa que caza QUAL-004). Lección: `skills:` embebe entero, así que solo
se embebe conocimiento **terse y sin `---`** (odoo: 63 reglas de una línea, válido); lo extenso
se **referencia** (grep a `patrones.md`) o va al **RAG**. Es STRUCT-005 aplicado al preload.

## CAS-34 — En un plugin se ignoran `hooks`/`mcpServers`/`permissionMode` del frontmatter
**Estado:** destilada → **CANON-STRUCT-006 (aviso de plataforma)**, 2026-08-04.
**Origen:** evaluación de una conversación de Magnos con la app claude.ai sobre frontmatter.
La doc oficial del host dice, literal, que **los subagentes de plugin no soportan** los campos
`hooks`, `mcpServers` ni `permissionMode` — **se ignoran en silencio**. Ponerlos no da error,
pero no hacen nada. Los hooks del framework viven en `hooks/hooks.json` (nivel plugin, JSON);
los tools MCP de un agente van dentro de su `tools:`. El campo `skills:` **sí** funciona. El
Curador ahora avisa si un agente de plugin declara alguno de los tres.

## CAS-35 — Memoria persistente: la brecha es real; el mecanismo se elige por el método (oficial primero)
**Estado:** **candidata** (en piloto; no se destila hasta tener caso real), 2026-08-05.
**Origen:** dos señales independientes convergieron en la misma brecha. (1) Un benchmark
externo de system prompts de herramientas comerciales (patrón de 9 partes; pbi-stack ≈91%)
dio como única brecha "memoria persistente entre sesiones". (2) Nuestra auditoría contra la
doc oficial (informes/2026-08-04) ya tenía el campo `memory` de subagentes en la lista de
capacidades sin usar. Además se instaló **claude-mem** (plugin comunitario, ~66k estrellas:
captura observaciones de cada sesión en SQLite+ChromaDB local y las reinyecta) a nivel
usuario como piloto personal.
**Decisión (método v2.0):** NO se canoniza claude-mem todavía. Razones: (a) **oficial
primero** — el host ya trae memoria nativa: campo `memory: project` por subagente
(committeable, viaja con el repo) y auto-memory; un plugin de terceros solo entra como
decisión declarada si lo nativo se queda corto CON EVIDENCIA; (b) **cero casos reales**
dentro de un framework — el circuito prohíbe norma sin casuística.
**Jerarquía de memoria (quién manda para qué — vigente desde ya):**
1. `telemetria.py` → **eventos operativos** (escaladas, gates, correcciones). PROC-001.
2. `normas/patrones.md` + aprendizajes → **doctrina curada** (QUAL-002). Única memoria que
   los agentes consumen como norma.
3. **Memoria nativa del host** (auto-memory; campo `memory` por agente) → continuidad de
   trabajo entre sesiones ("en qué estábamos").
4. **claude-mem** → recall conversacional **personal del humano** ("¿dónde vi esto?").
   NUNCA fuente de doctrina: lo valioso que aparezca ahí se destila a patrones/CAS por el
   flujo de siempre. Un agente no lee claude-mem.
**Riesgos anotados del piloto claude-mem:** instalado a nivel usuario = captura TODAS las
sesiones (incluidas las de cliente) en una BD personal local — revisar alcance y
privacidad; inyección automática de contexto en cada arranque = coste de contexto no
gobernado; memoria no curada puede contradecir doctrina curada (drift de conocimiento).
**Piloto cerrado sin resultado (2026-10-08):** el agente sobre el que corría se retiró del
ecosistema (ADR-006 de cognos-pbi). Si se retoma, el candidato natural es `auditor-proceso`,
que hereda el registro de casuísticas.

## CAS-36 — Un candado de un framework bloqueaba el trabajo legítimo de otro
**Estado:** destilada → **CANON-BEHAV-004** (2026-10-18).
**Origen:** primera construcción real de un modelo con cognos-pbi (caso `cognos-pbi.S103_02`) en una
máquina con todos los plugins del ecosistema instalados. Los constructores, al escribir TMDL en
`04-PowerBI/S103_02.SemanticModel/`, chocaron con dos hooks que no eran de su framework:
1. **pbi-stack `hook_contrato_pre.py`:** bloquea TMDL a disco si hay *cualquier* Power BI Desktop
   abierto (su paradigma es el modelo vivo por TOM). Correcto para pbi-stack; para cognos-pbi, cuyo
   flujo normal es TMDL a disco, solo es un riesgo si Desktop tiene abierto ESE proyecto.
2. **auditorias-bi `hook_prohibiciones.py`:** bloquea toda escritura en `*.SemanticModel/` y
   `*.Report/` fuera de `Auditoria/_agente/` (la auditoría no toca el `.pbip` del cliente). Se
   disparaba en una construcción donde no había ninguna auditoría.
Los agentes no saltaron ningún candado (bien); el bloqueo exigió decisión humana dos veces.
**Causa:** los hooks de un plugin corren en toda la sesión y decidían por tipo de fichero, no por
dueño del trabajo. **Corrección:** cada hook pregunta primero el motor del caso (`.canon/caso.md`)
y aplica su doctrina solo a lo suyo; sin caso declarado, falla cerrado. Probado en los dos sentidos
(8 escenarios: construcción de cognos-pbi pasa; auditoría declarada, proyecto con `Auditoria/` y
`.pbip` sin caso siguen bloqueados).
**Hallazgo colateral:** los plugins corren desde copias instaladas (`~/.claude/plugins/cache`) muy
atrasadas respecto al repo (cognos-pbi 0.9.0 instalado frente a 0.16.0 en el repo). Una corrección
en el repo no tiene efecto hasta actualizar el plugin.

## CAS-37 — Reglas escritas que nada hacía cumplir: el check de QUAL-003 miraba el framework, no cada regla
**Estado:** destilada → cláusula «Comprobación ADR por ADR» de **CANON-QUAL-003** (2026-12-07).
**Origen:** fase 2 (optimización) de una auditoría de rendimiento. Un plan aprobado por el usuario se
recortó sin su permiso, y una regla escrita (fuente obligatoria en cada veredicto, ADR-008 de
auditorias-bi) resultó no exigirla nada: el contrato pone «OBLIGATORIA» en la descripción del campo,
pero su lista de obligatorios solo pide el veredicto. El usuario: «¿qué certeza tengo de que no se la
vuelva a saltar si ya estaba escrita y se la saltó?».
**Causa:** `chk_qual_003_candados` daba «conforme» si el framework tenía *algún* hook o validador. Con
uno bastaba; nadie miraba regla por regla. Además, `reglas_declaradas()` toma por desviación declarada
cualquier línea de `deviations.md` que nombre la regla, incluso «cumple QUAL-003».
**Corrección:** cada ADR declara su candado y `candados_adr.py` lo comprueba (existe, cita el ADR, la
prueba pasa). Id propio `CANON-QUAL-003/ADR`, que una mención suelta no silencia. Primera medición:
auditorias-bi 41, pbi-stack 4, cognos-pbi 7, fabric-stack 2 — **54 de 54 sin declarar**.
**Pendiente:** la mención que silencia en `reglas_declaradas()` afecta a las demás reglas.
