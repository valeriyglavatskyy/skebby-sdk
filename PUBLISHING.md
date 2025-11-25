# Publishing to PyPI Guide

This guide will help you publish the Skebby SDK to PyPI (Python Package Index).

## Prerequisites

1. **PyPI Account**: Create accounts on:
   - [PyPI](https://pypi.org/account/register/) (production)
   - [TestPyPI](https://test.pypi.org/account/register/) (testing)

2. **API Tokens**: Generate API tokens for secure publishing:
   - Go to Account Settings → API tokens
   - Create a token with "Entire account" scope
   - Save the token securely (you won't see it again)

## Step 1: Install Build Tools

```bash
pip install --upgrade build twine
```

## Step 2: Build the Package

```bash
# Build both wheel and source distribution
python -m build
```

This creates two files in the `dist/` directory:
- `skebby_sdk-1.0.0-py3-none-any.whl` (wheel)
- `skebby_sdk-1.0.0.tar.gz` (source distribution)

## Step 3: Validate the Package

```bash
# Check the distribution files
python -m twine check dist/*
```

✅ Both distributions should show "PASSED"

## Step 4: Test on TestPyPI (Recommended)

Before publishing to production PyPI, test on TestPyPI:

```bash
# Upload to TestPyPI
python -m twine upload --repository testpypi dist/*
```

When prompted:
- Username: `__token__`
- Password: Your TestPyPI API token (starts with `pypi-`)

Test installation from TestPyPI:
```bash
pip install --index-url https://test.pypi.org/simple/ skebby-sdk
```

## Step 5: Publish to PyPI

Once tested, publish to production PyPI:

```bash
# Upload to PyPI
python -m twine upload dist/*
```

When prompted:
- Username: `__token__`
- Password: Your PyPI API token (starts with `pypi-`)

## Step 6: Verify Publication

After publishing, verify at:
- PyPI page: https://pypi.org/project/skebby-sdk/
- Install: `pip install skebby-sdk`

## Using .pypirc for Easier Publishing

Create a `.pypirc` file in your home directory to avoid entering credentials each time:

**Windows**: `C:\Users\YourUsername\.pypirc`
**Linux/Mac**: `~/.pypirc`

```ini
[distutils]
index-servers =
    pypi
    testpypi

[pypi]
username = __token__
password = pypi-YourProductionToken

[testpypi]
repository = https://test.pypi.org/legacy/
username = __token__
password = pypi-YourTestToken
```

**Security Note**: Keep this file secure and never commit it to version control!

## Publishing Updates

When releasing a new version:

1. Update version in:
   - `setup.py` (line 9)
   - `pyproject.toml` (line 6)
   - `skebby_sdk/__init__.py` (__version__)

2. Clean old builds:
   ```bash
   rm -rf dist/ build/ *.egg-info
   ```

3. Build and publish:
   ```bash
   python -m build
   python -m twine check dist/*
   python -m twine upload dist/*
   ```

## Troubleshooting

### "File already exists" error
- You cannot re-upload the same version
- Increment the version number and rebuild

### "Invalid credentials" error
- Ensure you're using `__token__` as username
- Verify your API token is correct and has proper permissions

### "Package name already taken" error
- Choose a different package name in setup.py and pyproject.toml
- Check availability at: https://pypi.org/project/YOUR-PACKAGE-NAME/

## Package Information

- **Package Name**: skebby-sdk
- **Version**: 1.0.0
- **Author**: Valeriy Glavatskyy
- **License**: MIT
- **Python Compatibility**: Python 3.6+

## Next Steps

After publishing:
1. Add a GitHub repository (if not already done)
2. Set up GitHub Actions for automated publishing on releases
3. Add badges to README (PyPI version, downloads, etc.)
4. Create documentation site (optional)

## Useful Commands

```bash
# Check package metadata
python setup.py check

# List package contents
tar -tzf dist/skebby_sdk-1.0.0.tar.gz

# Install locally for testing
pip install -e .

# Uninstall
pip uninstall skebby-sdk
```

## Resources

- [PyPI](https://pypi.org/)
- [TestPyPI](https://test.pypi.org/)
- [Python Packaging Guide](https://packaging.python.org/)
- [Twine Documentation](https://twine.readthedocs.io/)
