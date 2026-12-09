#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verificar_conformidad.py — los checks DETERMINISTAS del Curador (QUAL-001 aplicado
al propio gobernador: lo calculable va en script; el agente curador pone el juicio).

Uso:
    py verificar_conformidad.py <raiz-del-framework> [--json]

Qué hace:
1. Ejecuta cada check mecánico del Canon sobre el framework (presencia de anatomía,
   empaquetado, nomenclatura, andamios muertos, copias de conocimiento...).
2. Lee `<fm>/.canon/deviations.md` y extrae qué reglas están DECLARADAS.
3. Clasifica cada regla en los tres estados del Canon:
     conforme            — el check pasa
     desviacion_declarada — el check falla PERO la regla está declarada
     drift_silencioso    — el check falla y nadie lo declaró  <- la deuda a cazar
   (mas `info` para señales sin veredicto binario, que juzga el agente.)

Salida: informe legible por consola, o JSON con --json (para el agente curador).
Exit: 0 sin drift silencioso · 1 con drift silencioso · 2 error de uso.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from candados_adr import chk_qual_003_por_adr  # QUAL-003 ADR por ADR

# ---------------------------------------------------------------- helpers

def existe_alguno(raiz, *patrones):
    """True si algún glob (relativo a raiz) devuelve al menos un fichero."""
    for pat in patrones:
        try:
            if next(raiz.glob(pat), None) is not None:
                return True
        except (OSError, ValueError):
            pass
    return False


def listar(raiz, pat, limite=200):
    try:
        return [p for _, p in zip(range(limite), raiz.glob(pat))]
    except (OSError, ValueError):
        return []


# ---------------------------------------------------------------- checks
# Cada check devuelve (estado_bruto, evidencia):
#   "pasa" | "falla" | "info" | "n/a"

def chk_struct_006_plugin(fm):
    pj = fm / ".claude-plugin" / "plugin.json"
    if not pj.is_file():
        return "falla", "no existe .claude-plugin/plugin.json (no está empaquetado como plugin)"
    try:
        d = json.loads(pj.read_text(encoding="utf-8"))
        return "pasa", f"plugin '{d.get('name')}'" + (f" v{d['version']}" if d.get("version") else " (versión por commit)")
    except Exception as e:
        return "falla", f"plugin.json ilegible: {e}"


def chk_struct_006_version_fija(fm):
    """Trampa del versionado (doc oficial): con `version` fija en plugin.json, nadie
    recibe updates hasta subirla a mano. Para plugins internos en iteración, la doc
    recomienda dejarla sin declarar (cada commit cuenta como versión)."""
    pj = fm / ".claude-plugin" / "plugin.json"
    if not pj.is_file():
        return "n/a", "no es plugin"
    try:
        d = json.loads(pj.read_text(encoding="utf-8"))
    except Exception:
        return "n/a", "plugin.json ilegible (lo reporta el check de empaquetado)"
    if d.get("version"):
        return "falla", (f"`version: {d['version']}` FIJA en plugin.json — los updates no llegan "
                         "hasta subirla a mano; en iteración interna la doc manda dejarla sin declarar")
    return "pasa", "sin version fija: cada commit cuenta como versión (recomendación oficial para internos)"


def chk_canal_declaracion(fm):
    dv = fm / ".canon" / "deviations.md"
    if dv.is_file():
        return "pasa", ".canon/deviations.md presente"
    return "falla", "sin canal de declaración: TODA desviación de este fm es drift silencioso por definición"


def chk_struct_004_anatomia(fm):
    """v2.0: los agentes viven en `agents/` EN RAÍZ como ficheros autocontenidos
    (CANON-STRUCT-001 v2.0). Una carpeta enterrada sigue siendo drift."""
    agentes_raiz = bool(list((fm / "agents").glob("*.md")))
    enterrada = None
    if not agentes_raiz:
        for pat in ("*/03_[Aa]gentes", "agente/03_agentes", "framework/agentes", "*/agentes", "*/agents"):
            for d in fm.glob(pat):
                if d.is_dir() and list(d.glob("*.md")):
                    enterrada = d.relative_to(fm); break
            if enterrada:
                break
    entrada = existe_alguno(fm, "commands/*.md", "skills/*/SKILL.md") or (fm / "CLAUDE.md").is_file()
    readme = (fm / "README.md").is_file()
    if enterrada:
        return "falla", (f"agentes ENTERRADOS en '{enterrada}' — deben ser "
                         "'agents/' en la raíz (STRUCT-001/004 v2.0)")
    faltan = []
    if not agentes_raiz:
        faltan.append("agents/ (en raíz)")
    if not entrada:
        faltan.append("entrada (commands/, skills/ o CLAUDE.md)")
    if not readme:
        faltan.append("README.md")
    if faltan:
        return "falla", "faltan piezas base: " + ", ".join(faltan)
    return "pasa", "anatomía canónica v2.0 plana en raíz (agents/ autocontenido)"


def chk_behav_003_tools(fm):
    """BEHAV-003 (MUST): cada agente declara sus `tools`. Un agente sin `tools:` corre
    con TODAS las herramientas — radio de daño sin acotar. El Curador no lo miraba."""
    gen = list((fm / "agents").glob("*.md"))
    if not gen:
        return "n/a", "sin agents/ generados que evaluar"
    sin = [p.stem for p in gen
           if not re.search(r"^tools:\s*\S", p.read_text(encoding="utf-8", errors="ignore"), re.M)]
    if sin:
        return "falla", (f"{len(sin)}/{len(gen)} agentes SIN `tools:` (radio de daño sin "
                         f"acotar): {', '.join(sin[:5])}…")
    return "pasa", f"los {len(gen)} agentes declaran `tools`"


def chk_contr_001_contratos(fm):
    if existe_alguno(fm, "contratos/*.schema.json", "*/contratos/*.schema.json", "framework/contratos/*.schema.json"):
        return "pasa", "contratos con schema presentes"
    return "info", "sin contratos/*.schema.json — MUST solo si el pipeline es multi-etapa (juzga el curador)"


def chk_qual_002_patrones(fm):
    if existe_alguno(fm, "normas/patrones*.md", "*/normas/*PATTERNS*.md", "*/normas/patrones*.md", "framework/normas/patrones*.md"):
        return "pasa", "normas/patrones presentes"
    return "info", "sin normas/patrones.md — SHOULD; puede que el fm sea joven (juzga el curador)"


def chk_proc_002_adrs(fm):
    if existe_alguno(fm, "decisiones/ADR-*.md", "*/decisiones/ADR-*.md", "framework/decisiones/ADR-*.md", "agente/decisiones/ADR-*.md"):
        return "pasa", "ADRs presentes"
    return "info", "sin decisiones/ADR-* — SHOULD (juzga el curador)"


def chk_qual_003_candados(fm):
    hooks_plugin = (fm / "hooks" / "hooks.json").is_file()
    settings = fm / ".claude" / "settings.json"
    hooks_settings = False
    if settings.is_file():
        try:
            hooks_settings = bool(json.loads(settings.read_text(encoding="utf-8")).get("hooks"))
        except Exception:
            pass
    gates = existe_alguno(fm, "scripts/gate*.py", "scripts/validar*.py", "*/scripts/gate*.py", "*/scripts/validar*.py", "framework/scripts/validar*.py")
    partes = []
    if hooks_plugin or hooks_settings:
        partes.append("hooks cableados")
    if gates:
        partes.append("gates/validadores")
    if partes:
        return "pasa", " + ".join(partes)
    return "info", "sin hooks ni gates detectados — si el fm tiene normas verificables, esto es QUAL-003 incumplida (juzga el curador)"


def chk_form_001_ordinales(fm):
    dirs = [fm / "agents"]
    nombres = []
    for d in dirs:
        if d.is_dir():
            nombres += [p.stem for p in d.glob("*.md")]
    if not nombres:
        return "n/a", "sin agents/ de plugin que evaluar"
    con_ordinal = [n for n in nombres if re.match(r"^(?:[a-z]+-)?\d{2}[-_]", n)]
    if con_ordinal:
        return "falla", f"{len(con_ordinal)}/{len(nombres)} agentes con ordinal en la identidad: {', '.join(con_ordinal[:5])}…"
    return "pasa", f"{len(nombres)} agentes sin ordinal en la identidad"


def chk_struct_010_rutinas(fm):
    """STRUCT-010: una ficha con `model: none` en el cajón de AGENTES es una rutina mal
    ubicada (debe vivir en rutinas/). Un stem de juicio con model:none es doble drift."""
    JUICIO = ("auditor", "diagnosticador", "verificador", "mapeador", "arquitecto", "clasificador")
    fuentes = []
    for pat in ("agents/*.md", "agentes/*.md", "*/agentes/*.md", "*/0*_[Aa]gentes/*.md",
                "framework/agentes/*.md"):
        fuentes += list(fm.glob(pat))
    malubicadas, mienten = [], []
    for p in fuentes:
        try:
            txt = p.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        if re.search(r"^model:\s*none\b", txt, re.M):
            malubicadas.append(p.stem)
            if any(p.stem.split("-")[0].split("_")[-1].startswith(j) for j in JUICIO):
                mienten.append(p.stem)
    if not fuentes:
        return "n/a", "sin carpeta de agentes fuente que evaluar"
    if malubicadas:
        extra = f" (¡{len(mienten)} con nombre de juicio que MIENTE: {', '.join(mienten)}!)" if mienten else ""
        return "falla", (f"{len(malubicadas)} rutinas (model:none) en el cajón de agentes, "
                         f"deben ir a rutinas/: {', '.join(malubicadas[:6])}…{extra}")
    return "pasa", "agentes y rutinas bien separados (ningún model:none en agentes/)"


def chk_struct_001_fuente_unica(fm):
    """v2.0 (CANON-STRUCT-001): el fichero de agents/ ES la fuente. Drift:
    (a) carpeta fuente `agentes/` conviviendo con `agents/` (doble folder);
    (b) generador de definiciones vivo (generar_subagentes*);
    (c) SOMBRA: `.claude/agents/*.md` — la doc oficial dice que TAPA a los agentes
        homónimos del plugin ("project .claude/agents/ override same-named plugin agents")."""
    problemas = []
    if list((fm / "agentes").glob("*.md")):
        problemas.append("doble folder: existe `agentes/` fuente junto a `agents/` (colapsar)")
    gen = [p for p in listar(fm, "scripts/generar_subagentes*.py") + listar(fm, "*/generar_subagentes*.py")
           if "_cuarentena" not in str(p)]
    if gen:
        problemas.append(f"generador vivo: {gen[0].relative_to(fm)}")
    sombra = listar(fm, ".claude/agents/*.md")
    if sombra and (fm / ".claude-plugin" / "plugin.json").is_file():
        problemas.append(f"SOMBRA: .claude/agents/ con {len(sombra)} .md que tapan a los del plugin")
    elif sombra:
        problemas.append(f".claude/agents/ presente ({len(sombra)}) — en repo suelto debe ser la ÚNICA copia")
    if problemas:
        return "falla", " · ".join(problemas)
    return "pasa", "fuente única: agents/ autocontenido, sin doble folder, sin generador, sin sombra"


def chk_struct_005_copias_conocimiento(fm):
    sospechosas = []
    for p in listar(fm, "conocimiento/*.jsonl") + listar(fm, "*/conocimiento/*.jsonl"):
        try:
            if sum(1 for _ in p.open(encoding="utf-8")) > 50:
                sospechosas.append(p.name)
        except Exception:
            pass
    if sospechosas:
        return "falla", f"posibles copias locales de conocimiento extenso: {', '.join(sospechosas)}"
    return "pasa", "sin copias locales de conocimiento extenso"


def chk_rutas_absolutas(fm):
    """Transversal (lección del rename): rutas absolutas en configs/entradas VIVAS.

    Vivo = algo que se ejecuta o se carga (hooks, stubs, comandos). Las entradas de
    PERMISOS de settings.json con rutas muertas son inocuas (solo dejan de casar) —
    incluirlas sería que el detector llore lobo en cada fm para siempre.
    """
    afectados = []

    def escanear(nombre, texto):
        for m in re.finditer(r"[A-Za-z]:[/\\][^\s\"')]{10,}", texto):
            ruta = m.group(0).rstrip("\\/.,;:").replace("\\\\", "\\")
            if "PLUGIN_ROOT" in ruta or "PROJECT_DIR" in ruta:
                continue
            if not Path(ruta).exists():
                afectados.append(f"{nombre} -> {ruta[:70]}")
                return

    for p in listar(fm, ".claude/agents/*.md") + listar(fm, ".claude/commands/*.md") \
             + listar(fm, "hooks/hooks.json") + listar(fm, "commands/*.md"):
        try:
            escanear(p.name, p.read_text(encoding="utf-8"))
        except Exception:
            pass
    # de settings.json SOLO la sección hooks (los permisos muertos son inocuos)
    st = fm / ".claude" / "settings.json"
    if st.is_file():
        try:
            hooks = json.loads(st.read_text(encoding="utf-8")).get("hooks", {})
            escanear("settings.json[hooks]", json.dumps(hooks))
        except Exception:
            pass
    if afectados:
        return "falla", f"rutas absolutas MUERTAS en configs vivas: {'; '.join(afectados[:4])}"
    return "pasa", "sin rutas absolutas muertas en configs vivas (permisos obsoletos no cuentan)"


def chk_campos_ignorados_plugin(fm):
    """STRUCT-006: un subagente de plugin IGNORA en silencio los campos de frontmatter
    `hooks`, `mcpServers` y `permissionMode`. Declararlos ahí no hace nada (drift)."""
    if not (fm / ".claude-plugin" / "plugin.json").is_file():
        return "n/a", "no es plugin"
    IGN = ("hooks", "mcpServers", "permissionMode")
    malos = []
    for p in list((fm / "agents").glob("*.md")):
        lns = p.read_text(encoding="utf-8", errors="ignore").splitlines()
        try:
            cierre = lns.index("---", 1)
        except ValueError:
            continue
        for l in lns[1:cierre]:
            k = l.split(":", 1)[0].strip()
            if k in IGN:
                malos.append(f"{p.stem}:{k}")
    if malos:
        return "falla", ("campos de frontmatter ignorados en plugin (no hacen nada): "
                         + ", ".join(malos[:5]))
    return "pasa", "sin campos ignorados en el frontmatter de agentes"


CHECKS = [
    ("CANON-STRUCT-006", "empaquetado como plugin", chk_struct_006_plugin),
    ("CANAL",            "canal de declaración (.canon/deviations.md)", chk_canal_declaracion),
    ("CANON-STRUCT-004", "anatomía base del framework", chk_struct_004_anatomia),
    ("CANON-CONTR-001",  "contratos como frontera", chk_contr_001_contratos),
    ("CANON-QUAL-002",   "patrones documentados", chk_qual_002_patrones),
    ("CANON-PROC-002",   "ADRs (paper trail)", chk_proc_002_adrs),
    ("CANON-QUAL-003",   "candados por máquina (hooks/gates)", chk_qual_003_candados),
    # id propio: una mención suelta de QUAL-003 en deviations.md no puede silenciarlo; cada ADR
    # declara su deuda en su propia línea **Candado:** ninguno — motivo
    ("CANON-QUAL-003/ADR", "candado de cada ADR (qué lo hace cumplir)", chk_qual_003_por_adr),
    ("CANON-FORM-001",   "identidad sin ordinal", chk_form_001_ordinales),
    ("CANON-BEHAV-003",  "radio de daño: cada agente declara tools", chk_behav_003_tools),
    ("CANON-STRUCT-006", "sin campos ignorados en plugin (hooks/mcpServers/permissionMode)", chk_campos_ignorados_plugin),
    ("CANON-STRUCT-010", "agentes vs rutinas (juicio/determinismo)", chk_struct_010_rutinas),
    ("CANON-STRUCT-001", "fuente única (sin doble folder, sin generador, sin sombra)", chk_struct_001_fuente_unica),
    ("CANON-STRUCT-006", "versionado del plugin (sin version fija en internos)", chk_struct_006_version_fija),
    ("CANON-STRUCT-005", "sin copias de conocimiento extenso", chk_struct_005_copias_conocimiento),
    ("TRANSVERSAL",      "sin rutas absolutas muertas", chk_rutas_absolutas),
]


def reglas_declaradas(fm):
    dv = fm / ".canon" / "deviations.md"
    if not dv.is_file():
        return set()
    t = dv.read_text(encoding="utf-8")
    ids = set(re.findall(r"CANON-[A-Z]+-\d{3}", t))
    # una entrada tachada/resuelta ya no cuenta como declaración activa
    activas = set()
    for rid in ids:
        for ln in t.splitlines():
            if rid in ln and "resuelta" not in ln.lower() and "~~" not in ln.split(rid)[0][-20:]:
                activas.add(rid)
                break
    return activas


def main():
    if len(sys.argv) < 2:
        sys.exit("uso: verificar_conformidad.py <raiz-del-framework> [--json]")
    fm = Path(sys.argv[1]).resolve()
    if not fm.is_dir():
        sys.exit(f"no existe: {fm}")
    como_json = "--json" in sys.argv

    declaradas = reglas_declaradas(fm)
    resultados = []
    for regla, titulo, fn in CHECKS:
        try:
            bruto, evidencia = fn(fm)
        except Exception as e:
            bruto, evidencia = "info", f"check no ejecutable: {e}"
        if bruto == "falla":
            estado = "desviacion_declarada" if regla in declaradas else "drift_silencioso"
        elif bruto == "pasa":
            estado = "conforme"
        else:
            estado = bruto  # info | n/a
        resultados.append({"regla": regla, "titulo": titulo, "estado": estado, "evidencia": evidencia})

    drift = [r for r in resultados if r["estado"] == "drift_silencioso"]
    salida = {
        "framework": fm.name,
        "ruta": str(fm),
        "declaradas_activas": sorted(declaradas),
        "resultados": resultados,
        "resumen": {
            "conforme": sum(1 for r in resultados if r["estado"] == "conforme"),
            "desviacion_declarada": sum(1 for r in resultados if r["estado"] == "desviacion_declarada"),
            "drift_silencioso": len(drift),
            "info": sum(1 for r in resultados if r["estado"] in ("info", "n/a")),
        },
    }

    if como_json:
        print(json.dumps(salida, indent=2, ensure_ascii=False))
    else:
        print(f"\n== Conformidad de {fm.name} ==")
        iconos = {"conforme": "OK ", "desviacion_declarada": "DEC", "drift_silencioso": "DRF", "info": "?  ", "n/a": "-  "}
        for r in resultados:
            print(f"  [{iconos[r['estado']]}] {r['regla']:<18} {r['titulo']}")
            print(f"        {r['evidencia']}")
        s = salida["resumen"]
        print(f"\n  conforme={s['conforme']}  declaradas={s['desviacion_declarada']}  "
              f"DRIFT SILENCIOSO={s['drift_silencioso']}  a-juicio={s['info']}")
    return 1 if drift else 0


if __name__ == "__main__":
    sys.exit(main())
