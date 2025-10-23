# 🚀 Quick Start Guide - Buzzheavier Build

## 📥 Step 1: Install Dependencies

```bash
# Install build dependencies
pip install cython wheel setuptools

# Install package dependencies
pip install -r requirements.txt
```

## 🔨 Step 2: Build the Package

### Option A: Using Build Script (Easiest)

```bash
# Clean build with wheel creation
python build.py --clean

# Expected output:
# ✅ Cython 3.x.x is installed
# 🔨 Compiling generator.py with Cython...
# ✅ Cython compilation completed!
# ✅ Compiled extension found: buzzheavier/generator.cpXX-xxx.pyd
# 📦 Built wheels: buzzheavier-2.0.0-cpXX-cpXX-xxx.whl
```

### Option B: Manual Build

```bash
# Step 1: Clean previous builds
rm -rf build dist *.egg-info

# Step 2: Build Cython extension
python setup.py build_ext --inplace

# Step 3: Build wheel
python setup.py bdist_wheel

# Step 4: Build source distribution
python setup.py sdist
```

## ✅ Step 3: Verify Build

```bash
# Check compiled extension exists
ls buzzheavier/*.pyd    # Windows
ls buzzheavier/*.so     # Linux/Mac

# Check wheel was created
ls dist/*.whl

# Verify generator.py is NOT in wheel
unzip -l dist/*.whl | grep "generator.py"
# Should return nothing (file excluded)

# Verify generator.pyd/so IS in wheel
unzip -l dist/*.whl | grep "generator"
# Should show: buzzheavier/generator.cpXX-xxx.pyd (or .so)
```

## 📦 Step 4: Install

### Install from Wheel (Recommended)

```bash
pip install dist/buzzheavier-*.whl
```

### Install in Development Mode

```bash
pip install -e .
```

## 🧪 Step 5: Test

### Quick Test

```bash
# Test CLI
buzz --help

# Test import
python -c "from buzzheavier.generator import Generator; print('✅ OK')"

# Test link generation
buzz https://buzzheavier.com/file/test123
```

### Full Test

```bash
# Run test script
python test_buzzheavier.py

# Expected output:
# ✅ Generator module loaded
# ✅ Link generation working
# ✅ All tests passed
```

## 🎯 Step 6: Usage Examples

### Generate Direct Link

```bash
# Basic usage
buzz https://buzzheavier.com/k4kbem6pepf9/

# With clipboard copy
buzz -c https://buzzheavier.com/k4kbem6pepf9/

# Multiple URLs
buzz url1 url2 url3
```

### Using Generator Module

```python
from buzzheavier.generator import Generator

# Create generator instance
gen = Generator("https://buzzheavier.com/k4kbem6pepf9/")

# Generate direct link
direct_url = gen.generator()

if direct_url:
    print(f"✅ Direct URL: {direct_url}")
else:
    print("❌ Failed to generate link")
```

### API Operations

```bash
# Set account ID (required for API)
buzz --set-account-id YOUR_ACCOUNT_ID

# View account info
buzz --account

# List files
buzz --list

# Upload file
buzz --upload myfile.zip --note "Important file"
```

## 🔄 Step 7: Development Workflow

### Make Changes

```bash
# 1. Edit generator.py or other files
vim buzzheavier/generator.py

# 2. Rebuild extension
python build.py --build-only

# 3. Test changes
python test_buzzheavier.py

# 4. If OK, build full wheel
python build.py --clean
```

### Version Update

```bash
# 1. Update version
vim __version__.py
# Change: version = "2.1.0"

# 2. Update changelog
vim README.md

# 3. Rebuild
python build.py --clean

# 4. Tag release
git tag v2.1.0
git push origin v2.1.0
```

## 📤 Step 8: Distribution

### Upload to PyPI

```bash
# Install twine if not already
pip install twine

# Check distribution
twine check dist/*

# Upload to Test PyPI (optional)
twine upload --repository testpypi dist/*

# Upload to PyPI
twine upload dist/*
```

### Create GitHub Release

```bash
# Using GitHub CLI
gh release create v2.0.0 dist/* \
  --title "Version 2.0.0" \
  --notes "Release notes here"

# Or manually upload to:
# https://github.com/cumulus13/buzzheavier/releases/new
```

## 🐛 Common Issues & Solutions

### Issue: "Cython not found"

```bash
pip install cython
```

### Issue: "vcvarsall.bat not found" (Windows)

Install Visual C++ Build Tools:
```bash
# Option 1: Install Visual Studio Build Tools
# Download from: https://visualstudio.microsoft.com/downloads/

# Option 2: Use conda compiler
conda install m2w64-toolchain
```

### Issue: "generator module not found" after install

```bash
# Reinstall package
pip uninstall buzzheavier
pip install dist/buzzheavier-*.whl --force-reinstall
```

### Issue: "generator.py still in wheel"

Check MANIFEST.in and rebuild:
```bash
python build.py --clean
unzip -l dist/*.whl | grep generator
```

## 📚 Next Steps

- ✅ Read full [BUILD.md](BUILD.md) for detailed build info
- ✅ Check [README.md](README.md) for usage examples
- ✅ Review [API documentation](https://buzzheavier.com/developers)
- ✅ Join discussions on GitHub

## 💡 Pro Tips

1. **Always test in clean virtualenv** before releasing
   ```bash
   python -m venv test_env
   source test_env/bin/activate  # or test_env\Scripts\activate on Windows
   pip install dist/buzzheavier-*.whl
   buzz --help
   ```

2. **Use build script** for consistent builds
   ```bash
   python build.py --clean --install
   ```

3. **Keep generator.py in git** but exclude from distribution
   - Source code stays in repository
   - Only compiled .pyd/.so in wheel

4. **Test on target platforms** before releasing
   - Windows: .pyd extension
   - Linux: .so extension
   - macOS: .so extension

5. **Version naming convention**
   - Development: `2.0.0.dev1`
   - Release Candidate: `2.0.0rc1`
   - Production: `2.0.0`

## 🎉 Success!

You should now have:
- ✅ Compiled `generator.pyd` or `generator.so`
- ✅ Wheel package in `dist/`
- ✅ Working installation
- ✅ All tests passing

**Ready to use Buzzheavier! 🚀**

---

Need help? Open an issue: https://github.com/cumulus13/buzzheavier/issues