import unittest
from eigenmath.vectors import Vector

class VectorTest(unittest.TestCase):
    def test_entries_type(self):
        with self.assertRaises(TypeError):
            vector = Vector((1, 2, 3))
        
    def test_empty_entries(self):
        with self.assertRaises(ValueError):
            vector = Vector([])
            
    def test_entry_type(self):
        with self.assertRaises(TypeError):
            Vector([1, "a", 2])
    
    def test_1d_entries(self):
        vector = Vector([1])
        self.assertEqual(len(vector), 1)
        
    def test_2d_entries(self):
        vector = Vector([1, 2])
        self.assertEqual(len(vector), 2)
        
    def test_3d_entries(self):
        vector = Vector([1, 2, 3])
        self.assertEqual(len(vector), 3)
        
    def test_nd_entries(self):
        vector = Vector([1, 2, 3, 4])
        self.assertEqual(len(vector), 4)
    
    def test_positive_indexing(self):
        vector = Vector([1, 2, 3])
        self.assertEqual(vector[2], 3)
    
    def test_negative_indexing(self):
        vector = Vector([1, 2, 3])
        self.assertEqual(vector[-1], 3)
        
    def test_invalid_index(self):
        vector = Vector([1, 2])
        with self.assertRaises(IndexError):
            vector[4]
            