# Dossier visual language

Every visual in this repo follows this sheet. One look, so a reader can move from diagram to diagram without relearning anything.

## Concept
A classified-dossier / engineering-blueprint feel: a dark navy "file" with paper-white type, a single amber "stamp" accent, and color-coded lanes. Clean, flat, no gradients, no drop shadows, no 3D. Reads like a well-made technical spec, not a marketing deck.

## Canvas
- Default size 1600 x 900 (16:9). Tall diagrams may use 1600 x 1200.
- Background `#0F1B2D` (ink navy). Panels `#16263D`. Panel borders `#2A3D5A`, 2px, 12px corner radius.
- Subtle 40px blueprint grid on the background: `#1A2A42` lines, 1px.
- 64px outer margin.

## Type
- Font stack: `Inter, "Helvetica Neue", Arial, sans-serif` for text; `"JetBrains Mono", Menlo, monospace` for file names, commands, code.
- Title 44px bold `#F4F1EA`. Subtitle 22px `#9FB0C8`. Labels 20px `#F4F1EA`. Small notes 16px `#9FB0C8`.
- Every visual has a header block top-left: a small amber tag `DOSSIER · FIG 0N` (mono, 16px, `#F2A93B`), then the title, then a one-line subtitle in plain English.
- Footer bottom-right, 14px `#5E7391`: `engineering-agent-dossier · github.com/carter-hanford`.

## Color roles (use the same color for the same idea everywhere)
| Role | Color | Use |
|---|---|---|
| Human lead / decisions | `#F2A93B` amber | the human, approvals, sign-off, "stamp" marks |
| Dossier (project truth) | `#4FD1C5` teal | the dossier, CLAUDE.md, rules, contracts |
| Core (shared logic) | `#7AA2F7` blue | core/, business logic, state |
| Shells / platforms | `#B794F4` violet | web/, desktop/, mobile/ shells, UI |
| Tests / gates | `#68D391` green | tests, CI, passing gates |
| Failure / anti-pattern | `#F56565` red | bottlenecks, what NOT to do (use sparingly) |
| Neutral | `#9FB0C8` slate | arrows, secondary text |

Agent lanes use a fixed set of 6 lane colors in this order: Core Engine `#7AA2F7`, Frontend UI `#B794F4`, Platform Shell `#F687B3`, Asset Pipeline `#F6AD55`, QA/Gatekeeper `#68D391`, Chief of Staff/Router `#4FD1C5`.

## Shapes
- Agents: rounded rectangles (16px radius) with a colored 6px left bar in the lane color, name in bold, role in small text under it. Optional small round "robot" glyph: a circle with two dot eyes.
- Human: a circle avatar outline in amber with a person glyph.
- Files / contracts: a document shape with a folded top-right corner, teal outline, file name in mono.
- Arrows: 2.5px, `#9FB0C8`, rounded caps, simple triangle heads. Handoff arrows dashed (8 4). Data/flow arrows solid.
- "Do / Don't" comparisons: left panel with green check badge, right panel with red X badge.
- Numbered steps: amber circle, 32px, dark number inside.

## Voice for on-graphic text
Plain English, short. Explain to a smart non-engineer. No em dashes. No hype words.
