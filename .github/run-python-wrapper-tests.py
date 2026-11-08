#!/usr/bin/env python3
"""Run the shared wrapper tests with rapidgzip's bzip2 classes aliased as indexed_bzip2."""

import os
import runpy
import sys

import rapidgzip

# The rapidgzip repository installs only the rapidgzip extension, not the standalone indexed_bzip2
# package. The extension exposes the same bzip2 classes, so the shared test can use them.
sys.modules['indexed_bzip2'] = rapidgzip
os.environ.setdefault('RAPIDGZIP_TEST_USE_RAPIDGZIP_BZIP2', '1')

runpy.run_path('src/tests/testPythonWrappers.py', run_name='__main__')
