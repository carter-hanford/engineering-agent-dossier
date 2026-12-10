# ENGINEERING-AGENT-DOSSIER: Autonomous Multi-Agent Engineering Template

> **Purpose:** A project-agnostic operating standard for teams of 5 to 15+ autonomous coding agents (with designated roles) working on large, multi-device, or multi-module software. Host this in a dedicated GitHub repository or copy it into `<repo>/docs/ENGINEERING-AGENT-DOSSIER.md` as your team's single source of truth.

---

## 1. How to Deploy This Template to Any Project

To prevent agents from fighting conflicting rules or drifting away from the architecture as context grows:

### A. Separate Methodology (`skills/`) from Project Truth (`DOSSIER` + `CLAUDE.md`)
Keep reusable engineering skills (such as `mattpocock/skills`: `/tdd`, `/prototype`, `/diagnosing-bugs`, `/codebase-design`, `/code-review`) **untouched**. Skills teach *how* to engineer; this Dossier defines *where* code and tests live, *which* gates run, and *what* architectural boundaries exist in the project.

### B. Enforce a Strict 4-Tier Precedence Hierarchy
Place this exact precedence block in your root `CLAUDE.md` and any scoped subdirectory `CLAUDE.md`:

1. **Human Lead's direct prompt** (always wins).
2. **`ENGINEERING-AGENT-DOSSIER.md`** (project-specific architecture, test placement, and gate rules; overrides generic skill defaults when they conflict).
3. **Project specs / ADRs / `CONTEXT.md`** (domain vocabulary and module-specific decisions).
4. **General Skills (`skills/`)** (apply their methodology, constrained by Tier 2 and Tier 3).

### C. Use Scoped Subdirectory `CLAUDE.md` Files (~25 lines)
In large monorepos or multi-team workspaces, do not force every agent to load 200+ lines of unrelated domain context. Place a short `CLAUDE.md` inside each major subsystem (`core/`, `web/`, `mobile/`, `assets/`) that:
- Points to `ENGINEERING-AGENT-DOSSIER.md`.
- Lists the subsystem's **public seams** and **test commands**.
- Defines **Skill Adapters** (e.g., *"When running `/tdd` in this UI folder, test logic in `core/` and UI behavior at DOM/accessibility seams, never snapshot internal state"*).

---

## 2. Multi-Agent Team Operating Model (5 to 15 Agents)

When 5, 10, or 15 designated-role agents work concurrently, coordination overhead and shared-lock bottlenecks will stall velocity unless enforced by protocol:

### A. Designated Lanes & Contract-First Handoffs
- **Strict Ownership:** Every agent has a named lane (e.g., Core Engine, Frontend UI, Platform Shell A/B, Asset Pipeline, QA/Gatekeeper). Agents never silently rewrite another lane's code.
- **Quiet Protocol:** Do not hold multi-turn debates between agents over minor style details. Communicate through **contract files** (schemas, interface types, golden fixtures, API specs). Messages are for handoffs, blockers, and human decisions only.
- **No Unapproved Scope Creep:** If an agent discovers a cross-lane dependency, it logs the contract change and hands it off rather than hacking around it locally.

### B. Eliminate Single-Lock Serialization
- Never force all 5 to 15 agents to queue behind one local machine lock for full builds.
- **Local Iteration:** Each agent runs fast, headless, affected-only tests in its own worktree.
- **CI Matrix:** Offload full cross-platform builds and slow integration/E2E suites to parallel CI runners with shared build/dependency caches (e.g., Gradle/Bazel/Turborepo remote cache).

---

## 3. Architecture Standards for Large & Multi-Device Systems

### A. One Shared Core + Thin Platform Shells
- **Core (`core/` or `shared/`):** All business logic, state machines, routing, layout math, and event parsing live **once** in a headless, platform-agnostic core.
- **Platform Shells (`web/`, `desktop/`, `mobile/`):** Shells only handle rendering, OS permissions, hardware input, and audio/media playback. **No business logic in shells.**
- **Rule of Determinism:** Time, randomness, and external I/O are injected into the core. No wall-clock calls or unseeded randoms inside core step functions.

### B. Data-Driven Expansion (Zero-Code Scaling)
When adding new teams, modules, rooms, or feature packs:
- Make expansion **data-driven** (JSON/YAML manifests validated against a strict schema at build/test time), not copy-pasted code.
- Maintain a **debt ratchet** (a CI check that counts hardcoded feature/platform names in core code and fails if the count increases).

### C. The Hook / Event Contract (Inputs Never Drive UI Directly)
- External hooks, webhooks, CLI events, or background workers **only** emit typed events into the shared core's state model.
- UI components and visualizers **observe** core state. Never wire an external hook directly to a UI animation or platform notification.

### D. Pre-Baked Asset Pipeline
- Never slice, resize, or decode heavy raw assets (multi-MB sprite sheets, 3D meshes, textures) pixel-by-pixel at runtime or in unit tests.
- Run a build-time packer once when assets change so all platforms load identical pre-sliced atlases and metadata in milliseconds.

---

## 4. Testing Strategy & `mattpocock/skills` Integration

### A. Core Testing Philosophy (Seams & Vertical Slices)
Following `mattpocock/skills` (`/tdd` and `/codebase-design`):
1. **Test at Seams, Never Internals:** A **seam** is the public boundary of a module. Tests must observe behavior through public APIs and survive internal refactors without breaking.
2. **Vertical Slices (Tracer Bullets):** Never write 50 speculative tests before writing code (horizontal slicing). Work in vertical slices: *one seam -> one failing test -> one minimal implementation -> repeat*.
3. **Zero Anti-Patterns:**
   - *No implementation-coupled tests:* Do not mock internal collaborators, test private methods, or assert internal call counts.
   - *No tautological tests:* Never recompute expected values using the same formula as the implementation. Use independent, known-good literals or committed golden outputs.

### B. Tiered Execution & Runtime Budgets

| Tier | What Runs | Runtime Budget | Trigger |
|---|---|---|---|
| **Tier 1: Fast Core** | Headless unit & contract tests for changed seams | **< 30 seconds** | Every edit (during `/tdd`) |
| **Tier 2: Replay / Golden** | Deterministic scripted scenarios hashing state over time | **< 60 seconds** | Shared core / state changes |
| **Tier 3: UI & Shell Smoke** | Seam-based UI component tests + thin platform smoke | **2 to 5 minutes** | UI / platform shell changes |
| **Tier 4: Full / Release Gate** | Complete suite + visual/draw goldens across all targets | **CI / Pre-install** | Pre-merge / Release / Install only |

**Hard Rules:**
- **Never run Tier 4 (`--full`) during normal iteration.** Map file changes to affected seams only.
- **No real-time sleeps:** Use virtual/injected clocks for animations, timers, and polling.
- **No default media dumps:** Tests must not write MP4s or large PNGs to disk unless explicitly invoked with a `--stills` / `--films` flag.

---

## 5. Frontend UI Testing Standard (Using `mattpocock/skills`)

Frontend UI is the easiest place for agents to waste thousands of test cycles on brittle, slow browser/emulator runs. Use this 4-stage workflow:

### Stage 1: Prototype Before Testing Ambiguous UI (`/prototype`)
- When UI structure, layout, or multi-step workflow is unsettled, **do not write E2E UI tests yet**.
- Invoke **`/prototype`** to build throwaway structural variants (toggleable via URL param or floating bar against mock state) so the human lead can pick the right workflow first.

### Stage 2: Seam-Based UI Component Tests (`/tdd`)
Once the UI design is locked, test **user-observable behavior** at the DOM/View seam (e.g., Testing Library / Playwright Component / ViewInspector), mocking only the network/core boundary:

- **Test Case Pattern 1: User Flows & State Transitions**
  - *What to test:* User clicks action -> loading state appears -> core/API returns data -> success state renders; user triggers error -> error banner renders with retry button.
  - *Query by accessibility roles/labels (`getByRole`, `getByLabelText`), never CSS classes or `data-testid` internals.*
- **Test Case Pattern 2: Form Validation & Edge Cases**
  - *What to test:* Empty submit shows inline validation; invalid input disables submit or announces error; valid submit emits exact typed payload to the core seam.
- **Test Case Pattern 3: Keyboard, Focus & Accessibility**
  - *What to test:* Tab order reaches interactive controls; `Escape` closes modals/drawers and restores focus; screen-reader states (`aria-expanded`, `aria-live`) update on interaction.
- **Test Case Pattern 4: Responsive / Viewport Contracts (Without Full Devices)**
  - *What to test:* Render the view at mobile, tablet, and desktop breakpoints with mock state to verify critical controls remain visible and unclipped.

### Stage 3: Visual / Draw Goldens (Off-Screen Snapshot Diffs)
- Instead of booting full emulators for 10-minute manual visual checks, render **3 to 5 critical states off-screen** from a shared replay/mock state.
- Diff against committed baseline PNGs using a small perceptual tolerance (e.g., channel delta / pixelmatch threshold). Update baselines only when visual design intentionally changes.

### Stage 4: Debugging UI & Cross-Device Bugs (`/diagnosing-bugs`)
When a UI or parity bug is reported, follow **`/diagnosing-bugs`** combined with the Bug-Fix Parity Standard:
1. **Classify the layer:** Is it core logic/state or shell rendering/input?
2. **Go red at the seam:** Write a minimal failing test reproducing the bug (in `core/` if logic; at the UI seam if rendering) *before* editing implementation.
3. **Hypothesize & Instrument:** Isolate the smallest reproduction; never guess-and-patch across multiple files.
4. **Fix once at the right layer:** Logic bugs are fixed in `core/`, never patched in a single platform shell.
5. **Regression-test:** Keep the minimal test in Tier 1/2/3.

---

## 6. Governance & Anti-Drift Checklists

### A. 1-to-1 Test Deletion Receipt
Agents may delete redundant or migrated tests (e.g., replacing slow UI/scene tests with fast core/replay tests) **only** if the commit message lists every deleted test alongside the exact new test or golden script that proves the same behavior:

```text
Deleted: OldSlowSceneTests.testStateTransition
Replaced by: CoreReplayTest (scripts/state-day.replay.json) + UISeamTests.testRendersActiveState
```

### B. Standard Operating Recipes for Autonomous Execution

| Request Type | Required Agent Workflow |
|---|---|
| **"Add a new feature / module"** | Agree on public seam -> `/tdd` vertical slices in `core/` -> bind thin shell UI -> add Tier 1/2 tests -> run affected tiers. |
| **"Build a new UI screen / flow"** | `/prototype` if layout is open -> lock design -> `/tdd` UI seam tests (flows, forms, a11y) against mock core -> add 1 off-screen Draw Golden. |
| **"Add a new external hook / event"** | Define typed event in `core/` -> hook emits data only -> UI observes state -> add 1 replay/golden scenario. |
| **"Fix a bug on [Device A]"** | Classify layer -> `/diagnosing-bugs` (go red at seam first) -> fix in `core/` if logic (never patch one shell) -> verify all targets pass. |
| **"Add a new team / tenant / pack"** | Copy data template -> validate against schema/graph checker -> add 1 smoke replay -> **zero** new per-team code or test suites. |
