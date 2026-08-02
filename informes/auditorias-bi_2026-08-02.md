# Informe de conformidad — auditorias-bi · 2026-08-02

**Framework auditado:** `C:\Users\PC\Documents\magnos-bi\auditorias-bi` (plugin `auditorias-bi` v0.1.0, rama `refactor/canon`)
**Base determinista:** `verificar_conformidad.py` (JSON: 10 conforme · 0 declaradas · 1 drift_silencioso · 0 info)
**Canon:** v0.8

**Veredicto global: DRIFT DETECTADO**

Framework estructuralmente sólido (plugin, contratos con hook que parsea, gates con exit code,
tiers en front-matter, determinismo ejemplar: 8 de 12 agentes en tier `none`). El veredicto lo
fija el drift silencioso: la copia local de `reglas-dax.jsonl` (CANON-STRUCT-005, MUST, con
precedente resuelto en CAS-08), la ausencia total del protocolo de bisección (CANON-BEHAV-001,
MUST) y una copia manual parcial de `normas/patrones.md` que nadie declaró en `.canon/deviations.md`.

---

## Scorecard (verificador determinista + juicio del curador)

| Regla | Estado | Evidencia | Juicio del curador |
|---|---|---|---|
| CANON-STRUCT-001 | conforme | fuente en `agentes/*.md`; generador canónico en `core/scripts/generar_subagentes.py` (deviations.md, fila resuelta) | Confirmado: `core/scripts/generar_subagentes.py` existe. Fuente única real. |
| CANON-STRUCT-002 | conforme | script: "sin andamio de punteros" | Los `agents/*.md` del plugin llevan doctrina inline. El puntero del comando `auditar.md` a `${CLAUDE_PLUGIN_ROOT}/agentes/A0_orquestador.md` es referencia explícita desde un command — patrón válido (CAS-20). |
| CANON-STRUCT-003 | conforme | `SKILL.md` §Restricciones: "Salidas por proyecto en `<proyecto>/Auditoria/_agente/`, no en el framework (datos de cliente fuera de git)" | Motor sin casos embebidos. `scripts/legacy_v1/` es código propio v1, no un caso. |
| CANON-STRUCT-004 | conforme | script: anatomía base presente | Entrada de agente correcta para plugin: `commands/auditar.md` + `SKILL.md`. Anatomía completa: `agentes/`, `contratos/` (8 schemas), `normas/`, `decisiones/` (ADR-005–013), `scripts/`, `.canon/`, `README.md`. |
| **CANON-STRUCT-005** | **drift silencioso** | script: "posibles copias locales: reglas-dax.jsonl, reglas-storytelling.jsonl" | **Confirmado a medias — ver sección Drift.** `reglas-dax.jsonl` = copia exacta de `pbi-core/reglas/reglas_dax.jsonl` (117 líneas ambos) → drift real. `reglas-storytelling.jsonl` = **falso positivo como copia**: pbi-core no tiene dominio storytelling (solo dax/modelado/powerquery/viz); es corpus único de este fm. |
| CANON-STRUCT-006 | conforme | plugin `auditorias-bi` v0.1.0; `hooks/hooks.json` con `${CLAUDE_PLUGIN_ROOT}` | Confirmado. La fila de deviations.md aún dice "en refactor" — actualizar (ya está hecho). |
| CANON-FORM-001 | desviación declarada | fuentes `agentes/A0…A9` con ordinal `Ax`; plugin `agents/` con `a6-`, `a6r-`, `a6v-` | El script dio conforme sobre `agents/` ("4 agentes sin ordinal") — **falso negativo parcial**: `a6/a6r/a6v` es ordinal en la identidad, no banda de fase. Pero está **declarado** ("bloqueado hasta ratificar las decisiones abiertas del Apéndice A") → legítima, en tránsito. |
| CANON-FORM-002 | desviación declarada + hallazgo | stems canónicos correctos: orquestador, descubridor, inventariador, capturador, ejecutor, parser, diagnosticador, redactor, verificador, auditor | Vocabulario alineado con el Apéndice A salvo **`agents/cronista.md`**: rol que **no existe en el Apéndice A** (bitácora/aprendizaje de sesión, distinto de `redactor`). Ver Candidatas. |
| CANON-FORM-003 | conforme (residuo menor) | carpeta y plugin = `auditorias-bi` (fila resuelta en deviations.md) | Residuo: `SKILL.md` declara `name: auditoria-bi` (singular) — dos formas del nombre canónico conviven. |
| **CANON-BEHAV-001** | **drift silencioso** | `grep -i 'sonda\|bisecci'` sobre todo el repo = **0 resultados** | El protocolo de bisección (P66/Modo Sonda) **no existe en este framework**. La copia local de `patrones.md` (P1–P24) no incluye P66, que **sí está en el canónico** `pbi-stack/normas/patrones.md`. El comando solo dice "si un gate falla, se corrige su causa y se repite" — eso no es el protocolo del tercer intento. |
| CANON-BEHAV-002 | conforme (nota) | `model:` en el front-matter de los 12 fuentes (`none`×8, sonnet, haiku); `escalation: [opus]` en A0; tabla de tiers en A0 y roster en SKILL.md; escaladas a telemetría (A0 §Telemetría, A6v) | Escalera haiku→sonnet→opus explícita y registrada. Nota: el tope de intentos por peldaño (ADR-001, CAS-11) no está en este repo — `decisiones/` arranca en ADR-005 y su README remite a "los ADR base del paradigma", que viven fuera. |
| CANON-CONTR-001 | conforme | 8 `contratos/*.schema.json` + `hook_validar_contrato.py` (PostToolUse, exit 2) + `validar-contrato.py` | El hook valida **parseando contra el schema real** (no inspección de forma); los contratos que produce script se validan en el productor ("las dos capas juntas = cobertura total"). |
| CANON-QUAL-001 | conforme | 8/12 agentes tier `none`; recogida codificada en `scripts/recoger.py`; gates `gate-fidelidad.py` / `gate-coherencia.py` con exit codes; suite `pruebas/probar.py` | Es el framework más determinista del ecosistema: LLM solo en la síntesis (A6/A6v/A6r). |
| CANON-QUAL-002 | conforme (observación) | `normas/patrones.md` con P17–P24 propios (auditoría dinámica, "validado empíricamente"); P24 exige corrección→nodo+prueba | **Observación seria:** el fichero es "COPIA de `pbi-stack/normas/patrones.md` (canónico). NO editar aquí: sincronizar desde el canónico". La memoria de incidentes de ESTE fm vive en otro repo y se sincroniza a mano — fricción directa con "documentar inmediatamente" y copia ya desactualizada (falta P66). Ver Drift. |
| CANON-QUAL-003 | conforme | `hooks/hooks.json`: PreToolUse (`hook_prohibiciones.py`, `hook_pruebas_commit.py` — bloquea commit con suite en rojo) + PostToolUse (`hook_validar_contrato.py`); gates mecánicos con veredicto por exit code | Imposición por máquina real, con rutas `${CLAUDE_PLUGIN_ROOT}` (portables). |
| CANON-QUAL-004 | conforme | deviations.md (fila resuelta): candado global del plugin `magnos-core`; `core/scripts/hook_plugin_valida.py` existe; contratos validados parseando (ver CONTR-001) | Los dos artefactos que otro sistema consume están cubiertos: definiciones de agente → validador oficial (`claude plugin validate` vía hook global); contratos JSON → jsonschema parseado en hook. |
| CANON-PROC-001 | desviación declarada | telemetría implementada y usada: A0 §Telemetría (hitos, escaladas, gates con `--intento`, intervenciones), A6v, RUNBOOK §Telemetría, `gate-fidelidad.py` | Declarada: "compartida por copia, no desde `core/`" (CAS-12). La instancia consumida es `../telemetria/telemetria.py` (raíz `magnos-bi/`), única, pero `core/telemetria/` ya existe y no es la consumida. Fragilidad añadida: la ruta relativa `../telemetria/` no resuelve cuando el plugin corre instalado. Legítima, en tránsito de ecosistema. |
| CANON-PROC-002 | conforme | ADR-005…ADR-013 con README índice; repo git con ramas (`main`, `dev`, `refactor/canon`) | Paper trail sano; los ADR citan su origen (spike G0, corrida Informe Proveedores…). |

---

## Drift silencioso (deuda a resolver)

### D1 · CANON-STRUCT-005 — `conocimiento/reglas-dax.jsonl` es copia exacta de pbi-core

- **Evidencia:** 117 líneas idénticas a `pbi-core/reglas/reglas_dax.jsonl` (fuente del RAG
  compartido, CAS-08). Consumidores que la referencian: `agentes/A6_diagnosticador.md` (L12, L18-19),
  `agents/a6-diagnosticador.md`, `agentes/A6r_redactor.md`, `contratos/diagnostico.schema.json`
  (description y L67), `contratos/README.md`, `SKILL.md` L42 ("Núcleo compartido (copia)"),
  `README.md` L30, `normas/patrones.md` L5.
- **El agravante que lo hace injustificable:** el framework **ya consume el MCP `reglas-bi`**
  (A6 L17: "Fundamentar con `buscar_reglas` (MCP `reglas-bi`) **además** del `id` de
  `reglas-dax.jsonl`"; SKILL.md §Política de fuentes). Convive el canal canónico con la copia.
- **Precedente:** CAS-08 — pbi-stack tenía la MISMA violación y se resolvió consumiendo el MCP
  `reglas-bi` con pbi-core como fuente única.
- **Acción concreta:** eliminar `conocimiento/reglas-dax.jsonl`; dejar el MCP `reglas-bi` como
  única vía (los `id` `DAX-Cxx-Rxx` se siguen citando igual — vienen de la misma fuente);
  actualizar las 8 referencias listadas arriba y la tabla de `conocimiento/README.md`.
- **Nota de alcance:** `reglas-storytelling.jsonl` NO es copia (pbi-core no tiene ese dominio) —
  el drift de STRUCT-005 se reduce a reglas-dax. Ver Candidatas C3.

### D2 · CANON-BEHAV-001 — El protocolo de bisección no existe en el framework

- **Evidencia:** 0 menciones de sonda/bisección en doctrina, normas, scripts o comando. La copia
  local de `patrones.md` corta en P24; el P66 del canónico de pbi-stack (origen de BEHAV-001,
  CAS-01) no viajó en la copia.
- **Por qué es MUST aquí:** el pipeline tiene gates que se repiten ante fallo (`auditar.md` §4);
  sin el disparador del tercer intento, la repetición ante gate rojo es exactamente el bucle de
  reintentos que BEHAV-001 prohíbe.
- **Acción concreta:** incorporar el protocolo al repo — o sincronizando P66 en la copia de
  `normas/patrones.md`, o añadiendo la regla del tercer intento (revertir + reconstruir un factor
  por ciclo + candado final) a `agentes/A0_orquestador.md` con registro `--intento` en telemetría
  (el logger ya lo soporta: gates con `--intento <n>`).

### D3 · Copia manual parcial de `normas/patrones.md` — no declarada

- **Evidencia:** cabecera del fichero: "COPIA de `pbi-stack/normas/patrones.md` (canónico). NO
  editar aquí: sincronizar desde el canónico". No hay fila en `.canon/deviations.md`.
- **Por qué es drift:** es el mismo mecanismo de deriva que STRUCT-005 condena (copia mantenida a
  mano de un recurso compartido) aplicado a las normas; y ya derivó: falta P66 (causa de D2).
  Además invierte QUAL-002: un patrón nuevo de auditoría (P17–P24 son de este fm) debe escribirse
  primero en OTRO repo y sincronizarse de vuelta.
- **Acción concreta (mínima):** declararla en `.canon/deviations.md` con plan. (Plan razonable:
  separar patrones propios del fm en fichero propio editable in situ, y consumir los de plataforma
  desde una fuente única de `core/` — mismo movimiento que la telemetría, CAS-12.) Ver Candidata C2.

---

## Desviaciones declaradas (y si son legítimas)

`.canon/deviations.md` es específico, cita IDs y distingue resuelto/en-tránsito. Juicio fila a fila:

| Regla declarada | Juicio |
|---|---|
| STRUCT-006 (no era plugin) | **Resuelta de facto** — el plugin existe y valida. Cerrar la fila ("en refactor" ya no es cierto). |
| STRUCT-002 (punteros con ruta absoluta) | **Resuelta de facto** — no queda `.claude/agents/` en el repo (solo `.claude/settings.json`); los `agents/` del plugin son inline. Cerrar la fila. |
| STRUCT-001 / QUAL-004 / FORM-003 | Marcadas ✅ resueltas — **verificado**: generador y candado en `core/`, carpeta renombrada. Legítimo. |
| FORM-001/FORM-002 (ordinal `Ax`) | **Legítima, en tránsito con bloqueo real:** renombrar antes de que se ratifiquen las decisiones abiertas del Apéndice A obligaría a un segundo rename. Es la disciplina correcta, no una excusa. Queda expuesta mientras tanto (el plugin emite `a6-*` con ordinal). |
| PROC-001 (telemetría por copia, no desde core/) | **Legítima:** es deuda de ecosistema (CAS-12), no de este fm; la instancia consumida (`magnos-bi/telemetria/`) es única, no una copia por repo. En tránsito. |

**Lo que falta en el canal:** la copia de `reglas-dax.jsonl` y la de `patrones.md` (D1, D3) — las
dos copias reales del repo — no están declaradas, mientras que sí lo están cinco cosas ya resueltas
o bloqueadas. El canal se usa bien pero se actualiza tarde.

---

## Reglas no evaluables y por qué

- **Ninguna regla quedó sin evaluar.** Dos matices de alcance:
  - **BEHAV-002 (tope de intentos por peldaño):** la escalera y el registro son verificables aquí;
    el `MAX_INTENTOS_POR_PELDAÑO` documentado (ADR-001, CAS-11) vive fuera de este repo
    ("complementan los ADR base del paradigma", `decisiones/README.md`). Evaluado como conforme
    sobre la evidencia local; el parámetro exacto no es auditable dentro del fm.
  - **BEHAV-001 en ejecución:** solo se auditó la doctrina (¿existe el protocolo?); si se aplica
    en corridas reales no es verificable en estático. La ausencia doctrinal (D2) basta para el veredicto.

---

## Candidatas a casuística (señal ascendente)

- **C1 · Rol `cronista` — falta en el Apéndice A.** `agents/cronista.md`: bitácora de sesión +
  aprendizaje reusable, invocado en checkpoints humanos, con separación bitácora/wiki. No es
  `redactor` (no redacta el entregable): es un rol de memoria del proceso, alineado con PROC-001/
  QUAL-002. Proponer stem canónico `cronista` al vocabulario. (Riesgo menor anexo: referencia
  rutas externas `AI_BI/_tools` y `wiki-bi` — portabilidad del plugin.)
- **C2 · Normas de plataforma compartidas entre fm → falta regla.** El patrón "recurso transversal
  copiado a mano" ya generó CAS-12 (telemetría) y ahora reaparece con `normas/patrones.md` (D3).
  Dos apariciones del mismo drift = señal de regla que falta: *"recurso transversal (patrones de
  plataforma, telemetría, generadores) → herramienta/fuente única de `core/`, nunca copia
  sincronizada a mano"* — hoy está implícito repartido entre STRUCT-001, STRUCT-005 y PROC-001.
- **C3 · Corpus de dominio con un solo consumidor.** `reglas-storytelling.jsonl` (231 reglas SWD)
  es conocimiento extenso (condición de STRUCT-005) pero sin duplicación: dominio que pbi-core no
  tiene y solo este fm consume. ¿Exige STRUCT-005 centralizarlo en el RAG aunque sea
  mono-consumidor, o admite corpus local mientras no haya segundo consumidor? El Canon no lo
  resuelve — condición que falta. (La vía natural: quinto dominio `storytelling` en pbi-core.)

---

## Recomendaciones priorizadas (máx 5)

1. **[STRUCT-005 · D1] Retirar `conocimiento/reglas-dax.jsonl` y consumir solo el MCP `reglas-bi`.**
   Precedente exacto: CAS-08 (pbi-stack). El MCP ya está integrado en A6; es borrar la copia y
   actualizar 8 referencias (A6/A6r fuente y generado, `diagnostico.schema.json`, `contratos/README.md`,
   `SKILL.md`, `README.md`, `conocimiento/README.md`, `normas/patrones.md` L5).
2. **[BEHAV-001 · D2] Instituir el protocolo de bisección:** sincronizar P66 del canónico o añadir
   la regla del tercer intento al orquestador A0, con registro `--intento` en telemetría.
3. **[QUAL-002/STRUCT-001 · D3] Resolver (o al menos declarar) la copia manual de `normas/patrones.md`:**
   patrones propios del fm en fichero editable in situ; patrones de plataforma desde fuente única
   de `core/`. Mientras se decide, fila en `.canon/deviations.md`.
4. **[Canal de declaración] Actualizar `.canon/deviations.md`:** cerrar STRUCT-006 y STRUCT-002
   (resueltas de facto) y unificar el nombre en `SKILL.md` (`auditoria-bi` → `auditorias-bi`,
   residuo FORM-003).
5. **[STRUCT-005 · C3] Proponer `reglas-storytelling.jsonl` como dominio nuevo del RAG pbi-core**
   (junto con la decisión de C3), y corregir la cifra desactualizada del MCP en `SKILL.md`
   ("1.546 reglas" vs las 1.996 actuales de pbi-core).

---

*Emitido por el Curador · solo-lectura sobre el framework auditado · Canon v0.8 · verificador determinista + juicio documentado.*
