"""Import dans la Sheet (outils/import_releve.gs) : un relevé n'efface que les lignes des plantes qu'il a relevées (22/12/2026).
Les essais sont dans tests/import_releve.js (fausse Sheet). Lancer : python -m unittest tests.test_import_releve"""
import os
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which("node"), "node absent")
class ImportReleve(unittest.TestCase):
    def test_import(self):
        r = subprocess.run(["node", os.path.join(os.path.dirname(os.path.abspath(__file__)), "import_releve.js")],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
