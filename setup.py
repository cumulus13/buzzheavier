#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
# file: setup.py
# Author: Hadi Cahyadi <cumulus13@gmail.com>
# Date: 2025-10-21 19:22:17.191672
# Description: Buzzheavier link generator and API client with Cython support
# License: MIT

import io
import os
import sys
from pathlib import Path
from setuptools.dist import Distribution
from setuptools import setup, find_packages, Extension
from setuptools.command.build_ext import build_ext
from setuptools.command.install import install

# Try to import Cython
try:
    from Cython.Build import cythonize
    from Cython.Distutils import build_ext as cython_build_ext
    CYTHON_AVAILABLE = True
except ImportError:
    CYTHON_AVAILABLE = False
    print("️  Cython not available. Installing without compiled extension.")

# Read the README file
with io.open("README.md", "rt", encoding="utf8") as f:
    readme = f.read()

def get_version() -> str:
    """Get version from __version__.py file"""
    try:
        version_file = Path(__file__).parent / "__version__.py"
        if version_file.is_file():
            with open(version_file, "r") as f:
                for line in f:
                    if line.strip().startswith("version"):
                        parts = line.split("=")
                        if len(parts) == 2:
                            return parts[1].strip().strip('"').strip("'")
    except:
        pass
    return "2.0.0"

# Extensions to compile with Cython
ext_modules = []
if CYTHON_AVAILABLE:
    generator_ext = Extension(
        name="buzzheavier.generator",
        sources=["buzzheavier/generator.py"],
        language="c++",  # Use C++ for better compatibility
    )
    ext_modules = cythonize(
        [generator_ext],
        compiler_directives={
            'language_level': "3",
            'embedsignature': True,
            'boundscheck': False,
            'wraparound': False,
            'cdivision': True,
        },
        build_dir="build",
    )

class CustomBuildExt(build_ext):
    """Custom build_ext to handle Cython compilation"""
    
    def run(self):
        if CYTHON_AVAILABLE:
            print(" Compiling generator.py with Cython...")
            build_ext.run(self)
            print(" Cython compilation completed!")
        else:
            print("️  Skipping Cython compilation (Cython not available)")

class CustomInstall(install):
    """Custom install to remove .py file after .pyd is created"""
    
    def run(self):
        install.run(self)
        
        if CYTHON_AVAILABLE:
            # Remove generator.py after installation
            try:
                generator_py = Path(self.install_lib) / "buzzheavier" / "generator.py"
                if generator_py.exists():
                    generator_py.unlink()
                    print(f"️  Removed source file: {generator_py}")
                
                # Also remove .c file if exists
                generator_c = Path(self.install_lib) / "buzzheavier" / "generator.c"
                if generator_c.exists():
                    generator_c.unlink()
                    print(f"️  Removed C file: {generator_c}")
                    
                print(" Cleanup completed!")
            except Exception as e:
                print(f"️  Warning: Could not remove generator.py: {e}")

# Package data - exclude generator.py from package
package_data = {
    'buzzheavier': [
        '*.ini',
        f'*{sys.version_info.major}{sys.version_info.minor}*.pyd'] if sys.platform == 'win32' else [f'*{sys.version_info.major}{sys.version_info.minor}*.so'
    ],
}

# Exclude generator.py from being installed
exclude_package_data = {
    'buzzheavier': ['generator.py'] if CYTHON_AVAILABLE else [],
}

class BinaryDistribution(Distribution):
    """Distribution which always forces a binary package with platform name"""
    def has_ext_modules(foo):
        return True

setup(
    name="buzzheavier",
    version=get_version(),
    url="https://github.com/cumulus13/buzzheavier",
    project_urls={
        "Documentation": "https://github.com/cumulus13/buzzheavier",
        "Code": "https://github.com/cumulus13/buzzheavier",
    },
    license="GPL",
    author="Hadi Cahyadi LD",
    author_email="cumulus13@gmail.com",
    maintainer="cumulus13 Team",
    maintainer_email="cumulus13@gmail.com",
    description="Buzzheavier link generator and API client",
    long_description=readme,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    ext_modules=ext_modules,
    package_data=package_data,
    exclude_package_data=exclude_package_data,
    install_requires=[
        'parserheader',
        'rich',
        'configset',
        'pydebugger',
        'requests',
        'bs4',
        'clipboard',
        'lxml',
        'richcolorlog'
    ],
    setup_requires=[
        'cython>=0.29.0',  # Require Cython for building
    ],
    entry_points={
        "console_scripts": [
            "buzz = buzzheavier.__main__:usage",
            "buzzheavier = buzzheavier.__main__:usage",
        ]
    },
    data_files=['__version__.py', 'README.md', 'LICENSE.md'],
    license_files=["LICENSE.md"],
    include_package_data=True,
    python_requires=">=3.9",
    # cmdclass={
    #     'build_ext': CustomBuildExt,
    #     'install': CustomInstall,
    # },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Operating System :: OS Independent",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    distclass=BinaryDistribution,
    
)
