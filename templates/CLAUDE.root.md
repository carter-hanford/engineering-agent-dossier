# CLAUDE.md

This project follows the Engineering Agent Dossier: `docs/ENGINEERING-AGENT-DOSSIER.md`.
Read it before starting work.

## Precedence

When instructions conflict, the higher tier wins:

1. **Human Lead's direct prompt** (always wins).
2. **`docs/ENGINEERING-AGENT-DOSSIER.md`** (project-specific architecture, test placement, and gate rules; overrides generic skill defaults when they conflict).
3. **Project specs / ADRs / `CONTEXT.md`** (domain vocabulary and module-specific decisions).
4. **General Skills (`skills/`)** (apply their methodology, constrained by Tier 2 and Tier 3).

## Subsystems

Each major subsystem has its own short `CLAUDE.md` with its public seams, test commands and skill adapters.
Read the one for the folder you're working in.

- `core/CLAUDE.md`
- `<shell>/CLAUDE.md`
- `<assets>/CLAUDE.md`

## Always

- Stay in your lane. Cross-lane changes go through a contract file and a handoff.
- Run affected tiers only during iteration. Tier 4 (`--full`) runs in CI or before release.
- Logic bugs get fixed once in `core/`, never patched in one shell.
- Deleting a test needs a 1-to-1 receipt in the commit message (see the dossier, section 6A).
