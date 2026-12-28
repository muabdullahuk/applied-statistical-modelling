import unittest
from study import contrast


class Bootstrap(unittest.TestCase):
    def test_constant(self):
        self.assertEqual(contrast([3,3],[1,1])['percentile_95'],[2,2])

    def test_repeatable(self):
        self.assertEqual(contrast([2,3],[1,3]),contrast([2,3],[1,3]))

    def test_small_sample(self):
        with self.assertRaises(ValueError):
            contrast([], [1,2])
