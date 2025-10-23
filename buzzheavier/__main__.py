#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
# file: buzzheavier/__main__.py
# Author: Hadi Cahyadi <cumulus13@gmail.com>
# Date: 2025-10-21 19:16:16.478663
# Description: BUzzheavier link generator and API client
# License: MIT

from buzzheavier.buzz import Buzz

def usage():
    """Main entry point for the buzzheavier CLI"""
    Buzz.usage()

if __name__ == '__main__':
    usage()