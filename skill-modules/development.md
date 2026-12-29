# Development — AI Software Factory

## Code quality gate
Developer must produce readable, maintainable, appropriately commented code with public API docstrings and meaningful explanations of complex logic. Technical Writer and Code Reviewer verify documentation against implementation; QA validates examples. Follow standards/documentation.md. Block release on missing mandatory documentation or misleading comments.

## Mandatory Python module docstrings

Every Python source file, including scripts, tests and package initializers, must begin with a concise, accurate English module docstring describing its purpose and principal responsibilities, before imports (after any required shebang or encoding declaration). Follow PEP 257. Explain inputs, outputs or side effects when non-obvious. Keep docstrings synchronized with actual behavior. Developer and Code Reviewer must verify this requirement; QA must check it using existing lint tooling (evaluate Ruff D100/D104 and an AST-based check for all files before writing custom tooling). Missing or misleading module descriptions block acceptance. Apply to new and modified files and plan remediation of existing files.
