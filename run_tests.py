#!/usr/bin/env python3
"""
Test runner for Noteify API
"""
import pytest
import sys

if __name__ == '__main__':
    # Run pytest with verbose output
    exit_code = pytest.main(['-v', 'tests/'])
    sys.exit(exit_code)