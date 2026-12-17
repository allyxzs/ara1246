import argparse, json, sys
from .core import chart_svg, demo_suppliers, diagnose
from .server import serve

TEXT = {
    "en": {"title": "ARA 1246 — Supplier Consultant (demo, 2026-12-17)",
           "risk": "risk", "cause": "probable cause", "bottlenecks": "bottlenecks",
           "none": "none", "summary": "suppliers · average risk",
           "critical": "critical", "worst": "hottest",
           "dim": {"delay": "delay", "defects": "defects", "cost": "cost",
                   "communication": "communication", "dependency": "dependency"},
           "sev": {"critical": "critical", "high": "high", "watch": "watch", "low": "low"}},
    "pt": {"title": "ARA 1246 — Consultor de Fornecedores (demo, 2026-12-17)",
           "risk": "risco", "cause": "causa provável", "bottlenecks": "gargalos",
           "none": "nenhum", "summary": "fornecedores · risco médio",
           "critical": "críticos", "worst": "mais quente",
           "dim": {"delay": "atraso", "defects": "defeitos", "cost": "custo",
                   "communication": "comunicação", "dependency": "dependência"},
           "sev": {"critical": "crítico", "high": "alto", "watch": "atenção", "low": "baixo"}},
    "es": {"title": "ARA 1246 — Consultor de Proveedores (demo, 2026-12-17)",
           "risk": "riesgo", "cause": "causa probable", "bottlenecks": "cuellos de botella",
           "none": "ninguno", "summary": "proveedores · riesgo medio",
           "critical": "críticos", "worst": "más caliente",
           "dim": {"delay": "retraso", "defects": "defectos", "cost": "coste",
                   "communication": "comunicación", "dependency": "dependencia"},
           "sev": {"critical": "crítico", "high": "alto", "watch": "atención", "low": "bajo"}},
}


def show(summary, lang="en"):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"])
    for s in summary["suppliers"]:
        dims = " ".join(f"{t['dim'][d]} {s['scores'][d]:.0f}"
                        for d in ("delay", "defects", "cost",
                                  "communication", "dependency"))
        bottlenecks = ", ".join(t["dim"][b] for b in s["bottlenecks"]) or t["none"]
        print(f"- {s['name']:<22} {t['risk']} {s['risk']:>5.1f} "
              f"({t['sev'][s['severity']]})  {dims}")
        print(f"  {t['bottlenecks']}: {bottlenecks} · {t['cause']}: {s['cause']} · "
              + "; ".join(f"{a['priority']} {a['action']} ({a['horizon_days']}d)"
                          for a in s["actions"][:3]))
    print(f"{summary['count']} {t['summary']} {summary['avg_risk']} · "
          f"{summary['severity_counts']['critical']} {t['critical']} · "
          f"{t['worst']}: {summary['worst_supplier']} ({summary['worst_risk']})")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1246 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1246")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "diagnose", "diagnosticar", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(diagnose(demo_suppliers()), a.lang); return 0
    if a.cmd in ("diagnose", "diagnosticar"):
        if not a.arg:
            print("usage: ara1246 diagnose exemplo/fornecedores.json",
                  file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(diagnose(data["suppliers"]), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_suppliers()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
