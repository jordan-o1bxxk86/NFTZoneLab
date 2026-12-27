# test_nftzonelab.py
"""
Tests for NFTZoneLab module.
"""

import unittest
from nftzonelab import NFTZoneLab

class TestNFTZoneLab(unittest.TestCase):
    """Test cases for NFTZoneLab class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NFTZoneLab()
        self.assertIsInstance(instance, NFTZoneLab)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NFTZoneLab()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
