# Auditoría: el Canon contra la documentación oficial de Claude Code

> **Fecha:** 2026-08-04 · **Método:** lectura completa de 16 páginas de la doc oficial
> (code.claude.com/docs) por 4 lectores en paralelo, con cita textual y URL por norma.
> Cero inferencia: todo veredicto tiene fuente. Motivación: se detectó que el Canon
> canonizó convenciones propias (nacidas de ensayo y error) como si fueran mejores
> prácticas, sin haber leído la fuente primero.

## Páginas leídas (fuentes)

sub-agents.md · agents.md · workflows.md · model-config.md · plugins.md ·
plugins-reference.md · plugin-marketplaces.md · claude-directory.md · skills.md ·
features-overview.md · memory.md · commands.md · best-practices.md · hooks-guide.md ·
hooks.md · how-claude-code-works.md — todas bajo `https://code.claude.com/docs/en/`.

## Escala de veredictos

- **[OFICIAL]** — la regla coincide con norma escrita en la doc; se cita.
- **[NUESTRA]** — convención propia; la doc no la cubre y no la contradice. Legítima,
  pero debe etiquetarse como decisión de casa, no como estándar de la industria.
- **[CONTRADICE]** — la regla choca con el flujo o la norma documentada. Se corrige o se mata.

---

## Tabla de veredictos, regla por regla

### CONTRADICEN la doc oficial (corregir o matar)

| Regla | Veredicto | Evidencia oficial |
|---|---|---|
| **STRUCT-001** (la definición que consume Claude Code SE GENERA con script, nunca se edita a mano) | **CONTRADICE** | La doc asume edición directa del `.md`: *"ask Claude to write it for you, or write the file yourself"*, *"edit `.claude/agents/` directly"*, recarga en caliente al guardar (sub-agents.md). No existe concepto fuente→generado en ninguna página. El principio de fondo (una sola fuente de verdad) es correcto — la corrección es: **el propio `agents/*.md` ES la fuente única**; el split fuente+generado creaba las dos copias que la regla decía evitar. |
| **STRUCT-002** (el adaptador generado va inline) | **CONTRADICE** (queda sin objeto) | No hay paso de generación en la doc: *"Location: `agents/` directory in plugin root. File format: Markdown files"* (plugins-reference.md). Sin generador no hay dilema puntero/inline. Matar. |
| **STRUCT-004**, filas `agentes/` + `.claude/agents/` generadas | **CONTRADICE** (esas dos filas) | Mismo fundamento. La anatomía debe tener **una sola carpeta `agents/`** con ficheros autocontenidos. El resto de la anatomía (contratos/, normas/, decisiones/, scripts/) es **[NUESTRA]** y válida: la doc ni manda ni prohíbe carpetas extra; su propio layout de ejemplo lleva `scripts/`, `LICENSE`, `CHANGELOG.md`. Peligro adicional documentado: *"Project and user `.claude/agents/` definitions override same-named plugin agents"* — una copia vieja en `.claude/agents/` **tapa en silencio** al agente del plugin. |
| **STRUCT-005** (conocimiento extenso → RAG vectorial, MUST) | **CONTRADICE a medias** | Lo conforme: no volcar corpus en el prompt (*"Keep SKILL.md under 500 lines. Move detailed reference material to separate files"*). Lo que contradice: el mecanismo oficial para "muchas reglas sin coste de contexto" NO es RAG — es **ficheros de referencia junto al SKILL.md** (cargados bajo demanda, progressive disclosure) y **`.claude/rules/` con `paths:`** (reglas que se activan por fichero tocado). RAG/vector DB no aparece en ninguna página; MCP se define como *"external data or actions"* — un RAG por MCP es compatible pero NO prescrito. Corrección: degradar a "mecanismo oficial primero (ficheros de referencia / rules); RAG solo cuando la búsqueda semántica aporte de verdad (corpus enorme, multi-consumidor), como decisión declarada". |
| **QUAL-003**, cláusula 2 del estándar de hook ("stdout plano alimenta el contexto del agente") | **CONTRADICE** (error técnico) | *"For most events, stdout is written to the debug log but not shown"*; solo `UserPromptSubmit`, `UserPromptExpansion` y `SessionStart` inyectan stdout como contexto (hooks.md). El canal de bloqueo es **exit 2 + stderr** (*"stderr text is fed back to Claude as an error message"*). Además: **exit 1 NO bloquea** (la acción procede); con exit 2 **el JSON se ignora** (no mezclar canales); un Stop hook se anula tras **8 bloqueos consecutivos**; y un hook sobre Write/Edit **no ve** los cambios hechos por Bash (`sed -i`) — mitigación oficial: Stop hook que escanee `git status`. Reescribir el estándar de hook con este contrato exacto. |
| **STRUCT-007**, mecanismo "dev-tools por ruta hermana" | **CONTRADICE** (solo ese mecanismo) | *"Installed plugins cannot reference files outside their directory"* — al instalarse, el plugin se copia a una caché y `../` muere (plugins-reference.md). El principio DRY de la regla es [NUESTRA] y sano; los mecanismos sancionados son: symlinks **dentro del mismo marketplace** (se dereferencian al copiar), `dependencies` entre plugins (campo oficial con semver), o MCP. |

### OFICIALES (confirmadas con cita — se quedan, ahora con fuente)

| Regla | Evidencia |
|---|---|
| **STRUCT-009** (cero rutas absolutas) | *"All paths must be relative to the plugin root and start with `./`"*; troubleshooting oficial: *"Path errors — Absolute paths used"*. Añadir: estado mutable va en `${CLAUDE_PLUGIN_DATA}` (persiste entre updates), nunca bajo el plugin root (*"don't write state there"*). |
| **BEHAV-003** (tools mínimos por agente) | *"Limit tool access: grant only necessary permissions for security and focus"* (tip oficial, sub-agents.md). Matiz honesto: "quien no ejecuta no lleva Bash" es endurecimiento nuestro — el ejemplo oficial de code-reviewer (solo lectura) SÍ lleva Bash para `git diff`. Refuerzo oficial: hooks `PreToolUse` en el frontmatter del agente como candado más fino. |
| **QUAL-001** (determinismo primero / verificación) | Sección entera y primera de best-practices: *"Give Claude a check it can run: tests, a build, a screenshot"*, *"If you can't verify it, don't ship it"*, *"the agent doing the work isn't the one grading it"* (respaldo directo a la separación constructor/verificador). Skills: *"The bundled script does the work while Claude handles orchestration."* |
| **QUAL-003** (principio: imponer por máquina) | *"Unlike CLAUDE.md instructions which are advisory, hooks are deterministic"*; *"Use hooks for actions that must happen every time with zero exceptions"*; *"Put guardrails in hooks. An instruction… is a request, not a guarantee."* Complemento no considerado: para allow/deny duro la doc prefiere el **sistema de permisos** sobre hooks (el filtro `if` "fails open"). |
| **QUAL-004** (el validador oficial manda) | *"Run `claude plugin validate ./your-plugin`"* (+ `--strict` para CI). Valida manifiestos, frontmatter de skills/agents/commands y hooks.json. |
| **STRUCT-006** (plugin como empaquetado) — como RECOMENDACIÓN | *"Use plugins when: You want to share functionality with your team"*, *"A second repository needs the same setup → Package it as a plugin"*. NO es mandato oficial (standalone `.claude/` es igual de oficial para proyecto único) → reetiquetar el MUST como regla de casa alineada con la recomendación. Cláusulas confirmadas textuales: campos ignorados en plugin (`hooks`, `mcpServers`, `permissionMode` *"not supported for security reasons"*; `skills:` sí soportado) y CLAUDE.md de raíz de plugin no cargado (*"not loaded as project context… put them in a skill"*). Matiz commands: *"Custom commands have been merged into skills"* — no son una puerta aparte ni "legacy": mismo mecanismo; la puerta solo-humano es un skill con `disable-model-invocation: true`. |
| **FORM-003** (kebab-case del framework) — parcial | Kebab-case es requisito duro en el sync con claude.ai marketplace; el resto de la regla es [NUESTRA]. |

### NUESTRAS (la doc no las cubre; legítimas como doctrina propia, reetiquetar)

| Regla | Nota |
|---|---|
| **STRUCT-003** (motor vs caso, repos separados) | Sin cobertura oficial. Ingeniería sana. |
| **STRUCT-008** (motor compartido + adaptadores + IR) | Sin cobertura. Patrón compilador clásico. |
| **STRUCT-010** (agente vs rutina) | El PRINCIPIO está alineado con doctrina oficial (scripts hacen el trabajo, hooks para lo determinista, *"check it can run"*), pero el alojamiento en `rutinas/` y el vocabulario son nuestros. La doc lo resuelve con scripts dentro de skills + hooks. Carpeta extra permitida → se queda como convención declarada. |
| **FORM-001/002** (nombre = función; vocabulario canónico) | Sin guía semántica oficial de nombres (solo formato kebab). Los ejemplos oficiales (code-reviewer, debugger) son consistentes con nuestra regla. |
| **BEHAV-001** (modo sonda / bisección) | Sin cobertura. Lo más cercano: *"After two failed corrections, `/clear` and write a better initial prompt"* — compatible, distinto ámbito. |
| **BEHAV-002** (tier por agente + escalada) | Mitad oficial: routing por coste es textual (*"routing tasks to faster, cheaper models like Haiku"*). Mitad nuestra: la **escalera de escalada al fallar no existe en la doc** (lo oficial escala por disponibilidad o por fase — opusplan — nunca por fallo de calidad). Patrón original válido; etiquetar. **Riesgo documentado:** `CLAUDE_CODE_SUBAGENT_MODEL` aplasta TODOS los tiers por agente en silencio. |
| **CONTR-001** (contratos con esquema) | Sin cobertura en Claude Code core; los workflows oficiales tienen `schema` (JSON Schema para salida estructurada) — respaldo adyacente fuerte. |
| **QUAL-002** (bug → patrón inmediato) | Sin cobertura; ojo: la doc empuja a PODAR (*"prune it regularly… would removing this cause mistakes?"*) — el patrón se acumula en normas/, no en CLAUDE.md, y se poda igual. |
| **PROC-001** (telemetría) / **PROC-002** (ADR + commit) | Sin cobertura (OTel existe pero es otro ámbito). Ingeniería sana. |
| **PROC-003** (revisión periódica de la spec del host) | Nuestra — y esta auditoría es exactamente su caso de uso. Se queda. |

---

## Lo que la doc ofrece y NO estábamos usando (top accionable)

1. **Trampa del versionado de plugin:** con `"version"` fija en plugin.json, nadie recibe updates hasta subirla a mano. Para plugins internos en iteración: **dejar `version` sin poner** (cada commit = versión). Revisar los 5 manifiestos.
2. **Sombra de agentes:** `.claude/agents/` del proyecto **tapa** a los agentes homónimos del plugin. Purga obligatoria post-migración (*"remove the original files to avoid duplicates"*). Afecta a odoo-dev.
3. **Presupuesto de listado de skills:** 1% del contexto, 1.536 chars por entrada; con muchos skills se **truncan descripciones en silencio** (las menos usadas primero). `/doctor` lo reporta.
4. **`.claude/rules/` con `paths:`** — reglas por ruta con carga perezosa: el mecanismo oficial para "muchas reglas sin coste". Sin equivalente en plugins (ahí: skills o hooks).
5. **Campo `memory` en subagentes** (`project` recomendado, committeable) — memoria persistente entre sesiones. Directo para el cronista.
6. **Campo `effort`** — segundo eje de coste además del modelo (mismo modelo, esfuerzo bajo para pasos mecánicos).
7. **`disallowedTools`** — denylist (se aplica antes que `tools`); más limpio cuando solo quieres quitar escritura o un MCP.
8. **Workflows dinámicos** — la versión oficial de nuestros pipelines: etapas con `schema` tipado, `pipeline()`, verificación adversaria, reanudables, distribuibles en el plugin (`workflows/`). Ojo: sus agentes corren en `acceptEdits`.
9. **Contrato de hooks exacto:** exit 1 NO bloquea; exit 2 ignora el JSON; Stop hook capado a 8 bloqueos; Bash bypasea los matchers de Write/Edit (mitigación: Stop hook + `git status --porcelain`); hooks corren también dentro de subagentes (con `agent_type` en el input → enforcement por tipo de agente); hooks aprietan pero nunca aflojan, incluso en bypassPermissions.
10. **`when_to_use`** en frontmatter de skills (separado de `description`, mismo presupuesto).
11. **`claude plugin details <name>`** — inventario oficial del coste en tokens de un plugin (always-on vs on-invoke): la herramienta para auditar el bloat de contexto de cada framework.
12. **`${CLAUDE_PLUGIN_DATA}`** — directorio persistente por plugin para estado/caches/venvs.
13. **`@import` no ahorra contexto** (los imports cargan al arranque igual); partir CLAUDE.md es organización, no ahorro.
14. **Anti-sobre-ingeniería del revisor** (documentado): *"A reviewer prompted to find gaps will usually report some, even when the work is sound"* — instruir a verificadores/auditores a reportar solo lo que afecta corrección o requisitos.
15. **CLAUDE.md corto es doctrina** con umbral: <200 líneas, *"Bloated CLAUDE.md files cause Claude to ignore your actual instructions!"*.

## Balance

- **21 reglas:** 6 con choque (2 a matar, 4 a corregir cláusulas) · 7 con respaldo oficial textual · el resto doctrina propia legítima que debe **etiquetarse como tal**.
- La lección de método queda como enmienda propuesta a PROC-003: **toda regla nueva del Canon nace citando su fuente** — `Fuente: oficial (URL)` o `Fuente: propia (CAS-xx)` — y ninguna convención propia se presenta como práctica de la industria.
