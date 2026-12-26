"""« Simple », « Double », « Clair » seuls : espèce type et note (décision du propriétaire, 26/12/2026)."""
import os
import re
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def decision(nom):
    """Première règle « * » de data/corrections_varietes.txt qui reconnaît le nom nettoyé."""
    with open(os.path.join(RACINE, "data", "corrections_varietes.txt"), encoding="utf-8") as f:
        for ligne in f:
            if ligne.startswith("*|"):
                motifs, dec = ligne.rstrip("\n")[2:].rsplit("|", 1)
                if any(re.fullmatch(m, nom) for m in motifs.split(";")):
                    return dec


class FormesSeules(unittest.TestCase):
    def test_espece_type_et_note(self):
        self.assertEqual(decision("simple"), "=ET:Mention « simple »")
        self.assertEqual(decision("double"), "=ET:Mention « double »")
        self.assertEqual(decision("clair"), "=ET:Mention « clair »")

    def test_noms_latins_et_composes_gardes(self):
        self.assertEqual(decision("flore pleno"), "Flore Pleno")
        self.assertIsNone(decision("double rouge"))
        self.assertIsNone(decision("clair de lune"))


if __name__ == "__main__":
    unittest.main()
