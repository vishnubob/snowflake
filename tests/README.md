# Snowflake Generator Test Suite

This directory contains comprehensive tests for the Snowflake Generator project.

## Test Coverage

The test suite includes 26 tests covering:

### 1. Basic Generation Tests (4 tests)
- Simple snowflake generation
- Different size parameters
- Different names producing different snowflakes
- Max steps parameter functionality

### 2. Command-Line Options Tests (6 tests)
- Black and white mode (`-b`)
- Randomize environment (`-r`)
- Margin parameter (`-m`)
- Curves mode (`-c`)
- Width and height parameters (`-W`, `-H`)
- Environment overrides (`-e`)

### 3. Edge Cases Tests (3 tests)
- Multi-word names (joined together)
- Very small size parameters
- Help option functionality

### 4. Combined Options Tests (3 tests)
- Black and white with randomize
- Curves with margin
- Multiple options combined

### 5. Module Import Tests (5 tests)
- Main package import
- Splines module import
- Curves module import
- Graphics module import
- Engine module import

### 6. Splines Module Tests (5 tests)
- Point class creation
- Point arithmetic operations
- Point comparison operations (Python 3 compatibility)
- Line fitting
- Spline creation

## Running the Tests

### Run all tests:
```bash
python tests/test_snowflake.py
```

or from the virtual environment:
```bash
.\venv\Scripts\python.exe tests/test_snowflake.py
```

### Run with unittest module:
```bash
python -m unittest tests.test_snowflake
```

### Run specific test class:
```bash
python -m unittest tests.test_snowflake.TestBasicGeneration
```

### Run specific test:
```bash
python -m unittest tests.test_snowflake.TestBasicGeneration.test_01_simple_generation
```

## Test Output

Tests will create temporary directories and files during execution. These are automatically cleaned up after each test completes.

Test output includes:
- Test name and description
- Pass/fail status
- Detailed error messages for failures
- Total execution time

## Expected Results

All 26 tests should pass when the environment is properly configured with:
- Python 3.x
- All dependencies installed (`six`, `pillow`)
- Package installed in editable mode (`pip install -e .`)

## Test Organization

Tests are organized into logical groups:
- `TestBasicGeneration`: Core functionality tests
- `TestCommandLineOptions`: CLI argument tests
- `TestEdgeCases`: Edge case and error handling
- `TestCombinedOptions`: Multiple option combinations
- `TestModuleImports`: Module import verification
- `TestSplinesModule`: Splines module unit tests

## Adding New Tests

To add new tests:
1. Create a new test method starting with `test_`
2. Add it to the appropriate test class
3. Follow the naming convention: `test_##_descriptive_name`
4. Include a clear docstring
5. Clean up any created resources in the test

Example:
```python
def test_27_new_feature(self):
    """Test new feature description."""
    name = "test_new_feature"
    self.cleanup_output_dir(name)
    
    result = self.run_snowflake([name, "-s", "50", "-M", "50", "--new-option"])
    
    self.assertEqual(result.returncode, 0)
    self.cleanup_output_dir(name)
```

## Troubleshooting

### Tests fail with ImportError
- Ensure the package is installed: `pip install -e .`
- Verify virtual environment is activated

### Tests timeout
- Reduce the size parameter in tests
- Reduce the max_steps parameter
- Increase timeout in `run_snowflake()` method

### Output directories not cleaned up
- Manually remove test directories from project root
- Check file permissions

## Notes

- Tests use subprocess to run the snowflake script, simulating real usage
- Each test is independent and cleans up after itself
- Tests are numbered for easy reference and ordering
- Some tests are integration tests and may take several seconds to complete

