import unittest
from pkg.core import run
class T(unittest.TestCase):
    def test_run(self): self.assertTrue(run([1, 2])["ok"])
