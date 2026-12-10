# CLAUDE.md: <subsystem> (e.g. web/, mobile/, core/)

Follows `docs/ENGINEERING-AGENT-DOSSIER.md`. Precedence is set in the root `CLAUDE.md`; this file adds local detail only.

**Lane owner:** <agent lane, e.g. Frontend UI>
**Does:** <one line, e.g. renders core state in the browser and handles input>
**Never:** <one line, e.g. business logic, wall-clock calls, direct hook-to-UI wiring>

## Public seams
- `<path/to/public/api>`: <what it exposes>
- `<path/to/contract or schema>`: <what it guarantees>
- Contract files this lane reads: `<contracts/...>`

## Test commands
| Tier | Command | Budget |
|---|---|---|
| 1 Fast core | `<cmd --affected>` | < 30 s |
| 2 Replay / golden | `<cmd --replay>` | < 60 s |
| 3 UI and shell smoke | `<cmd --ui>` | 2 to 5 min |
| 4 Full / release | `<cmd --full>` | CI only |

## Skill adapters
- `/tdd`: <e.g. logic tests go in core/; here, test behavior at DOM/accessibility seams, never snapshot internal state>
- `/prototype`: <e.g. variants toggle via ?variant= against mock state>
- `/diagnosing-bugs`: <e.g. classify the layer first; logic bugs go red in core/>
