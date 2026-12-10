from lib import *


def fig03():
    F = Fig(1600, 1200, 3, "How a team of 5 to 15+ agents runs without stalling",
            "Each agent owns a lane and a worktree. They share contract files, not debates. CI does the heavy builds.",
            "Human lead and a router at the top, five lane agents each in its own worktree with fast local tests, a shared "
            "layer of contract files, and a parallel CI matrix with a shared cache at the bottom.",
            src="§ 2")
    # human
    F.human(800, 262, 32)
    F.text(848, 258, "Human lead", 20, 700)
    F.text(848, 282, "Decisions, design picks, sign-off", 16, fill=SLATE)
    F.arrow([(800, 297), (800, 338)], dash="8 4")
    F.agent(600, 340, 400, 80, TEAL, "Chief of Staff / Router", "Routes handoffs, blockers, decisions")
    # legend left
    F.line(64, 362, 110, 362, SLATE, 2.5)
    F.text(124, 368, "Solid: shared through contract files", 16, fill=SLATE)
    F.line(64, 396, 110, 396, SLATE, 2.5, dash="8 4")
    F.text(124, 402, "Dashed: messages", 16, fill=SLATE)
    # scale note right
    F.text(1536, 368, "Scales to 15+ agents: lanes split further,", 16, fill=SLATE, anchor="end")
    F.text(1536, 392, "such as Platform Shell A and B.", 16, fill=SLATE, anchor="end")
    # message bus
    centers = [64 + i * 300 + 136 for i in range(5)]
    F.line(800, 420, 800, 462, SLATE, 2.5, dash="8 4")
    F.line(centers[0], 462, centers[-1], 462, SLATE, 2.5, dash="8 4")
    for cx in centers:
        F.arrow([(cx, 462), (cx, 498)], dash="8 4")
    F.text(centers[0] + 14, 452, "MESSAGES: handoffs, blockers, human decisions only", 14, mono=True, fill=SLATE)
    # worktrees
    lanes = [("Core Engine", BLUE, "Logic, state, rules", "core-engine"),
             ("Frontend UI", VIOLET, "Screens and flows", "frontend-ui"),
             ("Platform Shell", PINK, "Web, desktop, mobile", "platform-shell"),
             ("Asset Pipeline", ORANGE, "Pre-baked assets", "asset-pipeline"),
             ("QA / Gatekeeper", GREEN, "Tiers and gates", "qa-gatekeeper")]
    for i, (name, c, role, slug) in enumerate(lanes):
        x, y = 64 + i * 300, 500
        F.rect(x, y, 272, 216, fill=INK, stroke=BORDER, sw=1.5)
        F.text(x + 16, y + 28, f"worktree/{slug}", 14, mono=True, fill=SLATE, box=(x, y, 272, 216))
        F.agent(x + 14, y + 42, 244, 80, c, name, role)
        F.chip(x + 14, y + 138, "fast local tests, < 30 s", GREEN, 16, w=244)
        F.text(x + 136, y + 198, "headless, affected-only", 14, fill=SLATE, anchor="middle", box=(x, y, 272, 216))
        F.arrow([(centers[i], 718), (centers[i], 778)], both=True)
    F.text(centers[0] + 14, 754, "read / write", 14, fill=SLATE)
    # contract hub
    F.rect(64, 780, 1472, 150, stroke=TEAL)
    F.text(92, 826, "Contract files", 22, 700, fill=TEAL)
    F.text(92, 854, "Shared truth in the repo. Agents change", 16, fill=SLATE)
    F.text(92, 876, "these instead of debating each other.", 16, fill=SLATE)
    for j, lbl in enumerate(["schemas", "interface types", "golden fixtures", "API specs"]):
        cx = 640 + j * 240
        F.doc(cx - 34, 796, 68, 84, fold=16, lines_ph=4)
        F.text(cx, 910, lbl, 15, mono=True, anchor="middle")
    # CI
    F.arrow([(760, 932), (760, 988)])
    F.text(776, 966, "push: full builds run in CI", 14, fill=SLATE)
    F.rect(64, 990, 1472, 150, stroke=GREEN)
    F.text(92, 1036, "Parallel CI matrix", 22, 700, fill=GREEN)
    F.text(92, 1064, "Full cross-platform builds and slow", 16, fill=SLATE)
    F.text(92, 1086, "integration and E2E suites run here.", 16, fill=SLATE)
    runs = ["web build", "desktop build", "mobile build", "integration", "E2E suite", "draw goldens"]
    for k, r in enumerate(runs):
        rx, ry = 520 + (k % 3) * 160, 1018 + (k // 3) * 54
        F.rect(rx, ry, 144, 40, rx=8, fill=GREEN, fop=0.12, stroke=GREEN, sw=1.5)
        F.circle(rx + 16, ry + 20, 4, fill=GREEN)
        F.text(rx + 28, ry + 25, r, 14, mono=True, box=(rx, ry, 144, 40))
    # cache cylinder
    cx, top, bot, rw = 1080, 1030, 1094, 50
    F.path(f"M{cx-rw} {top} V{bot} A{rw} 12 0 0 0 {cx+rw} {bot} V{top}", GREEN, 2, fill=PANEL)
    F.add(f'<ellipse cx="{cx}" cy="{top}" rx="{rw}" ry="12" fill="{PANEL}" stroke="{GREEN}" stroke-width="2"/>')
    F.text(cx, 1072, "shared", 14, mono=True, anchor="middle")
    F.text(cx, 1090, "cache", 14, mono=True, anchor="middle")
    F.arrow([(1002, 1065), (1026, 1065)], color=GREEN, size=10, sw=2)
    F.xmark(1206, 1054, 13)
    F.text(1230, 1048, "Not: every agent queued", 16, fill=PAPER)
    F.text(1230, 1070, "behind one build lock", 16, fill=PAPER)
    return F


def fig04():
    F = Fig(1600, 1200, 4, "One shared core, thin platform shells",
            "Logic lives once in core/. Web, desktop and mobile only draw it. Outside events go in as typed data.",
            "Architecture: inputs emit typed events into a headless core; platform shells observe core state; "
            "time, randomness and I/O are injected; plus data-driven manifests, a debt ratchet and a pre-baked asset pipeline.",
            src="§ 3")
    # inputs
    F.rect(64, 260, 280, 480, stroke=BORDER)
    F.text(92, 302, "Inputs", 22, 700)
    F.text(92, 326, "events from outside", 16, fill=SLATE)
    for k, nm in enumerate(["Hooks", "Webhooks", "CLI events", "Background workers"]):
        y = 350 + k * 92
        F.rect(84, y, 240, 64, rx=10, fill=INK, stroke=SLATE, sw=1.5, sop=0.6)
        F.text(104, y + 39, nm, 18, 700, box=(84, y, 240, 64))
    F.text(394, 468, "typed", 16, fill=SLATE, anchor="middle")
    F.text(394, 488, "events", 16, fill=SLATE, anchor="middle")
    F.arrow([(346, 506), (442, 506)])
    # core
    X, Wc = 444, 572
    F.rect(X, 260, Wc, 480, stroke=BLUE, sw=2.5)
    F.text(X + 28, 306, "core/", 28, 700, fill=BLUE, mono=True)
    F.text(X + 130, 304, "headless, platform-agnostic", 16, fill=SLATE)
    F.text(X + 28, 340, "All logic lives here, once.", 20)
    chips = ["Business logic", "State machines", "Routing", "Layout math", "Event parsing", "State model"]
    for k, c in enumerate(chips):
        cx, cy = X + 28 + (k % 2) * 266, 366 + (k // 2) * 60
        F.chip(cx, cy, c, BLUE, 18, h=46, w=250, bold=(c == "State model"), fill_op=0.3 if c == "State model" else 0.12)
    F.line(X + 28, 560, X + Wc - 28, 560, BORDER, 1.5, dash="6 6")
    F.text(X + 28, 594, "Injected, never called directly", 18, 700)
    F.text(X + 28, 618, "No wall clock or unseeded randoms in core step functions.", 16, fill=SLATE, box=(X, 260, Wc, 480))
    for k, p in enumerate(["time", "randomness", "I/O"]):
        px = X + 28 + k * 178
        F.rect(px, 644, 160, 48, rx=10, fill=INK, stroke=SLATE, sw=1.5, dash="6 4")
        F.text(px + 80, 674, p, 16, mono=True, anchor="middle", box=(px, 644, 160, 48))
    F.text(X + 28, 718, "passed in from outside, so every run can be replayed", 14, fill=SLATE)
    # shells
    SX = 1196
    F.text(SX, 286, "Thin platform shells", 22, 700, fill=VIOLET)
    ys = [304, 424, 544]
    for nm, y in zip(["web/", "desktop/", "mobile/"], ys):
        F.rect(SX, y, 340, 100, stroke=VIOLET, sop=0.8)
        F.text(SX + 24, y + 42, nm, 22, 700, mono=True, fill=VIOLET, box=(SX, y, 340, 100))
        F.text(SX + 24, y + 72, "render · permissions · input · media", 16, fill=SLATE, box=(SX, y, 340, 100))
    F.xmark(SX + 12, 684, 11)
    F.text(SX + 32, 690, "No business logic in shells.", 16)
    F.text(1083, 446, "UI observes", 16, fill=SLATE, anchor="middle")
    F.text(1083, 466, "core state", 16, fill=SLATE, anchor="middle")
    F.line(1018, 486, 1150, 486)
    F.line(1150, 354, 1150, 594)
    for y in ys:
        F.arrow([(1150, y + 50), (1194, y + 50)])
    # never path
    F.path("M204 742 V790 H1490 V650", RED, 2.5, dash="8 6")
    F.head(1490, 646, -math.pi / 2, RED)
    F.xmark(700, 790, 14)
    F.text(724, 830, "Never wire a hook straight to a UI animation or platform notification.", 16, fill=RED, anchor="middle")
    # bottom cards
    cards = [
        (TEAL, "Data-driven expansion",
         "New teams, modules, rooms or packs are JSON or YAML manifests, checked against a strict schema at build and test time. No copy-pasted code."),
        (GREEN, "Debt ratchet",
         "A CI check counts hardcoded feature and platform names in core. If the count goes up, the build fails."),
        (ORANGE, "Pre-baked asset pipeline",
         "A build-time packer runs once when assets change. Every platform loads the same pre-sliced atlases in milliseconds."),
    ]
    for k, (c, t, body) in enumerate(cards):
        x, y, w, h = 64 + k * 501, 870, 470, 250
        F.rect(x, y, w, h, stroke=c, sop=0.8)
        F.rect(x + 24, y + 26, 8, 26, rx=4, fill=c, stroke=None)
        F.text(x + 44, y + 47, t, 22, 700, box=(x, y, w, h))
        F.para(x + 24, y + 84, body, w - 48, 16, 23, fill=SLATE, box=(x, y, w, h))
    # mini visuals
    y = 1050
    F.doc(88, y, 34, 42, fold=10)
    F.text(134, y + 26, "pack.yaml", 16, mono=True)
    F.arrow([(232, y + 21), (276, y + 21)])
    F.chip(286, y + 4, "schema", TEAL, 16, mono=True)
    F.check(404, y + 21, 12)
    x = 565 + 24
    F.chip(x, y + 4, "count 12 → 11", GREEN, 16, mono=True)
    F.check(x + 172, y + 21, 12)
    F.chip(x + 204, y + 4, "12 → 13", RED, 16, mono=True)
    F.xmark(x + 318, y + 21, 12)
    F.text(x + 340, y + 27, "fails", 16, fill=RED)
    x = 1066 + 24
    F.chip(x, y + 4, "raw assets", ORANGE, 16, mono=True)
    F.arrow([(x + 136, y + 21), (x + 172, y + 21)])
    F.chip(x + 180, y + 4, "packer", ORANGE, 16, mono=True, fill_op=0.3)
    F.arrow([(x + 274, y + 21), (x + 306, y + 21)])
    F.chip(x + 314, y + 4, "atlases", ORANGE, 16, mono=True)
    return F


def fig05():
    F = Fig(1600, 1200, 5, "Four test tiers, each with a time budget",
            "Fast checks run on every edit. Slow, full runs happen only in CI or at release.",
            "Test pyramid: Tier 1 fast core under 30 seconds on every edit, Tier 2 replay and golden under 60 seconds, "
            "Tier 3 UI and shell smoke in 2 to 5 minutes, Tier 4 full suite only in CI or release. Plus hard rules, "
            "testing at seams, and the vertical slice loop.",
            src="§ 4")
    F.arrow([(96, 712), (96, 240)], color=SLATE, size=14)
    F.text(82, 476, "SLOWER AND RARER", 14, 700, SLATE, mono=True, anchor="middle", rot=-90, ls=2)
    tiers = [
        (4, 210, 0.08, "CI / release", "Full / release gate", "Complete suite + visual draw goldens across all targets", "pre-merge, release, install only"),
        (3, 320, 0.15, "2 to 5 min", "UI and shell smoke", "Seam-based UI component tests + thin platform smoke", "UI or platform shell changes"),
        (2, 430, 0.24, "< 60 s", "Replay / golden", "Deterministic scripted scenarios that hash state over time", "shared core or state changes"),
        (1, 540, 0.36, "< 30 s", "Fast core", "Headless unit and contract tests for changed seams", "every edit, during /tdd"),
    ]
    cx = 420
    for k, (n, w, op, budget, name, what, trig) in enumerate(tiers):
        y, h = 236 + k * 124, 110
        x = cx - w / 2
        F.rect(x, y, w, h, fill=GREEN, fop=op, stroke=GREEN, sw=2)
        F.text(cx, y + 40, f"TIER {n}", 14, mono=True, fill=PAPER, anchor="middle", ls=2, box=(x, y, w, h))
        F.text(cx, y + 80, budget, 28, 700, anchor="middle", box=(x, y, w, h))
        F.line(x + w + 12, y + h / 2, 726, y + h / 2, BORDER, 1.5, dash="4 6")
        F.text(744, y + 34, name, 22, 700)
        F.text(744, y + 60, what, 16, fill=SLATE)
        F.text(744, y + 92, "Runs on:", 14, fill=SLATE)
        F.chip(810, y + 74, trig, SLATE, 14, h=28, fill_op=0.1)
    F.text(cx, 760, "Most runs happen down here: fast and often", 16, fill=SLATE, anchor="middle")
    # bottom panels
    y0, h = 800, 330
    # hard rules
    x = 64
    F.rect(x, y0, 470, h)
    F.text(x + 24, y0 + 42, "Hard rules", 22, 700)
    rules = [("No Tier 4 during iteration", "Never run --full while iterating. Map changes to affected seams."),
             ("No real sleeps", "Animations, timers and polling use injected clocks."),
             ("No default media dumps", "No MP4s or big PNGs unless run with --stills or --films.")]
    yy = y0 + 86
    for t, b in rules:
        F.xmark(x + 36, yy - 6, 11)
        F.text(x + 58, yy, t, 18, 700)
        end, n = F.para(x + 58, yy + 24, b, 390, 16, 21, fill=SLATE, box=(x, y0, 470, h))
        yy = end + 40
    # seams
    x = 565
    F.rect(x, y0, 470, h)
    F.text(x + 24, y0 + 42, "Test at seams, not internals", 22, 700)
    F.chip(x + 24, y0 + 84, "test", GREEN, 16, mono=True, w=72)
    F.arrow([(x + 100, y0 + 101), (x + 150, y0 + 101)], color=GREEN)
    F.rect(x + 152, y0 + 64, 290, 76, rx=10, fill=BLUE, fop=0.08, stroke=BLUE, sw=1.5)
    F.rect(x + 152, y0 + 64, 8, 76, rx=3, fill=GREEN, stroke=None)
    F.text(x + 172, y0 + 84, "public API (the seam)", 14, fill=GREEN)
    for j in range(3):
        F.rect(x + 176 + j * 86, y0 + 96, 74, 32, rx=6, fill="none", stroke=SLATE, sw=1.2, dash="4 4", sop=0.6)
        F.text(x + 213 + j * 86, y0 + 117, "internal", 12, fill=SLATE, anchor="middle")
    F.para(x + 24, y0 + 180, "A seam is a module's public boundary. Tests watch behavior there, so they survive refactors.",
           422, 16, 22, box=(x, y0, 470, h))
    F.para(x + 24, y0 + 246, "No mocked internals or call-count asserts. Expected values come from known-good literals or goldens.",
           430, 16, 22, fill=SLATE, box=(x, y0, 470, h))
    # slice loop
    x = 1066
    F.rect(x, y0, 470, h)
    F.text(x + 24, y0 + 42, "Vertical slice loop", 22, 700)
    steps = [("1  One seam", TEAL), ("2  One failing test", GREEN), ("3  One minimal implementation", BLUE)]
    for j, (t, c) in enumerate(steps):
        F.chip(x + 24, y0 + 66 + j * 64, t, c, 16, h=38, w=310)
        if j < 2:
            F.arrow([(x + 179, y0 + 106 + j * 64), (x + 179, y0 + 128 + j * 64)], size=10, sw=2)
    F.path(f"M{x+336} {y0+213} H{x+372} V{y0+85} H{x+344}", SLATE, 2.5)
    F.head(x + 338, y0 + 85, math.pi, SLATE)
    F.text(x + 384, y0 + 155, "repeat", 16, fill=SLATE)
    F.para(x + 24, y0 + 274, "Not 50 speculative tests up front, before any code.", 422, 16, 22, fill=SLATE,
           box=(x, y0, 470, h))
    return F


def fig06():
    F = Fig(1600, 900, 6, "The frontend UI workflow",
            "Settle the design first, then test what users see, check visuals off-screen, and debug at the right layer.",
            "Four stages left to right: prototype variants, seam-based UI tests with four patterns, off-screen draw goldens, "
            "and diagnosing bugs.",
            src="§ 5")
    cols = [64, 442, 820, 1198]
    W, y0, H = 338, 236, 590
    titles = [("Prototype first", "/prototype"), ("Seam-based UI tests", "/tdd"),
              ("Off-screen draw goldens", "no emulator"), ("Diagnose bugs", "/diagnosing-bugs")]
    for i, x in enumerate(cols):
        F.rect(x, y0, W, H)
        F.badge_num(x + 40, y0 + 40, i + 1)
        F.text(x + 68, y0 + 46, f"STAGE {i+1}", 14, mono=True, fill=SLATE, ls=2)
        F.text(x + 24, y0 + 96, titles[i][0], 24, 700, box=(x, y0, W, H))
        F.chip(x + 24, y0 + 114, titles[i][1], SLATE if i != 2 else GREEN, 15, h=30, mono=True)
        if i < 3:
            F.arrow([(x + W + 6, y0 + H / 2), (x + W + 34, y0 + H / 2)], size=10)
    B = (0, 0, 0, 0)
    # stage 1
    x = cols[0]; bx = (x, y0, W, H)
    F.para(x + 24, 410, "Layout or flow still open? Write no E2E UI tests yet.", 290, 18, 25, box=bx)
    for j, v in enumerate("ABC"):
        on = v == "B"
        F.rect(x + 24 + j * 74, 474, 64, 64, rx=8, fill=AMBER if on else INK, fop=0.18 if on else None,
               stroke=AMBER if on else SLATE, sw=2 if on else 1.5, sop=None if on else 0.6)
        F.text(x + 56 + j * 74, 514, v, 22, 700, AMBER if on else SLATE, anchor="middle")
    F.text(x + 24, 566, "?variant=b · mock state", 14, mono=True, fill=SLATE)
    F.para(x + 24, 604, "Throwaway variants against mock state, switched by URL param or a floating bar.", 300, 16, 22,
           fill=SLATE, box=bx)
    F.human(x + 46, 760, 20)
    F.text(x + 78, 754, "Human lead picks one.", 16, 700, AMBER, box=bx)
    F.text(x + 78, 776, "Then the design locks.", 16, fill=AMBER, box=bx)
    # stage 2
    x = cols[1]; bx = (x, y0, W, H)
    F.para(x + 24, 410, "Test what users see at the DOM or view seam. Mock only the network or core boundary.", 290, 16, 22, box=bx)
    pats = [("Flows", "loading, success, error + retry"), ("Forms", "inline errors, typed payload"),
            ("Keyboard + a11y", "Tab order, Escape closes"), ("Viewports", "mobile, tablet, desktop")]
    for j, (a, b) in enumerate(pats):
        yy = 494 + j * 58
        F.circle(x + 36, yy - 6, 11, fill=GREEN)
        F.text(x + 36, yy - 1, str(j + 1), 13, 700, INK, anchor="middle")
        F.text(x + 56, yy - 1, a, 17, 700, box=bx)
        F.text(x + 56, yy + 20, b, 15, fill=SLATE, box=bx)
    F.text(x + 24, 744, "getByRole, getByLabelText", 15, mono=True, fill=GREEN, box=bx)
    F.text(x + 24, 768, "never CSS classes or test IDs", 15, fill=SLATE, box=bx)
    # stage 3
    x = cols[2]; bx = (x, y0, W, H)
    F.para(x + 24, 410, "Render 3 to 5 critical states off-screen from shared replay or mock state.", 290, 16, 22, box=bx)
    for j in range(3):
        fx = x + 24 + j * 62
        F.rect(fx, 474, 52, 66, rx=6, fill=INK, stroke=VIOLET, sw=1.5)
        F.ph(fx + 8, 484, 36, 6, VIOLET, 0.5)
        F.ph(fx + 8, 496, 24, 6, VIOLET, 0.35)
        F.rect(fx + 8, 510, 36, 20, rx=3, fill=VIOLET, fop=0.25, stroke=None)
    F.arrow([(x + 214, 507), (x + 244, 507)], size=10, sw=2)
    F.rect(x + 250, 474, 64, 66, rx=6, fill=GREEN, fop=0.12, stroke=GREEN, sw=1.5)
    F.text(x + 282, 502, "diff", 14, mono=True, anchor="middle")
    F.check(x + 282, 522, 9)
    F.para(x + 24, 580, "Diff against committed baseline PNGs with a small perceptual tolerance.", 290, 16, 22, box=bx)
    F.para(x + 24, 650, "Update baselines only when the design changes on purpose.", 290, 16, 22, fill=SLATE, box=bx)
    F.para(x + 24, 744, "Replaces 10-minute emulator checks.", 290, 16, 22, fill=GREEN, box=bx)
    # stage 4
    x = cols[3]; bx = (x, y0, W, H)
    F.para(x + 24, 410, "When a UI or parity bug is reported:", 290, 16, 22, box=bx)
    st = ["Classify the layer", "Go red at the seam", "Hypothesize and instrument", "Fix once at the right layer",
          "Keep the regression test"]
    for j, t in enumerate(st):
        yy = 456 + j * 50
        F.circle(x + 36, yy - 6, 11, fill=AMBER)
        F.text(x + 36, yy - 1, str(j + 1), 13, 700, INK, anchor="middle")
        F.text(x + 56, yy, t, 17, box=bx)
    F.para(x + 24, 744, "Logic bugs get fixed in core/, never in one shell. Full flow: Fig 07.", 290, 16, 22,
           fill=SLATE, box=bx)
    return F
