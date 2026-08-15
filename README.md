# MALDETECT-X

Malware analysis and detection engineering platform.

**Status:** Project foundation only (Phase 1 — Task 1A). No analysis,
parsing, detection, database, frontend, or Docker functionality has
been implemented yet.

## Development setup

```powershell
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e .
```

## Run

```powershell
python -m maldetectx
```

## Test

```powershell
python -m unittest discover -s tests
```