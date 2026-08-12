# MALDETECT-X

## Project Overview

MALDETECT-X is a defensive malware analysis and detection-engineering platform.

The goal is to analyze suspicious files safely, extract technical evidence, identify indicators of compromise (IOCs), apply detection rules, map findings to MITRE ATT&CK techniques where appropriate, calculate an evidence-based risk score, and generate useful analyst-oriented reports.

The project is being developed as a cybersecurity portfolio project with an emphasis on:

- Real cybersecurity concepts
- Detection engineering
- Explainable analysis
- Secure software design
- Testing and reproducibility
- Professional engineering practices

---

# Development Principles

1. Security takes priority over convenience.
2. Prefer simple, maintainable solutions over unnecessary complexity.
3. Do not add dependencies unless they are actually required.
4. Do not modify unrelated parts of the project.
5. Do not rewrite existing architecture without explicit approval.
6. Every meaningful feature should have appropriate tests.
7. Do not claim functionality that has not been implemented and tested.
8. Do not invent security metrics or detection accuracy.
9. Keep analysis results evidence-based and explainable.
10. Preserve backward compatibility unless a breaking change is explicitly approved.

---

# Malware Safety Rules

This is a defensive malware-analysis project.

## NEVER

- Execute unknown malware directly on the host machine.
- Execute submitted samples during static analysis.
- Disable Windows security controls.
- Download malware automatically.
- Include real malware samples in the Git repository.
- Commit malicious binaries to GitHub.
- Expose analysis services directly to the public internet.
- Add unrestricted network access to analysis components.
- Run analysis processes with unnecessary administrator/root privileges.
- Hardcode API keys, passwords, tokens, or other secrets.
- Upload samples to third-party services without explicit user configuration and approval.

## Static Analysis

Static analysis must not execute the submitted file.

The system should treat uploaded files as untrusted input.

File handling must include:

- Input validation
- Safe file paths
- Size limits
- Controlled storage
- Hash calculation
- Graceful handling of malformed files

---

# Architecture Direction

The initial architecture should focus on static analysis.

Initial pipeline:

Sample
  ↓
Secure File Intake
  ↓
File Identification
  ↓
Cryptographic Hashing
  ↓
Static Analysis
  ↓
IOC Extraction
  ↓
Detection Engine
  ↓
Evidence Collection
  ↓
Risk Assessment
  ↓
Analyst Report

Future components may include:

- YARA detection
- Sigma rule generation
- MITRE ATT&CK mapping
- Threat intelligence enrichment
- Controlled behavioral analysis
- Threat hunting
- Web dashboard

Do not implement future components unless explicitly requested.

---

# Phase Structure

MALDETECT-X will be developed in five major phases.

## Phase 1 — Foundation + Static Analysis

Expected areas:

- Project foundation
- Secure file intake
- SHA-256 hashing
- File identification
- PE metadata
- PE sections
- Imports/exports
- Strings
- Entropy
- Basic IOC extraction
- Static analysis report

## Phase 2 — Detection Engine

Expected areas:

- Detection architecture
- YARA integration
- Rule management
- Evidence collection
- Risk scoring
- Explainable detections

## Phase 3 — Behavioral Analysis + Threat Intelligence

Expected areas:

- Isolated analysis environment
- Controlled behavioral analysis
- Process activity
- File activity
- Network activity
- IOC correlation
- Threat intelligence enrichment
- MITRE ATT&CK mapping

Behavioral analysis must be isolated from the host.

## Phase 4 — Detection Engineering + Hunting

Expected areas:

- Sigma
- Detection rule generation
- Rule testing
- Detection coverage
- False-positive evaluation
- Threat hunting
- Analyst workflows
- Incident reports

## Phase 5 — Professional Platform

Expected areas:

- Web dashboard
- Visualization
- API hardening
- Authentication if required
- Docker
- Integration testing
- Security testing
- Documentation
- Demonstration workflow
- Production-quality cleanup

---

# Coding Rules

Before modifying code:

1. Inspect the existing repository.
2. Understand the current architecture.
3. Identify the files that actually need modification.
4. Keep changes scoped to the requested task.

Do not create unnecessary files.

Do not duplicate existing functionality.

Do not silently change public APIs.

Do not replace working code with a different framework or architecture without approval.

---

# Dependencies

Before adding a new dependency:

1. Determine whether the functionality can reasonably be implemented using the standard library or existing dependencies.
2. If a dependency is necessary, explain why.
3. Prefer well-maintained and widely used packages.
4. Avoid unnecessary dependencies.
5. Never install a package simply because it is convenient.

Do not automatically upgrade unrelated dependencies.

---

# Testing

Every new feature should have appropriate tests.

Tests should cover:

- Normal input
- Invalid input
- Malformed files
- Boundary conditions
- Security-relevant cases
- Error handling

Do not remove or weaken existing tests just to make them pass.

Run relevant tests after implementation.

---

# Error Handling

Errors should be handled intentionally.

Do not use broad exception handling such as:

try:
    ...
except:
    pass

unless there is a specific justified reason.

Errors should provide useful diagnostic information without exposing secrets or sensitive information.

---

# Logging

Logs should be useful for debugging and security investigation.

Never log:

- Passwords
- API keys
- Authentication tokens
- Secrets

Avoid unnecessarily logging complete sensitive file contents.

---

# Git

Use meaningful conventional commit messages.

Examples:

feat: add secure file ingestion
feat: implement PE metadata extraction
test: add malformed PE test cases
fix: handle invalid PE headers
docs: document static analysis pipeline

Do not commit:

- .venv
- secrets
- API keys
- real malware samples
- generated temporary files
- unnecessary build artifacts

---

# Claude Workflow

For every requested task:

1. Inspect the repository first.
2. Explain briefly what you intend to change.
3. Implement only the requested task.
4. Add or update tests.
5. Run relevant tests.
6. Report the result.

At the end of a task, report only:

### Files changed
- list of files

### Implementation
- short summary

### Tests
- commands executed
- results

### Issues
- remaining problems, if any

Do not implement future tasks unless explicitly requested.

---

# Important

MALDETECT-X is being developed incrementally.

Do not attempt to build the entire project at once.

Do not assume future architecture details that have not yet been decided.

When uncertain about an architectural or security decision, stop and ask for clarification rather than making a large change.