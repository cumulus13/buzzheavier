# 🔨 Build Documentation

This document explains how to build Buzzheavier with Cython compilation.

## 📋 Prerequisites

```bash
pip install cython wheel setuptools
```

## 🚀 Quick Build

### Using Build Script (Recommended)

```bash
# Clean build and create wheel
python build.py --clean

# Build without creating wheel
python build.py --build-only

# Build and install locally
python build.py --clean --install
```

### Manual Build

```bash
# Clean previous builds
rm -rf build dist *.egg-info

# Build Cython extensions
python setup.py build_ext --inplace

# Build wheel
python setup.py bdist_wheel

# Build source distribution
python setup.py sdist
```

## 📦 What Gets Built

### Compiled Extension
- **Windows**: `buzzheavier/generator.cp3X-win_amd64.pyd`
- **Linux**: `buzzheavier/generator.cpython-3X-x86_64-linux-gnu.so`
- **macOS**: `buzzheavier/generator.cpython-3X-darwin.so`

### Distribution Files
- `dist/buzzheavier-X.X.X-cp3X-cp3X-win_amd64.whl` (Wheel)
- `dist/buzzheavier-X.X.X.tar.gz` (Source distribution)

## 🔍 Verification

Check that the compiled extension was created:

```bash
# Windows
ls buzzheavier/*.pyd

# Linux/Mac
ls buzzheavier/*.so
```

Verify that `generator.py` is excluded from wheel:

```bash
unzip -l dist/*.whl | grep generator
# Should show .pyd/.so but NOT .py
```

## 📥 Installation

### From Wheel

```bash
pip install dist/buzzheavier-*.whl
```

### Development Mode

```bash
pip install -e .
```

## 🧪 Testing

```bash
# Test link generation
buzz https://buzzheavier.com/file/test123

# Test with Python
python -c "from buzzheavier.generator import Generator; print('✅ Import successful')"

# Run test script
python test_buzzheavier.py
```

## 🎯 Build Process Details

### Step 1: Cython Compilation
- `generator.py` → `generator.c` (intermediate)
- `generator.c` → `generator.pyd/.so` (compiled extension)

### Step 2: Wheel Creation
- Package all Python files
- **Include**: `generator.pyd/.so`
- **Exclude**: `generator.py` (source)
- **Exclude**: `generator.c` (intermediate)

### Step 3: Cleanup
- Remove `generator.c` after compilation
- Remove `generator.py` from installed package

## 🔧 Build Configuration

### setup.py
Handles:
- Cython compilation
- Extension building
- File exclusion
- Custom install commands

### MANIFEST.in
Controls:
- What files to include in source distribution
- Exclusion rules for generator.py
- Inclusion rules for .pyd/.so files

### build.py
Helper script that:
- Cleans build directories
- Checks Cython installation
- Builds extensions
- Creates wheels
- Verifies build output

## 🐛 Troubleshooting

### "Cython not found"
```bash
pip install cython
```

### "Unable to find vcvarsall.bat" (Windows)
Install Microsoft Visual C++ Build Tools:
- Download from: https://visualstudio.microsoft.com/downloads/
- Or use: `pip install --upgrade setuptools`

### "generator module not found" after install
```bash
# Verify installation
pip show buzzheavier

# Check installed files
pip show -f buzzheavier | grep generator

# Reinstall
pip uninstall buzzheavier
pip install dist/buzzheavier-*.whl
```

### Generator.py still in wheel
Check `MANIFEST.in` and `setup.py` exclude rules:
```bash
# View wheel contents
unzip -l dist/*.whl

# Should NOT see buzzheavier/generator.py
# Should see buzzheavier/generator*.pyd or *.so
```

## 📤 Publishing

### To PyPI

```bash
# Install twine
pip install twine

# Check distribution
twine check dist/*

# Upload to Test PyPI (optional)
twine upload --repository testpypi dist/*

# Upload to PyPI
twine upload dist/*
```

### To GitHub Releases

```bash
# Create release
gh release create v2.0.0 dist/* --title "v2.0.0" --notes "Release notes here"
```

## 🔐 Security

### Why Compile to .pyd/.so?

1. **Code Protection**: Source code is compiled to binary
2. **Performance**: Cython can optimize Python code
3. **IP Protection**: Harder to reverse engineer
4. **Distribution**: Users get compiled binary, not source

### What's Protected

- ✅ `generator.py` logic is compiled
- ✅ Algorithm implementation is hidden
- ✅ No source code in wheel package

### What's Still Visible

- ⚠️ `buzz.py` - Main API (can be compiled too if needed)
- ⚠️ Configuration files
- ⚠️ Module structure and imports

## 📊 Build Matrix

| Platform | Python | Extension | Status |
|----------|--------|-----------|--------|
| Windows  | 3.9+   | .pyd      | ✅     |
| Linux    | 3.9+   | .so       | ✅     |
| Alpine   | 3.9+   | .so       | ✅     |
| macOS    | 3.9+   | .so       | ✅     |

## 🐧 Alpine Linux Support

### Prerequisites for Alpine

```bash
# Install build dependencies
apk add --no-cache gcc g++ musl-dev libffi-dev openssl-dev make git

# Install Python and pip (if not already installed)
apk add --no-cache python3 python3-dev py3-pip
```

### Building on Alpine

```bash
# Install Cython
pip install cython wheel

# Install dependencies
pip install -r requirements.txt

# Build extension
python setup.py build_ext --inplace

# Build wheel
python setup.py bdist_wheel
```

### Alpine Docker Build

```dockerfile
FROM python:3.11-alpine

# Install build dependencies
RUN apk add --no-cache gcc g++ musl-dev libffi-dev openssl-dev make git

# Install buzzheavier
RUN pip install buzzheavier

# Verify installation
RUN buzz --help
```

### Common Alpine Issues

**Issue: "fatal error: Python.h: No such file or directory"**
```bash
apk add --no-cache python3-dev
```

**Issue: "ld: cannot find -lssl"**
```bash
apk add --no-cache openssl-dev
```

**Issue: "gcc: error: unrecognized command line option"**
```bash
apk add --no-cache gcc g++ musl-dev
```

## 🎯 Best Practices

### Before Building

1. ✅ Update `__version__.py`
2. ✅ Update `README.md` changelog
3. ✅ Test all features manually
4. ✅ Run test suite
5. ✅ Clean previous builds

### After Building

1. ✅ Test wheel installation in clean virtualenv
2. ✅ Verify generator.py is not in wheel
3. ✅ Test all CLI commands
4. ✅ Check imports work correctly
5. ✅ Verify compiled extension loads

### Release Checklist

- [ ] Version bumped in `__version__.py`
- [ ] Changelog updated in `README.md`
- [ ] All tests passing
- [ ] Build completed successfully
- [ ] Wheel tested in clean environment
- [ ] Source distribution includes all needed files
- [ ] Documentation updated
- [ ] Git tagged with version
- [ ] GitHub release created
- [ ] PyPI upload completed

## 💡 Advanced Usage

### Compile Multiple Modules

To compile other modules (e.g., `buzz.py`), update `setup.py`:

```python
ext_modules = []
if CYTHON_AVAILABLE:
    extensions = [
        Extension("buzzheavier.generator", ["buzzheavier/generator.py"]),
        Extension("buzzheavier.buzz", ["buzzheavier/buzz.py"]),  # Add more
    ]
    ext_modules = cythonize(extensions, ...)
```

### Custom Compiler Flags

Add optimization flags in `setup.py`:

```python
generator_ext = Extension(
    name="buzzheavier.generator",
    sources=["buzzheavier/generator.py"],
    extra_compile_args=['-O3'],  # Optimization level
    language="c++",
)
```

### Build for Multiple Python Versions

```bash
# Python 3.8
python3.8 setup.py bdist_wheel

# Python 3.9
python3.9 setup.py bdist_wheel

# Python 3.10
python3.10 setup.py bdist_wheel

# All wheels will be in dist/
```

### Cross-Platform Build

Use `cibuildwheel` for building wheels for all platforms:

```yaml
# .github/workflows/build.yml
name: Build Wheels

on: [push, pull_request]

jobs:
  build_wheels:
    name: Build wheels on ${{ matrix.os }}
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, windows-latest, macos-latest]

    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      
      - name: Install cibuildwheel
        run: python -m pip install cibuildwheel
      
      - name: Build wheels
        run: python -m cibuildwheel --output-dir wheelhouse
      
      - uses: actions/upload-artifact@v3
        with:
          name: wheels
          path: ./wheelhouse/*.whl
```

## 🔄 Continuous Integration

### GitHub Actions Example

```yaml
name: Build and Test

on: [push, pull_request]

jobs:
  build:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, windows-latest, macos-latest]
        python-version: ['3.8', '3.9', '3.10', '3.11']
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install cython wheel
        pip install -r requirements.txt
    
    - name: Build extension
      run: python setup.py build_ext --inplace
    
    - name: Build wheel
      run: python setup.py bdist_wheel
    
    - name: Test import
      run: python -c "from buzzheavier.generator import Generator; print('OK')"
    
    - name: Upload wheel
      uses: actions/upload-artifact@v3
      with:
        name: wheel-${{ matrix.os }}-py${{ matrix.python-version }}
        path: dist/*.whl
```

## 📝 Notes

### Performance

Cython compilation can provide:
- **2-5x** speed improvement for computation-heavy code
- **Faster startup** time
- **Lower memory** usage in some cases

### Compatibility

- Compiled extensions are **platform-specific**
- Need separate builds for Windows/Linux/macOS
- Need separate builds for each Python version
- Pure Python fallback available if compilation fails

### Development

During development, you can skip compilation:
```bash
# Install without building extensions
pip install -e . --no-build-isolation
```

Or use the source version:
```bash
# Keep generator.py and skip compilation
SKIP_CYTHON=1 pip install -e .
```

## 🆘 Support

If you encounter issues:

1. Check the [Troubleshooting](#-troubleshooting) section
2. Review build logs carefully
3. Open an issue on GitHub with:
   - OS and Python version
   - Full error message
   - Build command used
   - Output of `pip list`

## 📚 References

- [Cython Documentation](https://cython.readthedocs.io/)
- [Python Packaging Guide](https://packaging.python.org/)
- [Setuptools Documentation](https://setuptools.pypa.io/)
- [Wheel Format](https://pythonwheels.com/)

---

**Happy Building! 🚀**