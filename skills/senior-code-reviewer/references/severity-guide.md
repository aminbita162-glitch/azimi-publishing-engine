# Severity Guide

Use these definitions to classify every finding. Severities are non-overlapping. When a finding spans two severities, classify at the higher one.

## Critical
A condition that allows an attacker to compromise the system, or that causes data loss, data corruption, or service outage under normal operation (no exotic trigger required).

Examples:
- SQL injection, command injection, or path traversal from user input.
- Authentication bypass or broken access control on a privileged path.
- Hardcoded production secrets in source code.
- Race condition that causes lost writes or duplicate transactions.
- Unbounded resource consumption that crashes the process under normal load.
- Silent data corruption in a state-modifying path.

**Rule:** If it can be exploited or triggered without a contrived sequence of events, it is Critical.

## High
A condition that causes incorrect behavior under realistic conditions, or that creates a significant security or reliability exposure requiring an unlikely but possible trigger.

Examples:
- Missing timeout on an I/O call that hangs under network partition.
- Error swallowed silently in a state-modifying handler, causing inconsistent state.
- Missing authorization check on a path that requires admin but is reachable by a regular user through indirect navigation.
- Retry without idempotency causing duplicate charges when the downstream is slow.
- Input validation missing on a field that drives a database query (parameterized but not bounded — risk of resource exhaustion).

**Rule:** If it breaks correctness, security, or reliability under a realistic but not guaranteed condition, it is High.

## Medium
A condition that degrades quality, maintainability, or resilience but does not cause incorrect results under normal operation. It will cause problems under stress, future changes, or operator error.

Examples:
- Missing structured logging on a critical path — makes incident debugging harder.
- Error message that exposes internal state to end users.
- Configuration value hardcoded that should be externalized.
- Missing test coverage on a complex branch that handles money or access control.
- Logging sensitive data (PII) at DEBUG level.
- Inconsistent naming or convention that misleads future readers.

**Rule:** If it works today but will hurt under stress, during onboarding, or in an incident, it is Medium.

## Low
A condition that is a quality issue with no current functional, security, or reliability impact. Cosmetic or convention-level.

Examples:
- Dead code or unused imports.
- Comment that contradicts the code.
- Inconsistent formatting within a single file.
- Magic number that could be a named constant but has no behavioral impact.
- Overly broad exception catch that happens to be safe for the current code paths.

**Rule:** If it has no behavioral impact and is purely about code hygiene or convention, it is Low.
