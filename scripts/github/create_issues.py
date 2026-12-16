#!/usr/bin/env python3
"""Crea etiquetas, hitos e issues de EcoShop en GitHub a partir de backlog.csv.

Por defecto NO crea nada: muestra lo que haría (simulación). Con --apply lo ejecuta con la CLI `gh`.

Uso:
  python scripts/github/create_issues.py                       # simulación
  python scripts/github/create_issues.py --apply --repo OWNER/REPO
  python scripts/github/create_issues.py --apply --repo OWNER/REPO --only repo,arquitectura
"""
import argparse, csv, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent

LABELS = {
    # tipo
    "feature": ("5B7F6B", "Nueva funcionalidad"), "fix": ("A65D57", "Corrección de un defecto"),
    "task": ("7A817C", "Configuración, infraestructura o datos"), "docs": ("8C9BA5", "Documentación"),
    # squad
    "backend": ("4F6D7A", "Squad Backend"), "frontend": ("6D8B74", "Squad Frontend"), "ia-datos": ("8E7DBE", "Squad IA y Datos"),
    "qa-devops": ("B08968", "Squad QA y DevOps"), "tech-lead": ("3D5A4C", "Tech Lead"), "producto": ("9A8F7A", "Coordinación de producto"),
    # prioridad
    "mvp": ("2F4A3C", "Entra en el MVP"), "mvp-basico": ("6F8F7A", "MVP con alcance mínimo"), "extra": ("C9B98A", "Solo si el MVP está estable"),
    # estado
    "bloqueado": ("A65D57", "Bloqueado por otra tarea"), "necesita-contrato": ("D1A054", "Depende de un cambio de contrato"),
    "decision-pendiente": ("D1A054", "Depende de una decisión del equipo"),
}
AREA_COLOR = "BFC7C1"

MILESTONES = {
    "S1": ("S1 · Cimientos", "2026-12-13"), "V01": ("v0.1 · Núcleo del MVP", "2026-12-20"),
    "S3": ("S3 · Compra y Copilot", "2026-12-27"), "V05": ("v0.5 · MVP completo", "2027-01-03"),
    "V10": ("v1.0 · Entrega", "2027-01-10"),
}
PRIO = {"mvp": "MVP", "mvp-basico": "MVP básico", "extra": "Extra"}
REFS = {
    "repo": "CONTRIBUTING.md y docs/proceso/GESTION_GITHUB.md", "arquitectura": "docs/arquitectura/ARQUITECTURA.md y docs/arquitectura/matriz-de-decisiones.md",
    "infra": "docs/infraestructura/INFRAESTRUCTURA.md", "datos": "docs/datos/METODOLOGIA_HUELLA.md", "interfaz": "docs/ui-ux/GUIA_UI_UX.md y docs/ui-ux/PATRONES_DE_DISENO.md",
    "cuentas": "docs/arquitectura/contratos/openapi.yaml (Auth)", "huella": "docs/datos/METODOLOGIA_HUELLA.md",
    "catalogo": "docs/arquitectura/contratos/openapi.yaml (Catalog)", "compra": "docs/arquitectura/contratos/openapi.yaml (Cart y Orders)",
    "copilot": "docs/arquitectura/contratos/ai-core.openapi.yaml y docs/arquitectura/ARQUITECTURA.md", "impacto": "docs/arquitectura/contratos/openapi.yaml (Impact)",
    "marca": "docs/arquitectura/contratos/openapi.yaml (Brand)", "contenido": "docs/ui-ux/GUIA_DE_CONTENIDO.md",
    "calidad": "docs/calidad/ESTRATEGIA_DE_PRUEBAS.md", "entrega": "docs/proceso/METODOLOGIA_DE_TRABAJO.md", "extras": "docs/producto/VISION_Y_PROPUESTA_DE_VALOR.md",
}

def sh(cmd, apply, capture=False):
    if not apply:
        print("   $ " + " ".join(cmd))
        return ""
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        sys.exit(f"Error ejecutando {' '.join(cmd[:4])}...\n{res.stderr}")
    return res.stdout.strip() if capture else ""

def load():
    with open(HERE / "backlog.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def order(rows):
    """Orden topológico respetando el orden del archivo: cada issue se crea después de sus dependencias."""
    by = {r["key"]: r for r in rows}
    done, out = set(), []
    def visit(r, stack=()):
        if r["key"] in done:
            return
        if r["key"] in stack:
            sys.exit(f"Dependencia circular en {r['key']}")
        for d in [x.strip() for x in r["depends"].split(",") if x.strip()]:
            visit(by[d], stack + (r["key"],))
        done.add(r["key"]); out.append(r)
    for r in rows:
        visit(r)
    return out

def body(r, numbers):
    deps = [x.strip() for x in r["depends"].split(",") if x.strip()]
    dep_txt = ", ".join(f"#{numbers[d]} ({d})" if d in numbers else d for d in deps) or "Ninguna"
    crit = "\n".join(f"- [ ] {c.strip()}" for c in r["criteria"].split("|") if c.strip())
    return f"""## Resultado esperado

{r['title']}.

## Criterios de aceptación

{crit}

## Diseño, contrato o documento asociado

{REFS.get(r['area'], 'docs/')}

## Dependencias

{dep_txt}

## Planificación

- ID del backlog inicial: `{r['key']}` (solo para planificar; las ramas usan el número de este issue)
- Squad: {r['squad']} · Prioridad: {PRIO[r['priority']]} · Hito: {MILESTONES[r['milestone']][0]}

## Definition of Ready

- [ ] Criterios verificables
- [ ] Contrato o diseño definido (si aplica)
- [ ] Dependencias identificadas
- [ ] Tamaño de pocos días y responsable asignado
"""

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true", help="Ejecutar de verdad (por defecto, solo simulación)")
    ap.add_argument("--repo", help="OWNER/REPO (obligatorio con --apply)")
    ap.add_argument("--only", help="Áreas separadas por coma, por ejemplo repo,arquitectura")
    ap.add_argument("--no-labels", action="store_true", help="No crear etiquetas ni hitos")
    args = ap.parse_args()
    if args.apply and not args.repo:
        sys.exit("--apply requiere --repo OWNER/REPO")
    repo = args.repo or "OWNER/REPO"
    rows = load()
    only = set(args.only.split(",")) if args.only else None
    areas = sorted({r["area"] for r in rows})

    print(f"{'EJECUTANDO' if args.apply else 'SIMULACIÓN'} sobre {repo}: {len(rows)} issues en el backlog\n")

    if not args.no_labels:
        print("== Etiquetas ==")
        for name, (color, desc) in LABELS.items():
            sh(["gh", "label", "create", name, "--repo", repo, "--color", color, "--description", desc, "--force"], args.apply)
        for a in areas:
            sh(["gh", "label", "create", f"area:{a}", "--repo", repo, "--color", AREA_COLOR, "--description", f"Área: {a}", "--force"], args.apply)
        print("\n== Hitos ==")
        existing = {}
        if args.apply:
            out = sh(["gh", "api", f"repos/{repo}/milestones?state=all&per_page=100"], True, capture=True)
            existing = {m["title"] for m in json.loads(out or "[]")}
        for code, (title, due) in MILESTONES.items():
            if title in existing:
                print(f"   (ya existe) {title}")
                continue
            sh(["gh", "api", f"repos/{repo}/milestones", "-X", "POST", "-f", f"title={title}", "-f", f"due_on={due}T23:59:59Z"], args.apply)

    print("\n== Issues ==")
    existing_titles = set()
    if args.apply:
        out = sh(["gh", "issue", "list", "--repo", repo, "--state", "all", "--limit", "1000", "--json", "title"], True, capture=True)
        existing_titles = {i["title"] for i in json.loads(out or "[]")}
    numbers, created, skipped = {}, 0, 0
    fake = 0
    for r in order(rows):
        if only and r["area"] not in only:
            continue
        if r["title"] in existing_titles:
            print(f"   (ya existe) {r['title']}")
            skipped += 1
            continue
        labels = [r["type"], r["squad"], r["priority"], f"area:{r['area']}"]
        cmd = ["gh", "issue", "create", "--repo", repo, "--title", r["title"], "--body", body(r, numbers),
               "--label", ",".join(labels), "--milestone", MILESTONES[r["milestone"]][0]]
        if args.apply:
            url = sh(cmd, True, capture=True)
            numbers[r["key"]] = int(url.rstrip("/").split("/")[-1])
            print(f"   #{numbers[r['key']]} {r['key']} {r['title']}")
        else:
            fake += 1
            numbers[r["key"]] = fake
            print(f"   [#{fake}] {r['key']} · {r['title']}  [{', '.join(labels)}] · {MILESTONES[r['milestone']][0]}")
        created += 1
    print(f"\nListo: {created} issues {'creados' if args.apply else 'por crear'}, {skipped} ya existían.")
    if not args.apply:
        print("Esto fue una simulación. Para crear de verdad: --apply --repo OWNER/REPO")

if __name__ == "__main__":
    main()
