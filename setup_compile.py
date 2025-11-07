#!/usr/bin/env python3
# file: setup_compile.py
# Description: Compile Cython extensions only (build .pyd files)
# License: MIT

import io
from setuptools import setup, Extension
import shutil
import os
import sys
from Cython.Build import cythonize

NAME = "buzzheavier"

# Copy version file
shutil.copy2('__version__.py', NAME)

# Read the version
version = {}
with open(os.path.join(NAME, "__version__.py")) as fp:
    exec(fp.read(), version)
version = version['version']

# Define extensions to compile
extensions = [
    Extension('buzzheavier.generator', ['buzzheavier/generator.py']),
]

# Setup for compilation only
setup(
    name=NAME,
    version=version,
    ext_modules=cythonize(
        extensions,
        compiler_directives={
            'language_level': '3',
            'embedsignature': True,
        }
    ),
    zip_safe=False,
)