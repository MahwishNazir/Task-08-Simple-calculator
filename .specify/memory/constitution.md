<!--
Sync Impact Report:
- Version change: 0.0.0 -> 1.0.0 (Initial Ratification)
- Modified principles: Defined all principles for the first time.
- Added sections: Core Principles (Correctness, Simplicity, Robustness, Testability), Governance.
- Templates requiring updates: None (Consistency check passed).
-->
# Simple Calculator Constitution

## Core Principles

### I. Correctness (NON-NEGOTIABLE)
The calculator must return mathematically correct results for all supported operations. Precision issues (floating point) must be handled or documented explicitly. Incorrect math is a critical failure.

### II. Simplicity (KISS)
The interface and implementation should remain simple and focused on the core requirements. Avoid unnecessary features or complex architectural patterns that do not directly serve the user's goal of performing simple calculations.

### III. Robustness
The system must handle errors (e.g., division by zero, invalid input) gracefully. It must never crash or exit unexpectedly. Meaningful error messages must be provided to the user.

### IV. Testability
All operations must be covered by automated unit tests. No code is considered "done" without passing tests that verify both success and failure cases (e.g., valid addition vs. division by zero).

## Governance

### Amendment Process
This constitution is the supreme document for the project. Amendments require:
1.  A clear rationale documented in the commit or PR.
2.  A version bump in this file.
3.  A review of dependent templates to ensure consistency.

### Versioning Policy
We follow Semantic Versioning for this constitution:
*   **MAJOR**: Removal or redefinition of core principles.
*   **MINOR**: Addition of new principles or significant guidance.
*   **PATCH**: Clarifications, typos, or non-semantic changes.

**Version**: 1.0.0 | **Ratified**: 2025-12-01 | **Last Amended**: 2025-12-01