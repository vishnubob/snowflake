@echo off
REM Convenience script to run tests on Windows

cd /d "%~dp0"
python tests\run_tests.py %*

