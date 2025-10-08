#!/usr/bin/env python
"""
Convenient test runner for the Snowflake Generator project.
"""

import sys
import os

# Add current directory to path (we're in tests/)
sys.path.insert(0, os.path.dirname(__file__))

from test_snowflake import run_test_suite

if __name__ == '__main__':
    print("=" * 70)
    print("Snowflake Generator Test Suite")
    print("=" * 70)
    print()
    
    result = run_test_suite()
    
    print()
    print("=" * 70)
    if result.wasSuccessful():
        print("✓ ALL TESTS PASSED!")
    else:
        print("✗ SOME TESTS FAILED")
        print(f"  Failures: {len(result.failures)}")
        print(f"  Errors: {len(result.errors)}")
    print("=" * 70)
    
    sys.exit(0 if result.wasSuccessful() else 1)

