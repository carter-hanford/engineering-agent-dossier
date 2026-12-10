from lib import *


def box_text(F, x, y, w, h, txt, size=15, fill=PAPER, w8=400, lh=None):
    lh = lh or round(size * 1.3)
    ls = wrap(txt, size, w - 24, w8 >= 600)
    y0 = y + h / 2 - (len(ls) - 1) * lh / 2 + size * 0.36
    for i, l in enumerate(ls):
        F.text(x + w / 2, y0 + i * lh, l, size, w8, fill, anchor="middle", box=(x, y, w, h))


def fig07():
    F = Fig(1600, 900, 7, "Fix the bug once, in the right layer",
            "When a bug is in the logic, fix it once in core/ and every device gets the fix, not just the one that reported it.",
            "Five-step bug-fix parity flow, then a comparison: fixing in core fixes devices A, B and C; patching one "
            "shell fixes only device A.",
            src="§ 5, Stage 4")
    steps = [("Classify the layer", "Core logic and state, or shell rendering and input?"),
             ("Go red at the seam", "Failing test first: core/ for logic, the UI seam for rendering."),
             ("Hypothesize, instrument", "Smallest repro. No guess-and-patch across files."),
             ("Fix once, right layer", "Logic bugs get fixed in core/, never in one shell."),
             ("Keep the regression test", "The minimal test stays in Tier 1, 2 or 3.")]
    for i, (t, n) in enumerate(steps):
        x, y, w, h = 64 + i * 300, 236, 272, 172
        F.rect(x, y, w, h, stroke=BLUE if i == 3 else BORDER, sw=2.5 if i == 3 else 2)
        F.badge_num(x + 38, y + 38, i + 1)
        F.text(x + 22, y + 90, t, 20, 700, box=(x, y, w, h))
        F.para(x + 22, y + 118, n, 232, 16, 22, fill=SLATE, box=(x, y, w, h))
        if i < 4:
            F.arrow([(x + w + 4, y + h / 2), (x + w + 24, y + h / 2)], size=10, sw=2)
    # panels
    for side in (0, 1):
        X = 64 if side == 0 else 810
        W = 726
        cx = X + W / 2
        F.rect(X, 440, W, 390, stroke=GREEN if side == 0 else RED, sop=0.7)
        if side == 0:
            F.check(X + 36, 482, 14); F.text(X + 62, 489, "Do: fix it once in core/", 22, 700)
        else:
            F.xmark(X + 36, 482, 14); F.text(X + 62, 489, "Don't: patch one shell", 22, 700)
        rw = F.chip(cx - 130, 514, "Bug reported on Device A", AMBER, 16, w=260)
        shells = [("web/", "Device A"), ("desktop/", "Device B"), ("mobile/", "Device C")]
        if side == 0:
            F.arrow([(cx, 550), (cx, 584)])
            F.rect(cx - 200, 586, 400, 56, rx=10, fill=BLUE, fop=0.14, stroke=BLUE, sw=2)
            F.text(cx, 621, "core/   fix + failing test now green", 18, 700, anchor="middle", box=(cx - 200, 586, 400, 56))
            for k in range(3):
                sx = cx + (k - 1) * 220
                F.arrow([(cx, 642), (cx, 660), (sx, 660), (sx, 684)] if k != 1 else [(cx, 642), (cx, 684)])
        else:
            F.rect(cx - 120, 586, 320, 56, rx=10, fill="none", stroke=SLATE, sw=1.5, dash="6 5", sop=0.6)
            F.text(cx + 40, 621, "core/   logic bug still here", 18, fill=SLATE, anchor="middle", box=(cx - 120, 586, 320, 56))
            F.arrow([(cx - 130, 531), (cx - 220, 531), (cx - 220, 684)])
        for k, (sh, dev) in enumerate(shells):
            sx = cx + (k - 1) * 220
            patched = side == 1 and k == 0
            F.rect(sx - 80, 686, 160, 44, rx=10, fill=VIOLET, fop=0.12, stroke=RED if patched else VIOLET, sw=2)
            F.text(sx, 714, sh, 17, 700, VIOLET, mono=True, anchor="middle", box=(sx - 80, 686, 160, 44))
            ok = side == 0 or k == 0
            (F.check if ok else F.xmark)(sx - 40, 760, 12)
            F.text(sx - 20, 766, dev, 17, box=(sx - 80, 740, 160, 40))
        if side == 0:
            F.text(cx, 806, "Every device is fixed, and the test guards all targets.", 16, fill=SLATE, anchor="middle")
        else:
            F.text(cx - 208, 664, "patched here", 14, fill=RED)
            F.text(cx, 806, "Device A passes. B and C keep the bug, and the shells drift apart.", 16, fill=SLATE, anchor="middle")
    return F


def fig08():
    F = Fig(1600, 900, 8, "Standard operating recipes",
            "Five common requests, and the exact chain of steps an agent follows for each one.",
            "Cheat sheet of five request types, each shown as a chain of step chips.",
            src="§ 6.B")
    rows = [
        ("Add a new feature or module", [("Agree on the public seam", TEAL), ("/tdd vertical slices in core/", BLUE),
                                         ("Bind thin shell UI", VIOLET), ("Add Tier 1 and 2 tests", GREEN),
                                         ("Run affected tiers", GREEN)]),
        ("Build a new UI screen or flow", [("/prototype if layout is open", VIOLET), ("Lock the design", AMBER),
                                           ("/tdd UI seam tests vs mock core", GREEN), ("Add 1 off-screen draw golden", GREEN)]),
        ("Add a new external hook or event", [("Define typed event in core/", BLUE), ("Hook emits data only", SLATE),
                                              ("UI observes state", VIOLET), ("Add 1 replay / golden scenario", GREEN)]),
        ("Fix a bug on Device A", [("Classify the layer", SLATE), ("/diagnosing-bugs: red at seam first", GREEN),
                                   ("Fix in core/ if logic, never one shell", BLUE), ("Verify all targets pass", GREEN)]),
        ("Add a new team, tenant or pack", [("Copy the data template", TEAL), ("Validate vs schema / graph checker", TEAL),
                                            ("Add 1 smoke replay", GREEN), ("Zero new per-team code or tests", TEAL)]),
    ]
    y0, h, g = 236, 96, 14
    for i, (req, chain) in enumerate(rows):
        y = y0 + i * (h + g)
        F.rect(64, y, 360, h, stroke=AMBER, sop=0.6)
        F.badge_num(100, y + h / 2, i + 1)
        ls_ = wrap(f"“{req}”", 18, 272, True)
        ty = y + h / 2 - (len(ls_) - 1) * 11 + 6
        for j, l in enumerate(ls_):
            F.text(132, ty + j * 22, l, 18, 700, box=(64, y, 360, h))
        n = len(chain)
        gap = 34
        cw_ = (1084 - (n - 1) * gap) / n
        for k, (t, c) in enumerate(chain):
            x = 452 + k * (cw_ + gap)
            last = (i == 4 and k == 3)
            F.rect(x, y + 12, cw_, h - 24, rx=12, fill=c, fop=0.3 if last else 0.13, stroke=c, sw=2 if last else 1.5)
            box_text(F, x, y + 12, cw_, h - 24, t, 16, w8=700 if last else 400)
            if k < n - 1:
                F.arrow([(x + cw_ + 6, y + h / 2), (x + cw_ + gap - 6, y + h / 2)], size=10, sw=2)
    # legend
    leg = [(TEAL, "contracts, data, schema"), (BLUE, "core logic"), (VIOLET, "shell / UI"), (GREEN, "tests and gates"),
           (AMBER, "human decision"), (SLATE, "triage, inputs")]
    x = 64
    for c, t in leg:
        F.rect(x, 790, 18, 18, rx=4, fill=c, fop=0.3, stroke=c, sw=1.5)
        F.text(x + 28, 805, t, 16, fill=SLATE)
        x += 28 + tw(t, 16) + 40
    return F


def fig09():
    F = Fig(1600, 1200, 9, "Where the rules live in a monorepo",
            "One dossier at the root. Each big folder gets a short CLAUDE.md that points back to it.",
            "Wireframe of a monorepo file tree with a root CLAUDE.md holding the precedence block, the dossier, untouched "
            "skills, and short scoped CLAUDE.md files in core, web, mobile and assets, with callouts.",
            src="§ 1.A to 1.C", wire=True)
    WS = dict(fill="none", stroke=SLATE, sw=1.5, sop=0.7)
    F.rect(64, 236, 540, 700, **WS)
    F.text(88, 270, "repo tree", 14, mono=True, fill=SLATE, ls=2)
    rows = [(0, "my-app/", PAPER, None), (1, "CLAUDE.md", TEAL, "root + precedence block"),
            (1, "ENGINEERING-AGENT-DOSSIER.md", TEAL, None), (1, "skills/", SLATE, "untouched"),
            (2, "tdd/ prototype/ diagnosing-bugs/ ...", SLATE, None),
            (1, "core/", BLUE, None), (2, "CLAUDE.md", TEAL, "~25 lines"),
            (1, "web/", VIOLET, None), (2, "CLAUDE.md", TEAL, "~25 lines"),
            (1, "mobile/", VIOLET, None), (2, "CLAUDE.md", TEAL, "~25 lines"),
            (1, "assets/", ORANGE, None), (2, "CLAUDE.md", TEAL, "~25 lines")]
    y0, lh = 316, 46
    ypos = {}
    for i, (ind, nm, c, note) in enumerate(rows):
        y = y0 + i * lh
        x = 92 + ind * 34
        if ind > 0:
            F.line(x - 22, y - 6, x - 8, y - 6, BORDER, 1.5)
        F.text(x, y, nm, 17 if ind < 2 or nm == "CLAUDE.md" else 15, 700 if nm.endswith("/") and ind < 2 else 400,
               c, mono=True, box=(64, 236, 540, 700), op=0.7 if (nm.startswith("tdd") ) else None)
        if note:
            nx = x + tw(nm, 17, mono=True) + 16
            F.text(nx, y, note, 14, fill=SLATE)
        ypos[i] = y
    # vertical guides
    F.line(92 + 12, y0 + 12, 92 + 12, ypos[11] - 6, BORDER, 1.5)
    for p in (3, 5, 7, 9, 11):
        F.line(92 + 34 + 12, ypos[p] + 12, 92 + 34 + 12, ypos[p + 1] - 6, BORDER, 1.5)
    # badges on tree
    F.circle(580, ypos[1] - 6, 13, fill=AMBER); F.text(580, ypos[1] - 1, "A", 14, 700, INK, anchor="middle")
    F.circle(580, ypos[8] - 6, 13, fill=AMBER); F.text(580, ypos[8] - 1, "B", 14, 700, INK, anchor="middle")
    # note under tree
    F.rect(64, 960, 540, 170, **WS)
    F.text(88, 1000, "Why scoped files?", 20, 700)
    F.para(88, 1032, "An agent working in web/ loads about 25 lines about web/, not 200+ lines of unrelated domain context.",
           490, 16, 23, fill=SLATE, box=(64, 960, 540, 170))
    F.para(88, 1096, "skills/ is never edited. Projects adapt it, not fork it.", 490, 16, 23, fill=SLATE,
           box=(64, 960, 540, 170))
    # callout A
    AX, AY, AW, AH = 680, 236, 856, 330
    F.path(f"M593 {ypos[1]-6} H640 V{AY+30} H{AX}", SLATE, 1.5, dash="5 5", op=0.8)
    F.rect(AX, AY, AW, AH, **WS)
    F.line(AX, AY + 44, AX + AW, AY + 44, SLATE, 1.5, op=0.5)
    F.circle(AX + 26, AY + 22, 13, fill=AMBER); F.text(AX + 26, AY + 27, "A", 14, 700, INK, anchor="middle")
    F.text(AX + 52, AY + 28, "CLAUDE.md (root)", 16, 700, TEAL, mono=True)
    F.text(AX + AW - 20, AY + 28, "the precedence block", 14, fill=SLATE, anchor="end")
    F.text(AX + 28, AY + 84, "## Precedence (higher wins)", 16, 700, TEAL, mono=True)
    pl = ["1. Human lead's direct prompt", "2. ENGINEERING-AGENT-DOSSIER.md", "3. Specs / ADRs / CONTEXT.md",
          "4. skills/ (constrained by 2 and 3)"]
    for k, l in enumerate(pl):
        F.text(AX + 28, AY + 118 + k * 30, l, 16, mono=True, fill=PAPER)
    for k, ww in enumerate([620, 520, 680]):
        F.ph(AX + 28, AY + 250 + k * 22, ww, 9)
    # callout B
    BX, BY, BW, BH = 680, 606, 856, 524
    F.path(f"M593 {ypos[8]-6} H640 V{BY+30} H{BX}", SLATE, 1.5, dash="5 5", op=0.8)
    F.rect(BX, BY, BW, BH, **WS)
    F.line(BX, BY + 44, BX + BW, BY + 44, SLATE, 1.5, op=0.5)
    F.circle(BX + 26, BY + 22, 13, fill=AMBER); F.text(BX + 26, BY + 27, "B", 14, 700, INK, anchor="middle")
    F.text(BX + 52, BY + 28, "web/CLAUDE.md", 16, 700, TEAL, mono=True)
    F.text(BX + BW - 20, BY + 28, "about 25 lines, same shape in every folder", 14, fill=SLATE, anchor="end")
    secs = [("1", "Pointer to the dossier", None, "Read ../ENGINEERING-AGENT-DOSSIER.md first."),
            ("2", "Public seams", [520, 440], None),
            ("3", "Test commands", [380, 460], None),
            ("4", "Skill adapter", None, None)]
    y = BY + 96
    for num, label, phs, mono in secs:
        F.text(BX + 28, y, f"## {label}", 16, 700, TEAL, mono=True)
        y += 32
        if mono:
            F.text(BX + 28, y, mono, 15, mono=True, fill=PAPER); y += 44
        if phs:
            for ww in phs:
                F.ph(BX + 28, y - 10, ww, 9); y += 22
            y += 22
        y += 10
    F.rect(BX + 20, y - 24, BW - 40, 86, rx=8, fill=TEAL, fop=0.06, stroke=TEAL, sw=1.5, sop=0.6)
    F.para(BX + 36, y + 2, "When running /tdd in this UI folder, test logic in core/ and UI behavior at DOM / "
           "accessibility seams. Never snapshot internal state.", BW - 80, 16, 24, mono=False, fill=PAPER,
           box=(BX + 20, y - 24, BW - 40, 86))
    return F


def fig10():
    F = Fig(1600, 1200, 10, "Prototype first, then test what users see",
            "While the design is open, agents build switchable variants. Once it locks, these behaviors get seam tests.",
            "Wireframe of an app screen during /prototype with a floating variant switcher and numbered callouts for the "
            "seam tests written after the design locks.",
            src="§ 5, Stages 1 and 2", wire=True)
    WS = dict(fill="none", stroke=SLATE, sw=1.5, sop=0.7)
    # ribbon
    w1 = F.chip(64, 232, "NOW: /prototype, no E2E tests yet", AMBER, 16, h=36, mono=True)
    F.arrow([(64 + w1 + 12, 250), (64 + w1 + 56, 250)])
    F.chip(64 + w1 + 66, 232, "AFTER THE DESIGN LOCKS: /tdd seam tests", GREEN, 16, h=36, mono=True)
    # browser
    BX, BY, BW, BH = 64, 300, 896, 660
    F.rect(BX, BY, BW, BH, **WS)
    F.line(BX, BY + 48, BX + BW, BY + 48, SLATE, 1.5, op=0.5)
    for k in range(3):
        F.circle(BX + 26 + k * 20, BY + 24, 6, stroke=SLATE, sw=1.5)
    F.rect(BX + 104, BY + 10, 520, 28, rx=14, fill="none", stroke=SLATE, sw=1.2, sop=0.5)
    F.text(BX + 120, BY + 30, "localhost:3000/projects/new", 14, mono=True, fill=SLATE)
    F.text(BX + 120 + tw("localhost:3000/projects/new", 14, mono=True), BY + 30, "?variant=b", 14, 700, AMBER, mono=True)
    # sidebar
    F.rect(BX + 20, BY + 68, 170, BH - 88, rx=8, **WS)
    for k in range(6):
        F.ph(BX + 40, BY + 96 + k * 34, 110 if k % 2 else 130, 10)
    # main
    MX = BX + 214
    F.text(MX, BY + 100, "Create project", 24, 700)
    F.ph(MX, BY + 116, 300, 8)
    F.text(MX, BY + 160, "Project name", 15, fill=SLATE)
    F.rect(MX - 6, BY + 166, 352, 54, rx=10, fill="none", stroke=AMBER, sw=1.5, dash="4 4")
    F.rect(MX, BY + 172, 340, 42, rx=8, **WS)
    F.text(MX, BY + 238, "Name is required", 14, fill=RED)
    F.text(MX, BY + 276, "Team", 15, fill=SLATE)
    F.rect(MX, BY + 288, 340, 42, rx=8, **WS)
    F.path(f"M{MX+312} {BY+306} l8 8 l8 -8", SLATE, 1.5)
    F.rect(MX, BY + 352, 120, 44, rx=8, fill=TEAL, fop=0.15, stroke=TEAL, sw=1.5)
    F.text(MX + 60, BY + 380, "Save", 17, 700, anchor="middle")
    F.rect(MX + 136, BY + 352, 120, 44, rx=8, **WS)
    F.text(MX + 196, BY + 380, "Cancel", 17, fill=SLATE, anchor="middle")
    # list area
    F.text(MX, BY + 440, "Recent projects", 18, 700)
    F.rect(MX, BY + 454, 640, 52, rx=8, fill=RED, fop=0.08, stroke=RED, sw=1.5, sop=0.7)
    F.text(MX + 18, BY + 486, "Couldn't load projects.", 15, fill=PAPER)
    F.rect(MX + 540, BY + 464, 84, 32, rx=6, fill="none", stroke=PAPER, sw=1.2)
    F.text(MX + 582, BY + 485, "Retry", 14, anchor="middle")
    for k in range(2):
        F.ph(MX, BY + 528 + k * 26, 640 - k * 120, 12, BORDER)
    # floating variant bar
    FX, FY, FW = BX + 230, BY + BH - 74, 470
    F.rect(FX, FY, FW, 50, rx=25, fill=INK, stroke=AMBER, sw=2)
    F.text(FX + 24, FY + 31, "PROTOTYPE", 13, 700, AMBER, mono=True, ls=1)
    for k, v in enumerate("ABC"):
        on = v == "B"
        F.rect(FX + 124 + k * 52, FY + 9, 44, 32, rx=8, fill=AMBER if on else "none", fop=0.25 if on else None,
               stroke=AMBER if on else SLATE, sw=1.5)
        F.text(FX + 146 + k * 52, FY + 31, v, 16, 700, AMBER if on else SLATE, anchor="middle")
    F.chip(FX + 296, FY + 9, "mock state", TEAL, 14, h=32, mono=True)
    # breakpoints
    F.text(BX, 1000, "Viewport contracts (no real devices)", 15, fill=SLATE)
    devs = [("mobile", 40, 70), ("tablet", 64, 84), ("desktop", 120, 84)]
    x = BX
    for nm, w, h in devs:
        F.rect(x, 1014 + (84 - h), w, h, rx=6, **WS)
        F.ph(x + 8, 1014 + (84 - h) + 12, w - 16, 6, BORDER)
        F.text(x + w / 2, 1122, nm, 14, mono=True, fill=SLATE, anchor="middle")
        x += w + 36
    # markers on mock
    def mark(cx, cy, n):
        F.circle(cx, cy, 14, fill=AMBER); F.text(cx, cy + 5, str(n), 15, 700, INK, anchor="middle")
    mark(MX + 112, BY + 362, 1)
    mark(MX + 656, BY + 466, 2)
    mark(MX + 360, BY + 232, 3)
    mark(MX + 360, BY + 170, 4)
    mark(x + 6, 1056, 5)
    # callouts
    CX, CW = 1000, 536
    items = [("Query by role and label", "getByRole('button', { name: 'Save' })", "Never CSS classes or data-testid internals."),
             ("Loading, success, error", None, "Click Save: loading state, then success. Force an error: a banner with a Retry button."),
             ("Form validation", None, "Empty submit shows an inline error. A valid submit sends an exact typed payload to core."),
             ("Keyboard and focus", None, "Tab order reaches every control. Escape closes a modal and restores focus."),
             ("Breakpoints", None, "Render at mobile, tablet and desktop with mock state. Critical controls stay visible.")]
    y = 300
    for i, (t, code, body) in enumerate(items):
        h = 146
        F.rect(CX, y, CW, h, **WS)
        mark(CX + 34, y + 36, i + 1)
        F.text(CX + 62, y + 42, t, 20, 700, box=(CX, y, CW, h))
        yy = y + 76
        if code:
            F.text(CX + 28, yy, code, 15, mono=True, fill=GREEN, box=(CX, y, CW, h)); yy += 28
        F.para(CX + 28, yy, body, CW - 56, 16, 23, fill=SLATE, box=(CX, y, CW, h))
        y += h + 12
    F.text(CX, y + 16, "Each test mocks only the network or core boundary.", 16, fill=SLATE)
    return F


def hero():
    F = Fig(1600, 600, 0, "Engineering Agent Dossier",
            None, "Banner: Engineering Agent Dossier. How I run a team of AI coding agents on big projects, without the chaos.")
    F.text(64, 170, "DOSSIER · OPERATING STANDARD", 16, mono=True, fill=AMBER, ls=2)
    F.text(60, 260, "Engineering Agent Dossier", 68, 700)
    F.lines(64, 318, ["How I run a team of AI coding agents on big projects,",
                      "without the chaos"], 26, 36, fill=SLATE)
    x = 64
    for t, c in [("One rulebook", TEAL), ("Clear jobs", ORANGE), ("Build once", BLUE), ("Check often", GREEN),
                 ("You stay in charge", AMBER)]:
        x += F.chip(x, 420, t, c, 17, h=38) + 12
    # lane motif
    doc_x, doc_y, dw, dh = 1370, 200, 116, 150
    ys = [110, 170, 230, 290, 350, 410]
    for (nm, c), ly in zip(LANES, ys):
        F.robot(1040, ly + 3, c, 14)
        F.line(1068, ly, 1250, ly, c, 3, op=0.7)
        ty = doc_y + 30 + ys.index(ly) * 18
        F.path(f"M1250 {ly} C1310 {ly} 1310 {ty} {doc_x - 4} {ty}", c, 2.5, op=0.7)
    F.doc(doc_x, doc_y, dw, dh, None, fold=24, sw=2.5, lines_ph=6)
    F.text(doc_x + dw / 2, doc_y + dh + 30, "one rulebook", 17, 700, TEAL, anchor="middle")
    # stamp
    F.add(f'<g transform="rotate(-8 1180 505)">'
          f'<rect x="1060" y="476" width="240" height="58" rx="6" fill="none" stroke="{AMBER}" stroke-width="3"/>'
          f'<rect x="1066" y="482" width="228" height="46" rx="4" fill="none" stroke="{AMBER}" stroke-width="1.2"/>'
          f'<text x="1180" y="515" class="m" font-size="26" font-weight="700" fill="{AMBER}" text-anchor="middle" letter-spacing="6">DOSSIER</text>'
          f'</g>')
    return F
