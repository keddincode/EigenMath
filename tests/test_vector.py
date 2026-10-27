import unittest
from eigenmath import Vectors

class VectorTest(unittest.TestCase):
    def test_1d(self):
        vector = Vector([1])
        assert len(vector) == [1]