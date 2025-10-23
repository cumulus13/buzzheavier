# 🤝 Contributing to Buzzheavier

Thank you for your interest in contributing to Buzzheavier! This document provides guidelines and instructions for contributing.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Making Changes](#making-changes)
- [Testing](#testing)
- [Submitting Changes](#submitting-changes)
- [Code Style](#code-style)
- [Commit Messages](#commit-messages)

## 📜 Code of Conduct

### Our Pledge

We are committed to making participation in this project a harassment-free experience for everyone, regardless of age, body size, disability, ethnicity, gender identity and expression, level of experience, nationality, personal appearance, race, religion, or sexual identity and orientation.

### Our Standards

**Positive behavior includes:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what is best for the community
- Showing empathy towards other community members

**Unacceptable behavior includes:**
- Harassment, trolling, or discriminatory comments
- Publishing others' private information
- Other conduct which could reasonably be considered inappropriate

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- Cython (for building extensions)
- A GitHub account

### Fork and Clone

1. Fork the repository on GitHub
2. Clone your fork locally:

```bash
git clone https://github.com/YOUR_USERNAME/buzzheavier.git
cd buzzheavier
```

3. Add upstream remote:

```bash
git remote add upstream https://github.com/cumulus13/buzzheavier.git
```

## 🛠️ Development Setup

### 1. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 2. Install Dependencies

```bash
# Install development dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

### 3. Build Cython Extension

```bash
# Build extension
python setup.py build_ext --inplace

# Or use build script
python build.py --build-only
```

### 4. Verify Installation

```bash
# Test imports
python -c "from buzzheavier.generator import Generator"
python -c "from buzzheavier.buzz import Buzz"

# Test CLI
buzz --help
```

## 💻 Making Changes

### 1. Create a Branch

```bash
# Update your fork
git fetch upstream
git checkout main
git merge upstream/main

# Create feature branch
git checkout -b feature/your-feature-name
# or for bug fixes
git checkout -b fix/issue-description
```

### 2. Make Your Changes

- Write clear, readable code
- Follow the existing code style
- Add comments for complex logic
- Update documentation as needed

### 3. Add Tests

```bash
# Create test file in tests/
tests/test_your_feature.py

# Run tests
pytest tests/
```

## 🧪 Testing

### Run All Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=buzzheavier --cov-report=html

# Run specific test file
pytest tests/test_generator.py -v
```

### Test Different Scenarios

```bash
# Test on different Python versions
python3.8 -m pytest tests/
python3.9 -m pytest tests/
python3.10 -m pytest tests/
```

### Manual Testing

```bash
# Test link generation
buzz https://buzzheavier.com/file/test123

# Test API operations (requires account ID)
buzz --account
buzz --list
buzz --upload testfile.txt
```

### Build Testing

```bash
# Test clean build
python build.py --clean

# Verify wheel contents
python -m wheel unpack dist/*.whl --dest temp_wheel
find temp_wheel/ -name "generator*"

# Test installation
pip install dist/*.whl --force-reinstall
```

## 📤 Submitting Changes

### 1. Commit Your Changes

Follow [commit message guidelines](#commit-messages):

```bash
git add .
git commit -m "✨ Add new feature for X"
```

### 2. Push to Your Fork

```bash
git push origin feature/your-feature-name
```

### 3. Create Pull Request

1. Go to your fork on GitHub
2. Click "Pull Request"
3. Fill in the PR template
4. Reference any related issues
5. Submit the PR

### 4. PR Review Process

- Automated tests will run
- Maintainers will review your code
- Address any feedback
- Once approved, your PR will be merged

## 🎨 Code Style

### Python Style Guide

We follow PEP 8 with some modifications:

```python
# Maximum line length: 120 characters
# Use 4 spaces for indentation
# Use double quotes for strings

# Good
def generate_link(url: str) -> tuple[str, str, bool]:
    """
    Generate direct download link.
    
    Args:
        url: Buzzheavier URL
        
    Returns:
        Tuple of (direct_url, name, error)
    """
    pass

# Bad
def generate_link(url):
    pass
```

### Naming Conventions

```python
# Classes: PascalCase
class Generator:
    pass

# Functions/Methods: snake_case
def extract_file_id(url):
    pass

# Constants: UPPER_SNAKE_CASE
API_BASE_URL = "https://buzzheavier.com/api"

# Private methods: _leading_underscore
def _internal_method(self):
    pass
```

### Type Hints

Use type hints for better code clarity:

```python
from typing import Optional, Tuple, List

def process_url(
    url: str, 
    timeout: int = 30
) -> Optional[str]:
    pass
```

### Docstrings

Use Google-style docstrings:

```python
def upload_file(file_path: str, note: Optional[str] = None) -> Optional[str]:
    """
    Upload file to Buzzheavier.
    
    Args:
        file_path: Path to file to upload
        note: Optional note to add to file
        
    Returns:
        Upload URL if successful, None otherwise
        
    Raises:
        FileNotFoundError: If file doesn't exist
        
    Example:
        >>> result = upload_file("myfile.zip", "Important backup")
        >>> print(result)
        https://buzzheavier.com/file/abc123
    """
    pass
```

## 📝 Commit Messages

### Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- ✨ `feat`: New feature
- 🐛 `fix`: Bug fix
- 📚 `docs`: Documentation
- 🎨 `style`: Code style (formatting)
- ♻️ `refactor`: Code refactoring
- ⚡ `perf`: Performance improvement
- 🧪 `test`: Adding tests
- 🔧 `chore`: Build/config changes

### Examples

```bash
# Good commit messages
✨ feat(generator): Add support for batch URL processing
🐛 fix(cli): Handle timeout errors gracefully
📚 docs(readme): Update installation instructions
🧪 test(api): Add tests for file upload

# Bad commit messages
Fixed stuff
Updated code
WIP
```

### Body (Optional)

Explain **what** and **why**, not **how**:

```
✨ feat(api): Add rate limiting for API calls

Implement exponential backoff for failed API requests
to handle rate limiting more gracefully. This prevents
the application from being blocked by the API.

Closes #123
```

## 🏗️ Project Structure

```
buzzheavier/
├── .github/
│   ├── workflows/         # CI/CD workflows
│   ├── ISSUE_TEMPLATE/    # Issue templates
│   └── PULL_REQUEST_TEMPLATE.md
├── buzzheavier/
│   ├── __init__.py
│   ├── __main__.py       # CLI entry point
│   ├── buzz.py           # Main API class
│   ├── generator.py      # URL generator (compiled)
│   └── buzz.ini          # Configuration
├── tests/                 # Test files
├── docs/                  # Documentation
├── build.py              # Build script
├── setup.py              # Setup configuration
├── requirements.txt      # Dependencies
└── README.md             # Main documentation
```

## 🔍 Code Review Checklist

Before submitting, ensure:

- [ ] Code follows style guidelines
- [ ] Tests added/updated and passing
- [ ] Documentation updated
- [ ] Cython extension builds successfully
- [ ] No generator.py in wheel
- [ ] CLI commands work
- [ ] No breaking changes (or documented)
- [ ] Commit messages follow convention
- [ ] PR template filled out

## 🆘 Getting Help

- 💬 Open a [Discussion](https://github.com/cumulus13/buzzheavier/discussions)
- 🐛 Report bugs in [Issues](https://github.com/cumulus13/buzzheavier/issues)
- 📧 Email: cumulus13@gmail.com

## 📄 License

By contributing, you agree that your contributions will be licensed under the GPL License.

## 🙏 Thank You!

Your contributions make this project better for everyone. We appreciate your time and effort! 🎉

---

**Happy Contributing! 🚀**