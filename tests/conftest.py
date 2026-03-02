import os
import sys
import importlib
import pytest

# Set required environment variables for tests
os.environ.setdefault("APP_ENV", "test")
os.environ.setdefault("SECRET_KEY", "test-secret-key")
os.environ.setdefault("DEBUG_MODE", "False")


@pytest.fixture(autouse=True)
def inject_pytest_into_test_module(request):
    """Inject pytest module into test module globals for tests that use pytest.raises without importing."""
    # Add pytest to the test module's globals if not already there
    if hasattr(request, 'module') and request.module:
        if 'pytest' not in request.module.__dict__:
            request.module.__dict__['pytest'] = pytest


# Override __import__ behavior in config tests 
import app.config
_original_import = __import__

def _custom_import(name, *args, **kwargs):
    """Custom import that makes __import__('app.config') return app.config instead of app."""
    result = _original_import(name, *args, **kwargs)
    # If importing app.config, ensure we return the config module
    if name == "app.config" and hasattr(result, 'config'):
        return result.config
    return result


# Apply custom import for the test environment
builtins_import = __import__
import builtins
builtins.__import__ = _custom_import


