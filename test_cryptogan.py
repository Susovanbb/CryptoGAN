# test_cryptogan.py
"""
Tests for CryptoGAN module.
"""

import unittest
from cryptogan import CryptoGAN

class TestCryptoGAN(unittest.TestCase):
    """Test cases for CryptoGAN class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoGAN()
        self.assertIsInstance(instance, CryptoGAN)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoGAN()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
