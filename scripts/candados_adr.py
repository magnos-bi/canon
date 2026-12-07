#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
candados_adr.py — ¿qué hace cumplir cada ADR? (CANON-QUAL-003 comprobado ADR por ADR)

Un ADR que impone una regla y que nada comprueba es papel: el agente lo lee y puede saltárselo.
Este script no se fía de lo que diga el ADR ni de lo que diga un agente: cada ADR declara su
candado en una línea de cabecera y el script COMPRUEBA que ese candado existe y apunta a él.

Línea que cada ADR lleva en su cabecera (una de las tres):

    **Candado:** pruebas/probar.py::nombre_de_la_prueba, scripts/hook_x.py
    **Candado:** pruebas/probar.py::nombre; falta — <qué parte de la regla no se intenta romper>
    **Candado:** ninguno — <por qué no hay nada que lo compruebe todavía>
    **Candado:** no aplica — <por qué no es una regla: p. ej. registra una retirada>

Qué comprueba de cada elemento declarado (rutas relativas a la raíz del framework):
  1. el fichero existe;
  2. el fichero —o, si es `fichero::prueba`, el cuerpo de esa prueba— nombra el ADR («ADR-008»).
     Así no vale apuntar a un fichero cualquiera: el candado y el ADR se citan mutuamente;
  3. con --ejecutar, cada prueba declarada se ejecuta y tiene que pasar (una prueba omitida NO
     pasa). El framework dice cómo se lanza una prueba en `.canon/candados.json`:
         {"ejecutar_prueba": "py pruebas/probar.py --solo {prueba}"}

Estado de cada ADR:
  controlado   — todo lo declarado existe, nombra el ADR y (con --ejecutar) sus pruebas pasan
  parcial      — como controlado, pero declara «; falta — …»: una parte de la regla no se intenta romper
  roto         — declara un candado que no existe, no nombra el ADR o cuya prueba falla
  papel        — declara «ninguno» con su motivo: deuda conocida, a la vista
  no_aplica    — declara «no aplica» con su motivo: no es una regla
  sin_declarar — no tiene la línea, o «ninguno»/«no aplica» sin motivo
  retirado     — su estado es sustituido, retirado, descartado o rechazado (no en parte)

Uso:
    py candados_adr.py <raiz-del-framework> [--ejecutar] [--json]
Exit: 0 sin ADR roto ni sin declarar · 1 si hay alguno · 2 error de uso.
"""
import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

for _s in ("stdout", "stderr"):
    try:
        getattr(sys, _s).reconfigure(encoding="utf-8")
    except Exception:
        pass

RE_CANDADO = re.compile(r"^\s*[-*]?\s*\*\*Candado:\*\*\s*(.+?)\s*$", re.M | re.I)
RE_ESTADO = re.compile(r"\*\*Estado:?\*\*:?\s*([^\n]+)", re.I)
RE_RETIRADO = re.compile(r"^\s*(sustituid[oa]|retirad[oa]|descartad[oa]|rechazad[oa]|obsolet[oa])\b", re.I)
RE_TITULO = re.compile(r"^#\s+(.+)$", re.M)
RE_SIN_CANDADO = re.compile(r"^(ninguno|no aplica)\b\s*[—–:-]*\s*(.*)$", re.I)
CARPETAS_CANDIDATOS = ("scripts", "hooks", "pruebas", "tests", "contratos", "rutinas")


def adrs_de(fm):
    vistos = {}
    for pat in ("decisiones/ADR-*.md", "*/decisiones/ADR-*.md"):
        for p in sorted(fm.glob(pat)):
            m = re.match(r"(ADR-\d+)", p.name)
            if m and m.group(1) not in vistos:
                vistos[m.group(1)] = p
    return vistos


def cuerpo_prueba(texto, nombre):
    """El código de `def nombre(` hasta la siguiente definición de primer nivel."""
    m = re.search(rf"^def {re.escape(nombre)}\s*\(", texto, re.M)
    if not m:
        return None
    fin = re.search(r"^(?:@|def |class |if __name__)", texto[m.end():], re.M)
    return texto[m.start(): m.end() + fin.start()] if fin else texto[m.start():]


def nombra(texto, adr_id):
    num = int(adr_id.split("-")[1])
    return re.search(rf"ADR-0*{num}(?!\d)", texto) is not None


def config(fm):
    f = fm / ".canon" / "candados.json"
    if f.is_file():
        try:
            return json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def ejecutar_prueba(fm, plantilla, prueba):
    cmd = plantilla.replace("{prueba}", prueba)
    try:
        r = subprocess.run(shlex.split(cmd, posix=False), cwd=fm, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=900)
    except Exception as e:
        return False, f"no se pudo lanzar ({e})"
    salida = (r.stdout or "") + (r.stderr or "")
    if r.returncode != 0:
        return False, "falla"
    if "omitida" in salida.lower():
        return False, "omitida (no cuenta como pasada)"
    return True, "pasa"


def candidatos(fm, adr_id):
    out = []
    for c in CARPETAS_CANDIDATOS:
        d = fm / c
        if not d.is_dir():
            continue
        for p in d.rglob("*"):
            if p.is_file() and p.suffix in (".py", ".ps1", ".json", ".js", ".ts") and "__pycache__" not in p.parts:
                try:
                    if nombra(p.read_text(encoding="utf-8", errors="ignore"), adr_id):
                        out.append(p.relative_to(fm).as_posix())
                except OSError:
                    pass
    return sorted(out)


def evaluar_adr(fm, adr_id, ruta, cfg, ejecutar):
    texto = ruta.read_text(encoding="utf-8", errors="ignore")
    tit = RE_TITULO.search(texto)
    fila = {"adr": adr_id, "fichero": ruta.relative_to(fm).as_posix(),
            "titulo": tit.group(1).strip() if tit else ruta.stem, "elementos": []}
    est = RE_ESTADO.search(texto[:1500])
    if est and RE_RETIRADO.search(est.group(1)) and "en parte" not in est.group(1).lower():
        fila.update(estado="retirado", motivo=est.group(1).strip()[:120])
        return fila
    m = RE_CANDADO.search(texto[:3000])
    if not m:
        fila.update(estado="sin_declarar", motivo="no tiene la línea **Candado:**",
                    candidatos=candidatos(fm, adr_id))
        return fila
    decl = m.group(1).strip()
    falta = ""
    mf = re.search(r";\s*falta\s*[—–:-]+\s*(.*)$", decl, re.I)
    if mf:
        falta, decl = mf.group(1).strip(), decl[:mf.start()].strip()
    s = RE_SIN_CANDADO.match(decl)
    if s:
        tipo, motivo = s.group(1).lower(), s.group(2).strip()
        if not motivo:
            fila.update(estado="sin_declarar", motivo=f"«{tipo}» sin motivo", candidatos=candidatos(fm, adr_id))
        else:
            fila.update(estado="papel" if tipo == "ninguno" else "no_aplica", motivo=motivo)
        return fila
    fallos = []
    for item in [x.strip().strip("`") for x in decl.split(",") if x.strip()]:
        fichero, _, prueba = item.partition("::")
        el = {"elemento": item}
        p = fm / fichero
        if not p.is_file():
            el["resultado"] = "no existe"
        else:
            t = p.read_text(encoding="utf-8", errors="ignore")
            if prueba:
                cuerpo = cuerpo_prueba(t, prueba)
                if cuerpo is None:
                    el["resultado"] = "la prueba no existe en el fichero"
                elif not nombra(cuerpo, adr_id):
                    el["resultado"] = f"la prueba no nombra {adr_id}"
                elif ejecutar:
                    plantilla = cfg.get("ejecutar_prueba")
                    if not plantilla:
                        el["resultado"] = "no se puede ejecutar: falta ejecutar_prueba en .canon/candados.json"
                    else:
                        ok, txt = ejecutar_prueba(fm, plantilla, prueba)
                        el["resultado"] = "ok" if ok else f"prueba {txt}"
                else:
                    el["resultado"] = "ok (sin ejecutar)"
            else:
                el["resultado"] = "ok" if nombra(t, adr_id) else f"el fichero no nombra {adr_id}"
        if not el["resultado"].startswith("ok"):
            fallos.append(f"{item}: {el['resultado']}")
        fila["elementos"].append(el)
    if not fila["elementos"]:
        fila.update(estado="sin_declarar", motivo="línea **Candado:** vacía", candidatos=candidatos(fm, adr_id))
    elif fallos:
        fila.update(estado="roto", motivo="; ".join(fallos))
    elif falta:
        fila.update(estado="parcial", motivo="falta: " + falta)
    else:
        fila.update(estado="controlado", motivo="comprobado" + ("" if ejecutar else " (pruebas sin ejecutar)"))
    return fila


ORDEN = ("roto", "sin_declarar", "papel", "parcial", "controlado", "no_aplica", "retirado")


def evaluar(fm, ejecutar=False):
    cfg = config(fm)
    filas = [evaluar_adr(fm, a, r, cfg, ejecutar) for a, r in sorted(adrs_de(fm).items(),
                                                                       key=lambda kv: int(kv[0].split("-")[1]))]
    resumen = {k: sum(1 for f in filas if f["estado"] == k) for k in ORDEN}
    return {"framework": fm.name, "ejecutadas": ejecutar, "total": len(filas), "resumen": resumen, "adrs": filas}


def resumen_texto(res):
    s = res["resumen"]
    return (f"{res['total']} ADR: {s['controlado']} controlados · {s['parcial']} en parte · {s['roto']} rotos · {s['sin_declarar']} sin declarar · "
            f"{s['papel']} papel · {s['no_aplica']} no aplica · {s['retirado']} retirados")


def chk_qual_003_por_adr(fm):
    """Para verificar_conformidad.py: el check estático (no ejecuta pruebas)."""
    res = evaluar(fm, ejecutar=False)
    if not res["total"]:
        return "n/a", "sin ADR"
    malos = [f["adr"] for f in res["adrs"] if f["estado"] in ("roto", "sin_declarar")]
    txt = resumen_texto(res)
    if malos:
        return "falla", f"{txt}. Detalle: py canon/scripts/candados_adr.py {fm.name}"
    return "pasa", txt


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    fm = Path(args[0]).resolve()
    if not fm.is_dir():
        print(f"no existe: {fm}", file=sys.stderr)
        return 2
    res = evaluar(fm, ejecutar="--ejecutar" in sys.argv)
    if "--json" in sys.argv:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        nombres = {"controlado": "CONTROLADO", "parcial": "EN PARTE", "roto": "ROTO", "sin_declarar": "SIN DECLARAR", "papel": "PAPEL",
                   "no_aplica": "no aplica", "retirado": "retirado"}
        print(f"\n== ¿Qué hace cumplir cada ADR de {res['framework']}? ==")
        for estado in ORDEN:
            filas = [f for f in res["adrs"] if f["estado"] == estado]
            if not filas:
                continue
            print(f"\n{nombres[estado]} ({len(filas)})")
            for f in filas:
                print(f"  {f['adr']}  {f['titulo'][:90]}")
                if estado not in ("controlado",):
                    print(f"          {f['motivo'][:160]}")
                if f.get("candidatos"):
                    print(f"          candidatos (citan el ADR, sin comprobar que lo hagan cumplir): "
                          f"{', '.join(f['candidatos'][:4])}{' …' if len(f['candidatos']) > 4 else ''}")
        print("\n" + resumen_texto(res))
    malos = res["resumen"]["roto"] + res["resumen"]["sin_declarar"]
    return 1 if malos else 0


if __name__ == "__main__":
    sys.exit(main())
