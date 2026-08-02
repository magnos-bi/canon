---
description: "Audita un framework contra el Canon (solo lectura): checks deterministas + juicio del Curador → informe de conformidad con los tres estados (conforme / desviación declarada / drift silencioso)."
argument-hint: "<ruta del framework a auditar>"
---

# Auditar un framework contra el Canon

Argumentos recibidos: $ARGUMENTS
*(Si falta la ruta del framework, pídesela al humano.)*

## Flujo

1. **Checks deterministas** (QUAL-001 — lo calculable en script):

   ```
   py "${CLAUDE_PLUGIN_ROOT}/scripts/verificar_conformidad.py" <fm> --json
   ```

2. **Lanza al agente `curador`** (subagente de este plugin) con: la ruta del fm, el JSON
   del paso 1, y la instrucción de dónde escribir el informe (paso 3). El curador lee
   `${CLAUDE_PLUGIN_ROOT}/CANON.md`, juzga lo no-calculable y redacta.

3. **Destino del informe:** `<raiz-del-ecosistema>/canon/informes/<fm>_<AAAA-MM-DD>.md`,
   donde la raíz del ecosistema es la carpeta que contiene al fm auditado (los fm viven
   como hermanos de `canon/`). Si el fm está fuera del ecosistema (p. ej. WSL u otra
   ubicación), pregunta al humano dónde dejar el informe antes de escribir.

4. **Devuelve al humano** el veredicto global + el drift silencioso (si lo hay) + la ruta
   del informe. Sin pegar el informe entero en la conversación salvo que lo pida.

## Reglas duras

- **El Curador NO edita el framework auditado.** Si durante la auditoría se detecta algo
  urgente (un candado muerto, un hook roto), se REPORTA con severidad — no se arregla.
- Auditar varios fm = una invocación por fm (informes separados). El resumen transversal
  (drift repetido entre fm → regla que falta) se pide aparte cuando existan ≥2 informes.
