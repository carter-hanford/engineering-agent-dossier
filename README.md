[![](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![](https://img.shields.io/badge/AI%20agents-5%20to%2015%2B-6E56CF.svg)](ENGINEERING-AGENT-DOSSIER.md#2-multi-agent-team-operating-model-5-to-15-agents)
[![](https://img.shields.io/badge/built%20and%20tested%20with-Claude%20Code-D97757.svg)](https://github.com/anthropics/claude-code)
[![](https://img.shields.io/badge/release-v1-brightgreen.svg)](https://github.com/carter-hanford/engineering-agent-dossier)
[![](https://img.shields.io/github/repo-size/carter-hanford/engineering-agent-dossier.svg)](https://github.com/carter-hanford/engineering-agent-dossier)

![](assets/visuals/dossier-explainer.gif)

*The whole idea in under a minute. [Watch the MP4](assets/visuals/dossier-explainer.mp4) for full quality.*

# Engineering Agent Dossier

Through months and months of testing with agentic development, I've run into lots of issues, annoyances, bottlenecks, and just general large-scale problems that come with using agentic development on larger-scale software, or multimodal software that spans across devices. Put a bunch of AI teammates on one big project and they step on each other, follow different rules, wait on each other, and fix the same bug three different ways.

So I wrote this. It's one rulebook my AI teammates read before they touch anything: who decides what, who owns which part, how work gets checked, and how bugs get fixed once instead of three times. It works on any project, and it came out of my own testing with teams of 5 to 15+ AI teammates.

## How it works, in 6 pictures

### 1. One big project, ten AI teammates, no rules
Without shared rules, every AI teammate makes its own calls. Work overlaps, things drift apart, and everyone ends up waiting on everyone else.

![](assets/visuals/simple-01-problem.png)

### 2. One rulebook everyone reads first
Every AI teammate reads the same rulebook before it starts. When two instructions disagree, the order is clear, and the person running the project always has the final say.

![](assets/visuals/simple-02-rulebook.png)

### 3. Everyone has one job
Each AI teammate owns one part of the project and doesn't rewrite anyone else's. When they need something from each other, they write it down in a shared file instead of arguing back and forth.

![](assets/visuals/simple-03-jobs.png)

### 4. Build it once, use it everywhere
The rules of how the product works get built one time and shared by the web, desktop and phone versions. Each version only handles how things look and feel on that device.

![](assets/visuals/simple-04-build-once.png)

### 5. Check work constantly, in small fast steps
Every change gets a quick check right away, and the big, slow checks only run before something ships. Nobody sits around waiting for everything to be retested.

![](assets/visuals/simple-05-check-often.png)

### 6. Fix it once, fixed everywhere
When a bug shows up on one device, the first step is proving it with a small test. Then it gets fixed in the one shared place, so every device gets the fix at the same time.

![](assets/visuals/simple-06-fix-once.png)

## What it fixes

| What goes wrong | What the rulebook does |
|---|---|
| AI teammates follow different rules | One rulebook, a clear order, and the person in charge always wins |
| They redo or overwrite each other's work | Everyone owns one part and hands work off in writing |
| The same feature gets built separately for every device | Build it once and share it everywhere |
| Everyone waits on slow checks | Small, fast checks as you go, big checks only before shipping |
| A bug gets fixed on one device and stays broken on the others | Prove it, then fix it once in the shared place |

## For engineers

The [dossier](ENGINEERING-AGENT-DOSSIER.md) has the full detail. Here are the 10 technical figures that go with it:

1. [Why agent teams break at scale](assets/visuals/technical/fig-01-why.png): conflicting rules, drift, and single-lock waits.
2. [The 4-tier precedence](assets/visuals/technical/fig-02-precedence.png): Human Lead, then the dossier, then specs/ADRs/`CONTEXT.md`, then general skills.
3. [Team model](assets/visuals/technical/fig-03-team-model.png): lanes, contract files, and a CI matrix instead of one machine lock.
4. [Architecture](assets/visuals/technical/fig-04-architecture.png): one headless shared core, thin platform shells, typed events into core state.
5. [Test tiers and budgets](assets/visuals/technical/fig-05-test-tiers.png): Tier 1 under 30 s, Tier 2 under 60 s, Tier 3 2 to 5 min, Tier 4 CI only.
6. [UI workflow](assets/visuals/technical/fig-06-ui-workflow.png): `/prototype`, then `/tdd` at the DOM seam, then off-screen draw goldens, plus `/diagnosing-bugs`.
7. [Bug-fix parity](assets/visuals/technical/fig-07-bug-fix.png): classify the layer, go red at the seam, fix once in `core/`.
8. [Operating recipes](assets/visuals/technical/fig-08-recipes.png): fixed workflows for features, screens, events, device bugs and new packs.
9. [Repo layout wireframe](assets/visuals/technical/fig-09-wireframe-repo.png): the dossier in `docs/`, the precedence block in root `CLAUDE.md`, scoped subsystem `CLAUDE.md` files.
10. [Prototype and UI seam test wireframe](assets/visuals/technical/fig-10-wireframe-prototype.png): toggleable variants, then a seam test that locks the chosen one in.

### What's in this repo

| Path | What it is |
|---|---|
| [`ENGINEERING-AGENT-DOSSIER.md`](ENGINEERING-AGENT-DOSSIER.md) | The dossier itself. This is the file you copy. |
| [`templates/CLAUDE.root.md`](templates/CLAUDE.root.md) | A ready-to-paste root `CLAUDE.md` with the precedence block |
| [`templates/CLAUDE.subsystem.md`](templates/CLAUDE.subsystem.md) | A scoped subsystem `CLAUDE.md` (seams, test commands, skill adapters) |
| [`templates/deletion-receipt.md`](templates/deletion-receipt.md) | The commit format for deleting or replacing a test |
| [`assets/visuals/`](assets/visuals/) | The 6 plain-English pictures, the hero image and the explainer video |
| [`assets/visuals/technical/`](assets/visuals/technical/) | The 10 technical figures |
| [`assets/brand/BRAND.md`](assets/brand/BRAND.md) | The visual language every figure follows |

### Use it on your project

1. Copy [`ENGINEERING-AGENT-DOSSIER.md`](ENGINEERING-AGENT-DOSSIER.md) into your repo at `docs/ENGINEERING-AGENT-DOSSIER.md`.
2. Paste the precedence block from [`templates/CLAUDE.root.md`](templates/CLAUDE.root.md) into your root `CLAUDE.md`.
3. Add a scoped `CLAUDE.md` to each major subsystem (`core/`, `web/`, `mobile/` and so on) from [`templates/CLAUDE.subsystem.md`](templates/CLAUDE.subsystem.md). Fill in its public seams, test commands and skill adapters.
4. Keep your skills untouched. The dossier constrains how they apply in your project; it doesn't rewrite them.
5. Set up the 4 test tiers in CI with their budgets, and keep the full suite out of normal iteration.

I built and tested this with Claude Code, which reads `CLAUDE.md` on its own. The dossier itself is plain markdown, so the rules carry over to any agent setup that reads files from the repo.

## Skills it plugs in

The dossier, its operating model and its methodology are my own. For a few hands-on steps (test-first work, prototyping and debugging), it plugs in Matt Pocock's [skills](https://github.com/mattpocock/skills) (`/tdd`, `/prototype`, `/diagnosing-bugs`, `/codebase-design`, `/code-review`) and leaves them untouched. The dossier decides where and when they apply.

## Related

[claude-code-team-playbook](https://github.com/carter-hanford/claude-code-team-playbook) is how I run my AI team day to day: who sits in which seat, how work gets handed off, and how nothing ships without my sign-off. This dossier is the engineering standard for when that team works on big projects that run across several devices.

## About

Built by [Carter Hanford](https://www.linkedin.com/in/carter-hanford), a Product Owner in St. Louis.

## License

MIT. See [LICENSE](LICENSE).
