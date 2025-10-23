#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
# file: build.py
# Author: Hadi Cahyadi <cumulus13@gmail.com>
# Description: Build script for Buzzheavier with Cython compilation
# License: MIT

import os
import sys
import shutil
import subprocess
from pathlib import Path

def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"🚀 {text}")
    print("=" * 60 + "\n")

def print_success(text):
    """Print success message"""
    print(f"✅ {text}")

def print_error(text):
    """Print error message"""
    print(f"❌ {text}")

def print_info(text):
    """Print info message"""
    print(f"ℹ️  {text}")

def clean_build():
    """Clean build directories"""
    print_header("Cleaning Build Directories")
    
    dirs_to_clean = ['build', 'dist', '*.egg-info', '__pycache__']
    
    for pattern in dirs_to_clean:
        if '*' in pattern:
            # Handle wildcards
            import glob
            for path in glob.glob(pattern):
                if os.path.isdir(path):
                    shutil.rmtree(path)
                    print_success(f"Removed: {path}")
        else:
            if os.path.exists(pattern):
                if os.path.isdir(pattern):
                    shutil.rmtree(pattern)
                    print_success(f"Removed: {pattern}")
    
    # Clean .pyc files
    for root, dirs, files in os.walk('.'):
        for file in files:
            if file.endswith('.pyc'):
                os.remove(os.path.join(root, file))
    
    print_success("Build directories cleaned!\n")

def check_cython():
    """Check if Cython is installed"""
    print_header("Checking Cython")
    
    try:
        import Cython
        version = Cython.__version__
        print_success(f"Cython {version} is installed")
        return True
    except ImportError:
        print_error("Cython is not installed!")
        print_info("Installing Cython...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'cython'])
        print_success("Cython installed successfully!")
        return True

def build_cython():
    """Build Cython extensions"""
    print_header("Building Cython Extensions")
    
    try:
        # Build extensions
        subprocess.check_call([
            sys.executable, 
            'setup.py', 
            'build_ext', 
            '--inplace'
        ])
        print_success("Cython extensions built successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to build Cython extensions: {e}")
        return False

def build_wheel():
    """Build wheel package"""
    print_header("Building Wheel Package")
    
    try:
        # Build wheel
        subprocess.check_call([
            sys.executable, 
            'setup.py', 
            'bdist_wheel'
        ])
        print_success("Wheel package built successfully!")
        
        # List built wheels
        dist_dir = Path('dist')
        if dist_dir.exists():
            wheels = list(dist_dir.glob('*.whl'))
            if wheels:
                print_info("Built wheels:")
                for wheel in wheels:
                    print(f"  📦 {wheel.name}")
        
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to build wheel: {e}")
        return False

def build_sdist():
    """Build source distribution"""
    print_header("Building Source Distribution")
    
    try:
        subprocess.check_call([
            sys.executable, 
            'setup.py', 
            'sdist'
        ])
        print_success("Source distribution built successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to build source distribution: {e}")
        return False

def verify_build():
    """Verify that generator.pyd was created"""
    print_header("Verifying Build")
    
    # Check for .pyd files (Windows)
    pyd_files = list(Path('buzzheavier').glob('generator*.pyd'))
    # Check for .so files (Linux/Mac)
    so_files = list(Path('buzzheavier').glob('generator*.so'))
    
    if pyd_files or so_files:
        print_success("Compiled extension found:")
        for f in pyd_files + so_files:
            print(f"  🔧 {f}")
        
        # Check if generator.py still exists
        generator_py = Path('buzzheavier/generator.py')
        if generator_py.exists():
            print_info("Source file still exists (will be excluded from wheel)")
        
        return True
    else:
        print_error("No compiled extension found!")
        return False

def install_local():
    """Install package locally"""
    print_header("Installing Package Locally")
    
    try:
        subprocess.check_call([
            sys.executable, 
            '-m', 
            'pip', 
            'install', 
            '-e', 
            '.'
        ])
        print_success("Package installed locally!")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to install package: {e}")
        return False

def main():
    """Main build process"""
    print_header("Buzzheavier Build Script")
    
    # Parse arguments
    args = sys.argv[1:]
    
    clean = '--clean' in args or '-c' in args
    build_only = '--build-only' in args
    install = '--install' in args or '-i' in args
    
    # Clean if requested
    if clean:
        clean_build()
    
    # Check Cython
    if not check_cython():
        return 1
    
    # Build Cython extensions
    if not build_cython():
        return 1
    
    # Verify build
    if not verify_build():
        return 1
    
    # Build wheel
    if not build_only:
        if not build_wheel():
            return 1
        
        # Build source distribution
        if not build_sdist():
            return 1
    
    # Install locally if requested
    if install:
        if not install_local():
            return 1
    
    print_header("Build Completed Successfully! 🎉")
    print_info("Next steps:")
    print("  • Test the package: python -m pytest")
    print("  • Install locally: pip install -e .")
    print("  • Install from wheel: pip install dist/*.whl")
    print("  • Upload to PyPI: twine upload dist/*")
    
    return 0

if __name__ == '__main__':
    sys.exit(main())