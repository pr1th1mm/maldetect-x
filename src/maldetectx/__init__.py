"""MALDETECT-X: malware analysis and detection engineering platform.

This package currently provides only the project foundation.
Future subpackages will include:
    - maldetectx.intake     (file intake)
    - maldetectx.static     (static analysis)
    - maldetectx.detection  (detection engines)
    - maldetectx.reporting  (report generation)

None of the above are implemented yet.
"""

from __future__ import annotations

__version__: str = "0.1.0"

__all__: list[str] = ["__version__"]