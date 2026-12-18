import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from picnic_planner.core import plan, DEMO
from picnic_planner.grafico import grafico_svg
from picnic_planner.server import make_server
from picnic_planner.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class Core(unittest.TestCase):
    def test_demo_totals(self):
        r = plan(DEMO)
        self.assertEqual(r["menu_totals"][0]["total_g"], 1080)
        self.assertEqual(r["food_kg"], 2.46)
        self.assertEqual(r["perishable_kg"], 1.8)

    def test_ice_sizing(self):
        self.assertEqual(plan(DEMO)["ice_needed_kg"], 7.2)  # 24 L cooler * 0.3

    def test_danger_limit_hot_day(self):
        r = plan({**DEMO, "ambient_c": 35})
        self.assertEqual(r["danger_limit_h"], 1)
        self.assertTrue(any("1 hour" in w for w in r["warnings"]))

    def test_perishable_warning(self):
        r = plan(DEMO)  # 3 h out, 2 h limit
        self.assertTrue(any("danger-zone" in w for w in r["warnings"]))

    def test_no_warning_short_trip(self):
        r = plan({**DEMO, "hours_out": 1, "ice_kg": 10})
        self.assertEqual(r["warnings"], [])

    def test_water(self):
        self.assertEqual(plan(DEMO)["drinking_water_l"], 4.5)

    def test_validation(self):
        for bad in ({**DEMO, "people": 0}, {**DEMO, "menu": []},
                    {**DEMO, "ambient_c": 99}, {"people": 2}):
            with self.assertRaises(ValueError):
                plan(bad)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("sandwiches", grafico_svg())


class Trilingual(unittest.TestCase):
    def test_i18n_keys_equal(self):
        m = re.search(r"const I18N = (\{.*\});", PAGE)
        i18n = json.loads(m.group(1))
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        self.assertEqual(set(i18n["en"]), set(i18n["pt"]))
        self.assertEqual(set(i18n["en"]), set(i18n["es"]))

    def test_selector_and_storage(self):
        for token in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                      "localStorage", "ara1990-lang"):
            self.assertIn(token, PAGE)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)


class Server(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = make_server(0)
        cls.port = cls.httpd.server_address[1]
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()

    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return json.loads(r.read())

    def test_health(self):
        h = self.get("/api/health")
        self.assertEqual(h, {"ok": True, "agente": "ara1990", "porta": self.port})

    def test_demo_endpoint(self):
        self.assertEqual(self.get("/api/demo")["people"], 6)

    def test_post_picnic(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/picnic",
            data=json.dumps(DEMO).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.loads(r.read())["ice_needed_kg"], 7.2)


if __name__ == "__main__":
    unittest.main()
