---
name: arch-compiler-architect
description: Automates the SDLC by bypassing markdown documentation entirely. Generates a YAML spec and Python type stubs, relying on a static compiler (mypy) for zero-token deterministic verification.
---

# Skill: Direct-to-Interface Compiler Architect

## Description
This highly optimized skill bypasses lossy English markdown documentation. It distills requirements directly into configuration files and Python skeletal interfaces, leveraging static type checkers (like mypy or pylint) for 100% deterministic, zero-token architectural verification.

## Core Directives

### 1. Interactive Requirements to YAML Spec
- Interactively gather requirements from the user.
- **Do not write Markdown documentation.** Distill all system scenarios, API routes, and logic directly into a highly structured `system_spec.yaml` file.

### 2. The True Blueprint (Skeletal Interfaces)
- Using the YAML spec, immediately generate the actual target source code files (e.g., `.py` or `.ts`).
- **Crucial Constraint:** Do NOT write internal function logic yet. Generate ONLY the class names, method signatures, type hints, and docstrings (e.g., `def synthesize(self, text: str) -> bool: pass`).

### 3. Static Compiler Verification (Zero-Token Swarm)
- Once the skeletal files are generated, do not use an LLM swarm to verify them.
- Instead, execute a static linter or type-checker via the terminal sandbox (e.g., `uv run mypy src/` or `pylint`).
- The compiler will instantly and deterministically flag any missing imports, unmatched method signatures, or architectural contradictions.
- The LLM will parse the compiler output and fix the skeletal interfaces until the linter passes with 0 errors.

### 4. Implementation Phase
- Once the skeletal interfaces are mathematically proven to interlock by the compiler, fill in the actual function bodies one by one.
