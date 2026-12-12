"""Shared Python-version guard for CLI and standalone validation scripts.

This module has no third-party imports so it can be used by PEP 723 scripts
that declare an empty dependency set.
"""

import sys

MIN_PYTHON = (3, 10)


def require_supported_python(context: str = "stockaskill") -> None:
    """Exit with a clear message when the interpreter is too old.

    Args:
        context: Prefix used in the error message.

    Raises:
        SystemExit: When the running interpreter is older than Python 3.10.
    """
    if sys.version_info >= MIN_PYTHON:
        return
    required = ".".join(str(part) for part in MIN_PYTHON)
    current = ".".join(str(part) for part in sys.version_info[:3])
    print(
        f"{context} requires Python >= {required}; "
        f"current interpreter is {current}.",
        file=sys.stderr,
    )
    raise SystemExit(1)
