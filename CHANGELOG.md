# Changelog — canon
## 1.12.0 (2026-12-07) · doctrina 2.3
- **Estado «en parte»:** `; falta — …` en la línea del candado declara qué parte de la regla no se intenta romper. Primer framework declarado: auditorias-bi (41 ADR: 4 bloqueadas del todo, 30 en parte, 5 sin nada que las impida, 2 no son reglas; 80 pruebas ejecutadas, ninguna rota).
- **QUAL-003 se comprueba ADR por ADR (CAS-37).** Nuevo `scripts/candados_adr.py`: cada ADR declara `**Candado:**` (fichero/prueba, «ninguno — motivo» o «no aplica — motivo») y el script comprueba que existe, que cita el ADR y, con `--ejecutar`, que la prueba pasa. Conectado al Curador como `CANON-QUAL-003/ADR` (no se silencia desde deviations.md). Primera medición: 54/54 ADR sin declarar en auditorias-bi, pbi-stack, cognos-pbi y fabric-stack.
## 1.11.0 (2026-10-18)
- **+CANON-BEHAV-004 (CAS-36): los candados se acotan al motor del caso.** Un hook aplica su doctrina solo a rutas de su motor (`.canon/caso.md`); sin caso, falla cerrado. Función común `core/scripts/motor_del_caso.py`.
## 1.10.0 (2026-08-04)
- +Corolario preload en STRUCT-005 (CAS-33): skills: embebe entero -> solo lo terse; lo extenso se referencia/RAG. +Aviso en STRUCT-006 (CAS-34): en plugin se ignoran hooks/mcpServers/permissionMode del frontmatter; Curador nuevo chequeo chk_campos_ignorados_plugin.
## 1.9.1 (2026-08-03)
- **El Curador deja de mirar para otro lado (el agujero que hacía parecer al Canon "ruido").** Dos checks endurecidos/añadidos:
  - **STRUCT-004 estricto:** la fuente de agentes DEBE estar en `agentes/` en la raíz. Antes el check buscaba a propósito las variantes enterradas (`*/03_Agentes`, `agente/03_agentes`, `framework/agentes`) y las daba por buenas — por eso nunca detectó la lógica enterrada de cognos/pbi/odoo. Ahora una fuente enterrada = drift.
  - **BEHAV-003 nuevo:** comprueba que cada agente generado declara `tools:`. Antes no se miraba; los agentes sin `tools` corren con todas las herramientas (radio de daño sin acotar).
## 1.9.0 (2026-08-03)
- **El tier no es un eje de escisión (CAS-32).** Cláusula nueva en el corolario de FORM-002: dos agentes que coinciden en los tres ejes (tools/artefacto/candados) pero difieren en la dureza de la tarea (haiku mecánico vs sonnet con juicio) **se fusionan igual**. El tier es un parámetro de la corrida — lo elige el orquestador al invocar (guiado por el clasificador) o la escalera de escalada —, no la identidad. Decisión de Magnos: "que prevalezca la regla". Aplicado: `constructor-tablas-simples`+`-complejas` → `constructor-tablas` en cognos-pbi.
## 1.8.1 (2026-08-03)
- **Arnés de prueba del rename:** el Curador gana el chequeo **STRUCT-010** (una rutina `model: none` en el cajon de agentes = drift; con nombre de juicio = doble drift) y nuevo `scripts/verificar_referencias.py` (integridad referencial: caza referencias del orquestador que quedan colgando y agentes huerfanos). Determinismo puro, sin ejecutar nada.
## 1.8.0 (2026-08-02)
- **La rutina entra como especie de primera clase (STRUCT-010).** Un paso del workflow lo ejecuta un agente (juicio, siempre con modelo) o una rutina (codigo determinista, `model: none`, en `rutinas/`, lanzada por Bash; su radio de dano vive en el Bash del orquestador). Forma con `fallback` agentico (determinismo primero).
  - Corolario en QUAL-001, fila en la anatomia STRUCT-004, punto 5 del vocabulario (una rutina no viste rol de juicio: un `auditor` sin modelo es un `recolector`), entradas de glosario.
  - **La especie no va en el nombre** (nada de `agn-`/`rut-`): repetiria el error del ordinal y es fragil (una rutina con respaldo puede volverse agente). Vive en la carpeta y en `tipo: agente|rutina`. Notacion hungara descartada.
  - Origen: CAS-31 (una pregunta de Magnos al renombrar cognos-pbi: "esto sin modelo, ¿que es?"). Escaneo: 14 fichas eran rutinas disfrazadas de agente (auditorias-bi 8/12).
- **Alinea el numero de doctrina con el del plugin:** el encabezado de CANON.md arrastraba 1.1 mientras el texto ya iba por 1.7; tabla de versiones completada (1.2-1.7).
## 1.7.0 (2026-08-02)
- **Corolario de escision en FORM-002 (CAS-30).** Dos agentes del mismo rol escinden si difieren en radio de dano/tools, tipo de artefacto o candados; se unifican si coinciden en los tres. El discriminador (BEHAV-003) ya era MUST. Circuito ascendente desde fabric-stack.
## 1.6.0 (2026-08-02)
- Auditoria de completitud del banco de casuisticas (peticion de Magnos). Canonizadas 3 reglas nuevas y 3 clausulas:
  - STRUCT-009: cero rutas absolutas en artefactos vivos (una ruta muerta en un hook = enforcement en silencio).
  - BEHAV-003: radio de dano — cada agente declara sus tools (minimo privilegio; el que no ejecuta no lleva Bash).
  - PROC-003: revision periodica de la spec del host (oficio del Curador).
  - Clausulas: estandar de hook (UTF-8/systemMessage/auto-limite/fallo-seguro) en QUAL-003; skill como puerta principal en STRUCT-006; recurso por MCP se declara en el plugin en STRUCT-007.
- +CAS-28 (rename detector de rutas absolutas) y CAS-29 (estandar de hooks); CAS-26 destilada.
# Changelog — canon
## 1.4.0 (2026-08-02)
- Skill `auditar-conformidad` corre en subagente aislado (`context: fork`) con herramientas acotadas.
- Manifiesto enriquecido (license). +CAS-26 (candidata: gap-analysis periódico contra la spec de la plataforma).
## 1.3.0 — skill de disparo por lenguaje natural.
## 1.2.0 — nomenclatura de casos {motor}.{id} + ubicación casos/.
## 1.1.0 — mecanismo de caso (.canon/caso.md) + convención de nombres.
## 1.0.0 — Canon acotado: vocabulario ratificado, cero decisiones abiertas.
## 0.x — nacimiento: ley + Curador + verificador determinista + primer informe.
