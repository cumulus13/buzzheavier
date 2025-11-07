#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
# file: buzzheavier/__init__.py
# Author: Hadi Cahyadi <cumulus13@gmail.com>
# Date: 2025-10-21 19:14:52.317671
# Description: 
# License: MIT

from .buzz import *

def get_version() -> str:
    """Get version from __version__.py file"""
    from pathlib import Path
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

__author__ = "Hadi Cahyadi LD"
__email__ = "cumulus13@gmail.com"
__version__ = get_version()
__description__ = "Buzzheavier link generator and full API client with progress bars and rich UI"
__url__ = "https://github.com/cumulus13/buzzheavier"
__license__ = "GPL"

version = __version__

__all__ = ['Buzz', 'version', '__author__', '__email__', '__description__', '__url__', '__license__']