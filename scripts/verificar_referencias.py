# -*- coding: utf-8 -*-
"""verificar_referencias.py — integridad referencial del cableado de un framework.

Es el test que caza un rename mal hecho: una referencia del orquestador que quedó
colgando (apunta a un nombre que ya no existe) o un agente/rutina huérfano (existe el
fichero pero nadie lo invoca). No ejecuta nada — es determinismo puro (QUAL-001).

  py verificar_referencias.py <ruta-framework>

Exit 0 si el cableado está íntegro; 1 si hay referencias colgando (huérfanos = aviso).
"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

# stems de rol canónicos (Apéndice A del Canon) — una palabra que empiece por uno de estos,
# entre backticks, es una invocación de agente/rutina, no prosa.
STEMS = ("orquestador", "arquitecto", "extractor", "descubridor", "inventariador",
         "mapeador", "clasificador", "contador", "capturador", "ejecutor", "parser",
         "parseador", "analizador", "constructor", "migrador", "diagnosticador",
         "redactor", "verificador", "corrector", "auditor", "pulidor", "recolector",
         "cronista")


def hallar_fuentes(fm):
    """Devuelve (orquestador_path, {nombre: path}) de agentes+rutinas fuente."""
    cand_dirs = []
    for pat in ("agentes", "rutinas"):
        cand_dirs += [d for d in fm.rglob(pat) if d.is_dir() and ".git" not in d.parts]
    # frameworks legacy con carpeta ordinal (03_Agentes)
    for d in fm.rglob("0*_[Aa]gentes"):
        if d.is_dir() and ".git" not in d.parts:
            cand_dirs.append(d)
    nombres, orq = {}, None
    for d in cand_dirs:
        for p in d.glob("*.md"):
            st = p.stem
            if "orquestador" in st.lower():
                orq = p
            else:
                nombres[st] = p
    return orq, nombres


def refs_en(texto):
    """Tokens entre backticks que parecen nombre de agente/rutina (empiezan por un stem)."""
    out = set()
    for tok in re.findall(r"`([a-z][a-z0-9]+(?:-[a-z0-9]+)*)`", texto):
        base = tok.split("-")[0]
        if base in STEMS:
            out.add(tok)
    return out


def main():
    if len(sys.argv) < 2:
        sys.exit("uso: py verificar_referencias.py <ruta-framework>")
    fm = Path(sys.argv[1]).resolve()
    orq, nombres = hallar_fuentes(fm)
    if orq is None:
        print(f"n/a  {fm.name}: no se encontró orquestador fuente")
        return 0
    validos = set(nombres) | {orq.stem}
    texto_orq = orq.read_text(encoding="utf-8", errors="ignore")
    refs = refs_en(texto_orq)

    colgando = sorted(r for r in refs if r not in validos)
    # huérfano: fichero cuyo stem no aparece NUNCA (ni suelto) en el orquestador
    huerfanos = sorted(n for n in nombres if n not in texto_orq)

    print(f"── {fm.name}: {len(nombres)} agentes/rutinas · {len(refs)} referencias en el orquestador")
    if colgando:
        print(f"  ✗ COLGANDO ({len(colgando)}) — el orquestador invoca nombres que no existen:")
        for c in colgando:
            print(f"      `{c}`")
    else:
        print("  ✓ toda referencia del orquestador resuelve a un fichero real")
    if huerfanos:
        print(f"  ⚠ huérfanos ({len(huerfanos)}) — existen pero el orquestador no los nombra: {', '.join(huerfanos)}")
    return 1 if colgando else 0


if __name__ == "__main__":
    sys.exit(main())
