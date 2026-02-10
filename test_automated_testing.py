"""
Test Automated Testing (Phase 8)
"""

import unittest
from unittest.mock import MagicMock, patch
import os
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.axc_test_runner import AXCTestRunner

class TestAutomatedTesting(unittest.TestCase):
    
    def setUp(self):
        self.config = {}
        self.runner = AXCTestRunner(self.config)
        
    @patch('subprocess.run')
    def test_run_pytest_success(self, mock_run):
        """Test successful pytest run"""
        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stdout = "=== 2 passed in 0.1s ==="
        mock_run.return_value = mock_result
        
        result = self.runner.run_pytest("test_file.py")
        
        self.assertTrue(result['success'])
        self.assertEqual(result['summary'], "=== 2 passed in 0.1s ===")
        # Verify call
        mock_run.assert_called_with(
            ["python", "-m", "pytest", "test_file.py", "--tb=short"],
            capture_output=True, text=True, check=False
        )

    @patch('subprocess.run')
    def test_run_pylint_parsing(self, mock_run):
        """Test pylint score parsing"""
        mock_result = MagicMock()
        mock_result.stdout = """
************* Module src.axc_test
src/axc_test.py:10:0: C0111: Missing module docstring (missing-docstring)
------------------------------------------------------------------
Your code has been rated at 8.50/10 (previous run: 8.00/10, +0.50)
"""
        mock_run.return_value = mock_result
        
        result = self.runner.run_pylint("src/axc_test.py")
        
        self.assertTrue(result['success'])
        self.assertEqual(result['score'], 8.50)
        self.assertTrue(len(result['issues']) > 0)

    @patch('subprocess.run')
    def test_validate_imports(self, mock_run):
        """Test import validation"""
        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_run.return_value = mock_result
        
        result = self.runner.validate_imports("src/file.py")
        self.assertTrue(result['success'])
        
        # Test failure
        mock_result.returncode = 1
        mock_result.stderr = "ImportError"
        result = self.runner.validate_imports("src/bad.py")
        self.assertFalse(result['success'])

if __name__ == '__main__':
    unittest.main()
