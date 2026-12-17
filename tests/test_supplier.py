import io, json, os, re, sys, threading, unittest, urllib.request
from contextlib import redirect_stdout
from http.server import HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from supplier_consultant.cli import main as cli_main
from supplier_consultant.core import (chart_svg, demo_suppliers, diagnose,
                                      dimension_scores, severity_of)
from supplier_consultant.server import Handler
from supplier_consultant.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestSupplier(unittest.TestCase):
    def test_demo(self):
        s = diagnose(demo_suppliers())
        self.assertEqual(s["count"], 6)
        self.assertEqual(s["avg_risk"], 44.5)
        self.assertEqual(s["worst_supplier"], "Prisma Componentes")
        self.assertEqual(s["worst_risk"], 82.7)
        self.assertEqual(s["severity_counts"],
                         {"critical": 1, "high": 3, "watch": 0, "low": 2})
        self.assertEqual(s["bottleneck_counts"]["dependency"], 4)
        self.assertEqual(s["bottleneck_counts"]["delay"], 3)

    def test_scores_and_severity(self):
        prisma = demo_suppliers()[0]
        scores = dimension_scores(prisma)
        self.assertEqual(scores, {"delay": 83.0, "defects": 76.8, "cost": 72.0,
                                  "communication": 100.0, "dependency": 90.2})
        self.assertEqual(severity_of(82.7), "critical")
        self.assertEqual(severity_of(45), "high")
        self.assertEqual(severity_of(25), "watch")
        self.assertEqual(severity_of(24.9), "low")
        cheap = dimension_scores(dict(prisma, price_premium_pct=-10))
        self.assertEqual(cheap["cost"], 0.0)

    def test_causes_and_actions(self):
        s = diagnose(demo_suppliers())
        by_name = {d["name"]: d for d in s["suppliers"]}
        self.assertEqual(by_name["Prisma Componentes"]["cause"],
                         "cause_combo_delay_comm")
        self.assertEqual(by_name["Nordal Aços"]["cause"], "cause_combo_lockin")
        self.assertEqual(by_name["Alba Logística"]["cause"], "cause_healthy")
        self.assertEqual(by_name["Alba Logística"]["actions"][0]["action"],
                         "act_monitor")
        top = s["top_actions"][0]
        self.assertEqual(top["priority"], "P1")
        self.assertEqual(top["horizon_days"], 14)
        impacts = [a["impact"] for a in s["top_actions"]]
        self.assertEqual(impacts, sorted(impacts, reverse=True))

    def test_errors(self):
        with self.assertRaises(ValueError):
            diagnose([])
        with self.assertRaises(ValueError):
            diagnose([{"avg_delay_days": 1}])
        with self.assertRaises(ValueError):
            diagnose([dict(demo_suppliers()[0], late_pct=140)])
        with self.assertRaises(ValueError):
            diagnose([dict(demo_suppliers()[0], avg_delay_days=-1)])
        with self.assertRaises(ValueError):
            diagnose([dict(demo_suppliers()[0], defect_pct="high")])

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_suppliers()),
                         chart_svg(demo_suppliers()))
        self.assertIn("Prisma Componentes", chart_svg(demo_suppliers()))
        self.assertIn("82.7 critical", chart_svg(demo_suppliers()))

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1246-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "document.documentElement.lang"]:
            self.assertIn(needle, PAGE)
        en = PAGE.split("en:{", 1)[1].split("\npt:{", 1)[0]
        pt = PAGE.split("\npt:{", 1)[1].split("\nes:{", 1)[0]
        es = PAGE.split("\nes:{", 1)[1].split("}};", 1)[0]
        key_sets = []
        for block in (en, pt, es):
            keys = re.findall(r'(?:^|[,{])([a-z_0-9]+):"', block)
            self.assertEqual(len(keys), len(set(keys)))
            key_sets.append(set(keys))
        self.assertEqual(key_sets[0], key_sets[1])
        self.assertEqual(key_sets[1], key_sets[2])
        self.assertGreater(len(key_sets[0]), 40)
        for key in ["title", "subtitle", "thermometers", "diagnosis",
                    "cause_combo_lockin", "act_dep_second", "limits"]:
            self.assertIn(key, key_sets[0])

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png",
                         "assets/grafico.svg", "assets/logo.svg"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/fornecedores.json"),
                  encoding="utf-8") as fh:
            s = diagnose(json.load(fh)["suppliers"])
        self.assertEqual(s["count"], 6)
        self.assertEqual(s["worst_supplier"], "Prisma Componentes")

    def test_cli(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(cli_main(["--version"]), 0)
            self.assertEqual(cli_main(["demo", "--lang", "es"]), 0)
        self.assertIn("ara1246 1.0.0", out.getvalue())
        self.assertIn("Consultor de Proveedores", out.getvalue())

    def test_api(self):
        server = HTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{server.server_port}"
        try:
            with urllib.request.urlopen(base + "/api/health") as r:
                self.assertEqual(json.load(r),
                                 {"ok": True, "agente": "ara1246",
                                  "porta": 12460})
            with urllib.request.urlopen(base + "/api/demo") as r:
                self.assertEqual(json.load(r)["count"], 6)
            req = urllib.request.Request(
                base + "/api/diagnose",
                data=json.dumps({"suppliers": demo_suppliers()}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["worst_risk"], 82.7)
            with urllib.request.urlopen(base + "/") as r:
                self.assertIn("ara1246-lang", r.read().decode())
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
