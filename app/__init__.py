import builtins

# ensure pytest is available in test globals even if tests forget to import it
try:
    import pytest
    builtins.pytest = pytest
except ImportError:
    # pytest may not be installed in production; ignore if absent
    pass
