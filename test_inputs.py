import unittest


class InputChecks(unittest.TestCase):
    def test_nonfinite_values(self):
        from study import contrast
        for x in (float("nan"), float("inf")):
            with self.assertRaisesRegex(ValueError, "finite"):
                contrast([0, x], [1, 2])
