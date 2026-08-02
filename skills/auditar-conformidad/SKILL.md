---
name: auditar-conformidad
description: Audita un framework del ecosistema contra el Canon (la constitución de arquitectura) y emite el informe de conformidad con los tres estados — conforme, desviación declarada, drift silencioso. Usar cuando el usuario diga "audita este framework contra el canon", "informe de conformidad", "¿este fm cumple el canon?", "busca drift en", "pasa el curador por", o pida revisar la salud arquitectónica de un framework o de todo el ecosistema.
---

# Auditar conformidad contra el Canon

Este es el disparo por lenguaje natural del **Curador**. El flujo es EXACTAMENTE el del
comando `/canon:auditar` — no dupliques doctrina: síguela de la fuente.

1. **Insumo** (pídelo si falta): ruta del framework a auditar (o lista, una invocación
   por framework).
2. **Flujo:** checks deterministas primero
   (`py "${CLAUDE_PLUGIN_ROOT}/scripts/verificar_conformidad.py" <fm> --json`), después el
   agente `curador` juzga lo no-calculable contra `${CLAUDE_PLUGIN_ROOT}/CANON.md` y
   escribe el informe en `<ecosistema>/canon/informes/<fm>_<fecha>.md`.
3. **Límites duros:** el Curador es SOLO LECTURA sobre el framework auditado — lo urgente
   se REPORTA con severidad, no se arregla · toda observación cita su ID de regla · si el
   Canon no cubre el caso, eso es una candidata a casuística, no licencia para improvisar.
