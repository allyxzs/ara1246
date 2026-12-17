"""Core of ARA 1246 Supplier Consultant.

Diagnoses supplier bottlenecks across five dimensions (delay, defects,
cost, communication, dependency), scores severity, points to a probable
cause and produces prioritized improvement actions. Pure standard library,
deterministic, offline. Scores are risk scores: 0 = healthy, 100 = worst.
"""
from collections import Counter
from xml.sax.saxutils import escape

DIMENSIONS = ("delay", "defects", "cost", "communication", "dependency")
WEIGHTS = {"delay": 0.28, "defects": 0.28, "cost": 0.16,
           "communication": 0.12, "dependency": 0.16}

# Primary and secondary improvement action per dimension (codes; the UI
# and CLI translate them, so the API stays language-neutral).
ACTIONS = {
    "delay": ("act_delay_sla", "act_delay_forecast"),
    "defects": ("act_defect_8d", "act_defect_inspection"),
    "cost": ("act_cost_benchmark", "act_cost_tender"),
    "communication": ("act_comm_sla", "act_comm_channel"),
    "dependency": ("act_dep_second", "act_dep_split"),
}

FIELDS = ("avg_delay_days", "late_pct", "defect_pct", "price_premium_pct",
          "response_hours", "dependency_pct")


def _clamp(value, low=0.0, high=100.0):
    return max(low, min(high, float(value)))


def _num(supplier, field):
    value = supplier.get(field, 0)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{supplier.get('name', '?')}: {field} must be a number")
    return float(value)


def validate(suppliers):
    if not isinstance(suppliers, list) or not suppliers:
        raise ValueError("no suppliers")
    for s in suppliers:
        if not isinstance(s, dict) or not str(s.get("name", "")).strip():
            raise ValueError("supplier without name")
        delay = _num(s, "avg_delay_days")
        late = _num(s, "late_pct")
        defect = _num(s, "defect_pct")
        premium = _num(s, "price_premium_pct")
        response = _num(s, "response_hours")
        dependency = _num(s, "dependency_pct")
        if delay < 0 or response < 0:
            raise ValueError(f"{s['name']}: delay/response cannot be negative")
        for label, value in (("late_pct", late), ("defect_pct", defect),
                             ("dependency_pct", dependency)):
            if not 0 <= value <= 100:
                raise ValueError(f"{s['name']}: {label} must be between 0 and 100")
        if not -100 <= premium <= 500:
            raise ValueError(f"{s['name']}: price_premium_pct out of range")


def dimension_scores(supplier):
    """Risk score 0-100 per dimension (higher = bigger bottleneck)."""
    delay = _clamp(_num(supplier, "avg_delay_days") * 6
                   + _num(supplier, "late_pct") * 0.5)
    defects = _clamp(_num(supplier, "defect_pct") * 12)
    cost = _clamp(_num(supplier, "price_premium_pct") * 4)
    communication = _clamp((_num(supplier, "response_hours") - 4) * 2)
    dependency = _clamp(_num(supplier, "dependency_pct") * 1.1)
    return {"delay": round(delay, 1), "defects": round(defects, 1),
            "cost": round(cost, 1), "communication": round(communication, 1),
            "dependency": round(dependency, 1)}


def severity_of(risk):
    if risk >= 65:
        return "critical"
    if risk >= 45:
        return "high"
    if risk >= 25:
        return "watch"
    return "low"


def probable_cause(scores, risk):
    if risk < 25:
        return "cause_healthy"
    if scores["delay"] >= 55 and scores["communication"] >= 55:
        return "cause_combo_delay_comm"
    if scores["dependency"] >= 70 and scores["cost"] >= 45:
        return "cause_combo_lockin"
    top = max(DIMENSIONS, key=lambda d: scores[d])
    return "cause_" + top


def supplier_actions(name, scores):
    """Prioritized improvement actions for one supplier."""
    actions = []
    for dim in DIMENSIONS:
        score = scores[dim]
        if score < 40:
            continue
        codes = [ACTIONS[dim][0]] + ([ACTIONS[dim][1]] if score >= 70 else [])
        for code in codes:
            if score >= 65:
                priority, horizon = "P1", 14
            elif score >= 50:
                priority, horizon = "P2", 30
            else:
                priority, horizon = "P3", 60
            actions.append({
                "supplier": name, "dimension": dim, "score": score,
                "priority": priority, "horizon_days": horizon,
                "impact": round(score * WEIGHTS[dim], 1), "action": code,
            })
    if not actions:
        actions.append({
            "supplier": name, "dimension": "none", "score": 0.0,
            "priority": "P3", "horizon_days": 90, "impact": 0.0,
            "action": "act_monitor",
        })
    def order(a):
        rank = ACTIONS[a["dimension"]].index(a["action"]) \
            if a["dimension"] in ACTIONS else 0
        return (-a["impact"], a["supplier"], a["dimension"], rank)
    actions.sort(key=order)
    return actions


def diagnose_supplier(supplier):
    scores = dimension_scores(supplier)
    risk = round(sum(scores[d] * WEIGHTS[d] for d in DIMENSIONS), 1)
    bottlenecks = [d for d in DIMENSIONS if scores[d] >= 45]
    bottlenecks.sort(key=lambda d: -scores[d])
    top = max(DIMENSIONS, key=lambda d: scores[d])
    return {
        "name": str(supplier["name"]),
        "category": str(supplier.get("category", "")),
        "inputs": {f: _num(supplier, f) for f in FIELDS},
        "scores": scores,
        "risk": risk,
        "severity": severity_of(risk),
        "top_bottleneck": top,
        "bottlenecks": bottlenecks,
        "cause": probable_cause(scores, risk),
        "actions": supplier_actions(str(supplier["name"]), scores),
    }


def diagnose(suppliers):
    validate(suppliers)
    diagnosed = [diagnose_supplier(s) for s in suppliers]
    diagnosed.sort(key=lambda d: (-d["risk"], d["name"]))
    counts = Counter(d["severity"] for d in diagnosed)
    bottleneck_counts = {dim: sum(1 for d in diagnosed if dim in d["bottlenecks"])
                         for dim in DIMENSIONS}
    all_actions = [a for d in diagnosed for a in d["actions"]
                   if a["action"] != "act_monitor"]
    all_actions.sort(key=lambda a: (-a["impact"], a["supplier"], a["dimension"],
                                    ACTIONS[a["dimension"]].index(a["action"])))
    avg_risk = round(sum(d["risk"] for d in diagnosed) / len(diagnosed), 1)
    return {
        "agent": "ara1246", "date": "2026-12-17",
        "count": len(diagnosed),
        "avg_risk": avg_risk,
        "severity_counts": {k: counts.get(k, 0)
                            for k in ("critical", "high", "watch", "low")},
        "bottleneck_counts": bottleneck_counts,
        "worst_supplier": diagnosed[0]["name"],
        "worst_risk": diagnosed[0]["risk"],
        "top_actions": all_actions[:8],
        "suppliers": diagnosed,
    }


def demo_suppliers():
    return [
        {"name": "Prisma Componentes", "category": "electronics",
         "avg_delay_days": 9, "late_pct": 58, "defect_pct": 6.4,
         "price_premium_pct": 18, "response_hours": 72, "dependency_pct": 82},
        {"name": "Terra Química", "category": "chemicals",
         "avg_delay_days": 5.4, "late_pct": 37, "defect_pct": 4.7,
         "price_premium_pct": 9, "response_hours": 44, "dependency_pct": 57},
        {"name": "Nordal Aços", "category": "steel",
         "avg_delay_days": 4.2, "late_pct": 31, "defect_pct": 2.9,
         "price_premium_pct": 22, "response_hours": 20, "dependency_pct": 74},
        {"name": "Vetor Embalagens", "category": "packaging",
         "avg_delay_days": 6.5, "late_pct": 42, "defect_pct": 1.8,
         "price_premium_pct": 12, "response_hours": 30, "dependency_pct": 68},
        {"name": "Lume Insumos", "category": "office supplies",
         "avg_delay_days": 1, "late_pct": 9, "defect_pct": 0.9,
         "price_premium_pct": 6, "response_hours": 10, "dependency_pct": 18},
        {"name": "Alba Logística", "category": "freight",
         "avg_delay_days": 2, "late_pct": 18, "defect_pct": 0.4,
         "price_premium_pct": -3, "response_hours": 6, "dependency_pct": 35},
    ]


def chart_svg(suppliers):
    """Deterministic thermometer chart: one risk bar per supplier."""
    summary = diagnose(suppliers)
    rows = summary["suppliers"]
    width, row_h, top = 920, 64, 108
    height = top + row_h * len(rows) + 56
    x0, x1 = 250, 800
    zones = [(0, 25, "#1d2b12"), (25, 45, "#33270c"),
             (45, 65, "#3a1e0c"), (65, 100, "#3d1414")]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        'role="img" aria-label="Supplier bottleneck thermometer">',
        f'<rect width="{width}" height="{height}" fill="#170d05"/>',
        '<text x="40" y="48" font-family="monospace" font-size="25" '
        'font-weight="700" fill="#fff3e6">ARA 1246 — Supplier bottleneck '
        'thermometer</text>',
        '<text x="40" y="78" font-family="monospace" font-size="14" '
        'fill="#fdba74">risk 0–100 · delay · defects · cost · communication '
        '· dependency</text>',
    ]
    for low, high, color in zones:
        zx = x0 + (x1 - x0) * low / 100
        zw = (x1 - x0) * (high - low) / 100
        out.append(f'<rect x="{zx:.1f}" y="{top - 8}" width="{zw:.1f}" '
                   f'height="{row_h * len(rows) + 8}" fill="{color}"/>')
    for tick in (0, 25, 45, 65, 100):
        tx = x0 + (x1 - x0) * tick / 100
        out.append(f'<text x="{tx - 8:.1f}" y="{height - 18}" '
                   'font-family="monospace" font-size="13" '
                   f'fill="#fed7aa">{tick}</text>')
    for i, d in enumerate(rows):
        y = top + i * row_h
        bar_w = (x1 - x0) * d["risk"] / 100
        out.append(f'<text x="40" y="{y + 30}" font-family="monospace" '
                   f'font-size="15" font-weight="700" fill="#ffedd5">'
                   f'{escape(d["name"])}</text>')
        out.append(f'<rect x="{x0}" y="{y + 10}" width="{x1 - x0}" height="26" '
                   'rx="13" fill="#2a1a0d"/>')
        out.append(f'<rect x="{x0}" y="{y + 10}" width="{bar_w:.1f}" height="26" '
                   'rx="13" fill="#fb923c"/>')
        out.append(f'<circle cx="{x0 + bar_w:.1f}" cy="{y + 23}" r="17" '
                   'fill="#fdba74" stroke="#fff7ed" stroke-width="2"/>')
        out.append(f'<text x="{x1 + 18}" y="{y + 30}" font-family="monospace" '
                   f'font-size="16" font-weight="700" fill="#fff3e6">'
                   f'{d["risk"]:.1f} {d["severity"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
