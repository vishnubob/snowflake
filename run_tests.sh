#!/bin/bash
# Convenience script to run tests

cd "$(dirname "$0")"
python tests/run_tests.py "$@"

