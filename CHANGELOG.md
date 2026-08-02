# Changelog — canon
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
