"""Minimal application entry point for MALDETECT-X.

Run with:
    python -m maldetectx
"""

from __future__ import annotations

from maldetectx import __version__


def main() -> int:
    """Run the MALDETECT-X entry point.

    Returns:
        Process exit code (0 for success).
    """
    print(f"MALDETECT-X foundation initialized (version {__version__})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())