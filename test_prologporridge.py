# test_prologporridge.py
"""
Tests for PrologPorridge module.
"""

import unittest
from prologporridge import PrologPorridge

class TestPrologPorridge(unittest.TestCase):
    """Test cases for PrologPorridge class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = PrologPorridge()
        self.assertIsInstance(instance, PrologPorridge)
        
    def test_run_method(self):
        """Test the run method."""
        instance = PrologPorridge()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
