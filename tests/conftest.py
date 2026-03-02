"""Pytest configuration.

This file is used to inject commonly used objects into test namespaces.

We expose the `pytest` module on builtins so tests can refer to `pytest` without importing it.
This is required because some tests reference `pytest` directly but do not import it.
"""

import builtins
import pytest

builtins.pytest = pytest
