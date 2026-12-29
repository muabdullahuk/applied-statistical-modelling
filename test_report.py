"""Check the public aggregate files without opening source records."""
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree


class Report(unittest.TestCase):
    def test_aggregate_consistency(self):
        root = Path(__file__).parent
        report = json.loads((root / "results.json").read_text())
        self.assertTrue(ElementTree.parse(root / "figure.svg").getroot().tag.endswith("}svg"))
        for row in report.values():
            low, high = row["percentile_95"]
            self.assertLess(low, high)
            self.assertGreater(min(row["n"]), 1)
        from study import contrast
        a, b = [5., 7., 9.], [1., 2., 3.]
        import numpy as np
        original = contrast(np.array(a), np.array(b))
        shifted = contrast(np.array(a)+10, np.array(b)+10)
        self.assertEqual(original, shifted)
