# Desviaciones declaradas — canon (el plugin de gobernanza)

> Sí: el Canon también se declara ante sí mismo. Si el gobernador no cumple sus propias
> reglas donde le aplican, ¿con qué cara audita?

**Contexto:** `canon/` empaqueta la ley (`CANON.md`), la experiencia (`CASUISTICAS.md`) y
el juez (agente `curador`). No es un framework de trabajo: es la capa de gobernanza.

| Regla | Situación | Estado | Motivo |
|---|---|---|---|
| `CANON-STRUCT-004` (anatomía de framework) | Sin `contratos/`, `normas/patrones.md` ni orquestador. | declarada (no aplica) | No es un motor con pipeline: su anatomía es ley + juez + informes. |
| Doctrina "CASUISTICAS no viaja con el Canon" | `CASUISTICAS.md` queda DENTRO del plugin, así que al instalarlo viaja. | declarada | En el marketplace interno es deseable (el curador la consulta como contexto de origen). Si el plugin se distribuyera fuera del ecosistema, habría que excluirla — decisión pendiente solo si ese día llega. |
| `CANON-BEHAV-002` (tier por agente) | El `curador` declara `model: sonnet` sin escalera formal de escalada. | declarada | Un solo agente de juicio; si un informe sale pobre, la escalada a opus es manual (decisión humana). Formalizarla cuando haya evidencia de necesidad. |
| `CANON-PROC-001` (telemetría) | El curador no registra eventos de telemetría todavía. | declarada | Pendiente: registrar cada auditoría (fm, fecha, drift encontrado) con el motor de `core/telemetria/`. |
