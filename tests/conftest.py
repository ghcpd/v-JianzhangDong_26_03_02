"""Pytest conftest support.

This module ensures that tests referencing `pytest` without an explicit import
still work (e.g., legacy tests that assume `pytest` is globally available).
"""

import builtins

import pytest as _pytest

# Expose pytest in builtins so test modules can reference it without importing.
builtins.pytest = _pytest
