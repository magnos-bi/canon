# Informe de conformidad — fabric-stack · 2026-08-02

**Veredicto global:** **CONFORME CON DESVIACIONES** (declaradas, legítimas y en tránsito).

fabric-stack es el primer motor nacido del **circuito descendente** (construido DESDE el Canon,
guiado por el Blueprint del Apéndice B). Se audita como lo que declara ser: un **esqueleto conforme,
no funcional** — anatomía, agentes, contratos, patrones y candados completos y auditables hoy; la
lógica pesada de construcción real marcada `TODO(cuerpo)` en cada agente. La prueba doble arroja:
**(a)** el recién nacido es genuinamente canónico en forma, comportamiento y contratos; **(b)** el
Canon dio guía suficiente para levantar el esqueleto — el único hueco real que expuso es el que el
propio constructor reportó (criterio de escisión agente-vs-parámetro), confirmado como candidata a
casuística.

No hay **drift silencioso**. El verificador determinista (11 conforme / 0 declaradas / 0 drift) se
confirma; el juicio del Curador se concentra en lo que el script no ve: la doctrina viva de los
`agentes/*.md` fuente, los candados, y la señal ascendente.

---

## Scorecard (verificador determinista + juicio del Curador)

| Regla | Estado | Evidencia | Juicio del curador |
|---|---|---|---|
| STRUCT-006 | ✅ conforme | plugin `fabric-stack` v0.1.0; `.claude-plugin/plugin.json` | Empaquetado correcto. Skill `construir-fabric` como puerta principal (description NL de disparo) + comando `construir` como puerta explícita. Cumple el SHOULD de "puerta principal = skill". |
| STRUCT-004 | ✅ conforme | anatomía base completa | Todos los elementos MUST presentes y en su sitio; el README mapea cada carpeta a su regla. Modélico. |
| STRUCT-001/002 | ✅ conforme | fuente en `agentes/` (9), generados inline en `agents/` | Fuente única; los `agents/*.md` se generan con el generador de `core/` (consumido, no copiado). `orquestador` correctamente **excluido** de `agents/` (es sesión principal); `cronista` correctamente **inyectado** por el generador. Cuadra: 9 fuentes − orquestador + cronista = 9 generados. |
| STRUCT-005 | ✅ conforme (declarada) | sin RAG local | No usa conocimiento extenso; su dominio vive en `normas/patrones.md` (curado, no extenso). Declaración honesta: si el corpus crece, se consume del RAG de `core/`, no se copia. |
| STRUCT-007 | ✅ conforme | generador, telemetría y candado global consumidos de `core/`/plugin | No copia ningún recurso transversal. El hook propio importa `validar_ir` por ruta derivada de `__file__`, no copia lógica de core. |
| STRUCT-009 | ✅ conforme | grep de rutas absolutas: **0 coincidencias** | `${CLAUDE_PLUGIN_ROOT}` en hooks/skill/comando; el hook deriva su hermano de `__file__`. Cero rutas absolutas en artefactos vivos. |
| FORM-001 | ✅ conforme | 9 agentes con stem de acción; ordinal en `orden:` | Identidad = función, nunca posición. El orden vive en frontmatter y orquestador, no en el nombre. |
| FORM-002 | ✅ conforme (con matiz) | `constructor-{bronze/silver/gold}`, patrón `{acción}-{objeto}` | Vocabulario canónico correcto. **Matiz:** el calificador elegido es la *capa*, no el *artefacto* — ver Candidatas a casuística. |
| FORM-003 | ✅ conforme | `fabric-stack`, kebab, descriptivo de dominio | Nombre estable; prefijo nativo por namespace de plugin. |
| BEHAV-001 | ✅ conforme | Modo Sonda en `orquestador.md` (§ dedicada) | Disparador duro presente (3er intento / 2ª verificación en rojo), protocolo de bisección, control SANO a mitad, institucionalización a patrón+candado. Adaptado al dominio (árbol = `*-content` del artefacto). |
| BEHAV-002 | ✅ conforme | `model:`+`escalation:` por agente; ADR-002 | Tiers declarados y respetados; escalera 1-peldaño; `mapeador` en Opus **no escala** (respaldo = gate humano); tope falla → PARADA + gate humano; escaladas a telemetría. |
| BEHAV-003 | ✅ conforme (ejemplar) | `tools:` acotados por radio de daño; ADR-002 razona cada caso | El discriminante mejor ejecutado del framework: read-only y autores-vía-herramienta-hookable SIN `Bash` (`descubridor`, `mapeador`, `constructor-bronze`, `constructor-silver`); ejecutores CON `Bash` (`constructor-gold` por TDS, `verificador`, `corrector`, `auditor`). |
| CONTR-001 | ✅ conforme (declarada) | 2 schemas JSON 2020-12 + README | Frontera real: `auditoria.schema.json` (descubridor→mapeador) y `mapeo-capas.schema.json` (IR mapeador→constructores), con invariantes `if/then` y `additionalProperties:false`. Congelamiento en schema+doctrina; el **hash de congelación** es `TODO(cuerpo)` declarado. |
| QUAL-001 | ✅ conforme (declarada) | `validar_ir.py` con delta por fila | El invariante más caro del dominio (motor↔capa, watermark) ya tiene candado real y determinista. Los validadores de reconciliación por capa quedan `TODO(cuerpo)` con criterio ya fijado en `verificador.md`. |
| QUAL-002 | ✅ conforme | `normas/patrones.md` P01–P13, sembrado del caso real | Patrones con formato elemento·síntoma·regla, varios con candado anotado (P03→validador+hook; P07/P08/P09/P13→verificador). Memoria viva bien poblada al nacer. |
| QUAL-003 | ✅ conforme | `hooks/hooks.json` + `hook_ir_pre.py` PreToolUse | Candado propio real: bloquea Write/Edit de un `mapeo-capas.json` incoherente por `systemMessage` con delta. Cumple el estándar de hook al pie: UTF-8 en stdio, `systemMessage`, auto-limitado (calla fuera del IR), fallo-seguro. Candado global delegado a `magnos-core` (no copiado). |
| QUAL-004 | ✅ conforme (parcial) | validador propio parsea el JSON real | El validador ejecuta la operación del consumidor (parsear el JSON), no inspecciona superficie. Observación menor sobre los `agents/*.md` **generados** — ver más abajo. |
| PROC-001 | ✅ conforme (en espera) | telemetría consumida de `core/`, referenciada en orquestador/auditor | Motor compartido, no copiado. Sin eventos aún porque no ha corrido ningún caso. Ruta a ajustar al instalar. |
| PROC-002 | ✅ conforme | ADR-001, ADR-002; commit de cierre en doctrina del auditor | Paper trail desde el día 1. `auditor` exige commit de cierre. |
| CANAL | ✅ conforme | `.canon/deviations.md` presente y honesto | Ver sección de desviaciones. |

---

## Drift silencioso (deuda a resolver)

**Ninguno.** El grep de rutas absolutas sale limpio, no hay copias manuales de recursos
transversales, no hay lógica de agente duplicada a mano, y todo lo incompleto está declarado. El
esqueleto no esconde nada bajo la alfombra.

---

## Desviaciones declaradas (y si son legítimas)

Las 4 entradas de `.canon/deviations.md` son **legítimas** y todas MUST **en construcción/en
espera**, no evasiones:

- **CONTR-001 (hash de congelación `TODO(cuerpo)`):** legítima. El invariante congelado=inmutable
  está en el schema (`congelado: bool`) y en la doctrina; falta solo el candado de hash, que espera
  al recurso compartido de `core/`. En tránsito honesto.
- **QUAL-001 (validadores de reconciliación por capa `TODO`):** legítima. El invariante más caro ya
  tiene candado; el resto tiene criterio fijado y espera datos del primer caso. Correcto no fabricar
  validadores sin el dato que los calibra.
- **PROC-001 (telemetría sin eventos aún):** legítima. Consumida de `core/`, no copiada; vacía
  porque no ha corrido nada. Conforme por diseño.
- **STRUCT-005 (sin RAG):** legítima. La condición de la regla (conocimiento *extenso*) **no aplica**
  — 13 patrones curados son inyectables. Bien juzgado no forzar un RAG que la regla no pide.

**Matiz de uso del canal:** las 4 son reglas **MUST en construcción**, no desviaciones de un
`SHOULD`/`MAY`. El canal del Canon está pensado para desviaciones de SHOULD/MAY; aquí se usa como
"registro de estado de implementación". Es un uso honesto y útil, pero conviene que el Canon
reconozca explícitamente ese segundo uso (nota de estado `TODO(cuerpo)` de un MUST) para no
confundirlo con una desviación real — el verificador ya las cuenta bien como `conforme`, no como
`desviacion_declarada`.

---

## Reglas no evaluables y por qué

- **BEHAV-001 en ejecución real, PROC-001 con eventos, los `TODO(cuerpo)`:** no evaluables **hoy**
  por diseño — no ha corrido ningún caso. La *doctrina* de cada uno sí es evaluable y está conforme;
  el *comportamiento en vivo* se auditará con el primer caso real (`fabric-stack.cliente-odoo`).

---

## Candidatas a casuística (señal ascendente)

### CAS candidata 1 — **Criterio de escisión: dos agentes vs. un agente con parámetro** (la que reportó el constructor)

**Es real.** El Canon (FORM-002 corolario) legisla bien un extremo — una variación de *mecanismo*
(construir por conexión viva vs. en disco; extraer de una fuente u otra) es un **modo**, no un agente
nuevo — y admite `constructor-{qué}` como agentes distintos por objeto. Pero **no da el criterio para
el caso intermedio**: dos objetos muy próximos (dos capas del mismo motor, mismo rol Spark) que
"difieren solo por la capa". ¿Un `constructor-lakehouse` con parámetro `capa`, o dos agentes?

**Mi juicio: la decisión de fabric-stack (dos agentes) es CORRECTA — pero por una razón más fuerte
que la que declara.** El framework lo justifica con "bronze/silver son capas distintas (el qué)", que
es un argumento débil (circular: son distintas porque las llamamos distintas). El argumento real, y
el que debería destilarse, es que **`constructor-bronze` y `constructor-silver` NO difieren solo por
un parámetro** — divergen en tres ejes que ya son doctrina o casi:

1. **Radio de daño / `tools` (BEHAV-003, MUST):** bronze lleva `mcp__postgres-maximus__query` (lee el
   origen); silver **no** (lee solo Bronze del Lakehouse). Unificarlos obligaría a dar acceso a
   Postgres también en las corridas Silver — **ensanchar el radio de daño**, que BEHAV-003 prohíbe.
2. **Tipo de artefacto producido:** bronze emite **pipelines** (`pipeline-content.json`, actividades
   Copy/Lookup); silver emite **notebooks** (`notebook-content.py`, PySpark). Artefactos
   estructuralmente distintos, no un valor.
3. **Candados/patrones disjuntos:** bronze → P02/P09/P10/P12; silver → P07/P08/P13. Modos de fallo
   sin solape.

**Cómo la resolvería (propuesta de condición, no promoción):** conectar el criterio de escisión a
reglas que ya existen. *Dos agentes del mismo rol se **escinden** si difieren en al menos uno de:
(a) radio de daño / `tools` (BEHAV-003), (b) tipo de artefacto producido, (c) conjunto de candados
de fallo. Se **unifican** en un agente con parámetro solo cuando **coinciden los tres** y difieren
únicamente en un valor que alimenta el mismo procedimiento.* La elegancia es que el test de escisión
ya está latente en el Canon: **el radio de daño (BEHAV-003, MUST) es el discriminador**. Con esta
condición, bronze/silver quedan correctamente separados por (a)+(b)+(c), y un hipotético
`constructor-parametrizable` que solo cambiara un umbral quedaría correctamente unificado.

### CAS candidata 2 — **Eje del calificador en `constructor-{qué}`: ¿capa/fase o artefacto?**

Subraya la anterior. La decisión de vocabulario del Canon (2026-08-02) da como ejemplos de
`constructor-*` calificadores **por artefacto/objeto**: `constructor-tablas`, `constructor-medidas`,
`constructor-visuales`, `constructor-py`, `constructor-owl`. fabric-stack calificó **por capa del
pipeline** (`constructor-bronze/silver/gold`), no por artefacto (`constructor-pipelines/notebooks/
tsql`). Ambos son defendibles — en un medallion la capa es el eje primario del dominio — pero **el
Canon no adjudica cuál es el calificador canónico cuando un rol recorre las fases nombradas de un
pipeline**. Candidata a una nota que ratifique el eje (o que declare que el dominio elige, citándolo
en el ADR). Nota fina: por el eje-artefacto, bronze (pipeline) y silver (notebook) serían agentes
distintos *sin discusión* — otra señal de que la escisión real es por artefacto+tools, no por capa.

### CAS candidata 3 — **Conformidad estructural ≠ madurez funcional** (límite del verificador)

fabric-stack pasa 11/11 checks siendo, por su propia y honesta declaración, **no funcional**. El
verificador determinista audita **forma**; un esqueleto bien formado y vacío es indistinguible de un
motor que trabaja. No es un defecto de fabric-stack — su `deviations.md` marca cada `TODO(cuerpo)`
con ejemplar honestidad. Es un límite del Canon/verificador que vale la pena reconocer: **el patrón
"esqueleto conforme + cuerpo declarado `TODO`" es un estado legítimo del ciclo de vida** y el Canon
podría bendecirlo explícitamente (y quizá pedir que el manifiesto declare el estado
`esqueleto`/`funcional`, como los casos declaran `activo`/`cerrado`). El circuito descendente
produce esqueletos: darles un estado de primera clase evita que "pasa la auditoría" se confunda con
"está listo para producción".

---

## Recomendaciones priorizadas (máx. 5, accionables)

1. **[Canon — promover CAS-1]** Añadir a FORM-002 la **condición de escisión**: dos agentes del
   mismo rol se escinden si difieren en `tools`/radio de daño (BEHAV-003), tipo de artefacto, o
   conjunto de candados; se unifican solo si coinciden los tres. Ancla el criterio agente-vs-modo al
   MUST de BEHAV-003, que ya existe. Es el hueco concreto que el circuito descendente expuso.

2. **[Canon — CAS-2]** Ratificar el **eje del calificador** de `constructor-{qué}` cuando un rol
   recorre fases de pipeline: ¿capa/fase o artefacto? Los ejemplos actuales del Canon apuntan a
   artefacto; fabric-stack eligió capa. Adjudicar, o declarar que el dominio elige y lo cita en su
   ADR.

3. **[fabric-stack — corregir el paper trail, no el código]** Rectificar el *rationale* en
   `ADR-002` (Nota de diseño abierta) y `.canon/deviations.md` (Duda de vocabulario): la razón real
   de que bronze/silver sean dos agentes es **tools + artefacto + candados distintos**, no "la capa
   es el qué". La decisión es correcta; el argumento registrado es débil y conviene que el expediente
   diga la verdad fuerte. *(Solo-lectura este informe: es acción para el dueño del fm.)*

4. **[core — reportar aguas arriba]** Los `agents/*.md` **generados** truncan la `description` a
   media frase/palabra (`constructor-gold`: "…(OneLake"; `cronista`: "…la bitácora del día") y
   `cronista` sale **sin campo `tools:`** (roza BEHAV-003). Es comportamiento del generador de
   `core/` (recurso consumido, STRUCT-007), no drift de fabric-stack — pero aflora en su capa
   generada. Ajustar el generador para cerrar frase y propagar `tools`. Bajo impacto (los subagentes
   se invocan por Task, no por auto-disparo), pero es un fallo silencioso latente (QUAL-004).

5. **[Canon — CAS-3, menor]** Reconocer el estado de ciclo de vida **"esqueleto conforme + cuerpo
   `TODO(cuerpo)` declarado"** como legítimo, y considerar un campo de estado
   (`esqueleto`/`funcional`) para que "pasa 11/11" no se lea como "listo para producción". El
   circuito descendente producirá más esqueletos; el patrón de honestidad de fabric-stack es el que
   se debe estandarizar.
