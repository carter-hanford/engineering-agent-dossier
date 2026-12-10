from lib import *


def fig01():
    F = Fig(1600, 900, 1, "Why agent teams break at scale",
            "Six ways a team of AI coding agents stalls, and the dossier rule that fixes each one.",
            "Six failure modes of large agent teams on the left, each mapped to the dossier rule that fixes it on the right.",
            src="§ 1 to 5")
    y = 246
    F.xmark(78, y - 7, 12); F.text(100, y, "Without a standard", 20, 700)
    F.check(718, y - 7, 12); F.text(740, y, "With the dossier", 20, 700)
    rows = [
        ("One build lock for everyone", "Every agent queues behind one machine for full builds",
         "Local worktrees + parallel CI", "Fast, affected-only tests per worktree. Full builds on parallel CI, shared cache.", "§ 2.B"),
        ("Rules drift as context grows", "Conflicting rules pile up; agents drift off the architecture",
         "4-tier precedence + scoped CLAUDE.md", "Human lead > dossier > specs > skills. Each folder adds ~25 lines, not 200+.", "§ 1"),
        ("Agents debate each other", "Multi-turn arguments over minor style details",
         "Quiet protocol", "Talk through contract files. Messages only for handoffs, blockers, decisions.", "§ 2.A"),
        ("Agents rewrite each other's lanes", "Silent edits to code another agent owns",
         "Strict lane ownership", "Each agent owns a named lane. Cross-lane needs become a logged contract handoff.", "§ 2.A"),
        ("Slow, brittle UI tests", "Cycles burned on slow browser and emulator runs",
         "Seam tests + runtime budgets", "Prototype first, test at the DOM seam, diff goldens off-screen, keep tiers fast.", "§ 4, 5"),
        ("Logic patched in one platform", "Fixed on one device, still broken on the others",
         "One shared core, thin shells", "Logic lives once in core/. Fix it there and every device gets the fix.", "§ 3, 5"),
    ]
    y0, h, g = 266, 84, 10
    for i, (lt, ln, rt, rn, sec) in enumerate(rows):
        y = y0 + i * (h + g)
        F.rect(64, y, 560, h)
        F.xmark(92, y + h / 2, 11)
        F.text(118, y + 35, lt, 20, 700, box=(64, y, 560, h))
        F.text(118, y + 62, ln, 16, fill=SLATE, box=(64, y, 560, h))
        F.arrow([(638, y + h / 2), (690, y + h / 2)])
        F.rect(704, y, 832, h, stroke=TEAL, sop=0.55)
        F.check(732, y + h / 2, 11)
        F.text(758, y + 35, rt, 20, 700, box=(704, y, 832, h))
        F.text(758, y + 62, rn, 16, fill=SLATE, box=(704, y, 832, h))
        F.text(1516, y + 35, sec, 14, mono=True, fill=TEAL, anchor="end", box=(704, y, 832, h))
    return F


def fig02():
    F = Fig(1600, 900, 2, "Who wins when rules conflict",
            "Four tiers of authority. Higher tiers win. Skills teach how; the dossier says where, which and what.",
            "A four-tier stack: human lead, dossier, specs and ADRs, general skills. Higher tiers win on conflict.",
            src="§ 1.A, 1.B")
    # axis
    F.arrow([(100, 742), (100, 244)], color=AMBER, size=16)
    F.text(88, 494, "WINS ON CONFLICT", 16, 700, AMBER, mono=True, anchor="middle", rot=-90, ls=2)
    tiers = [
        (1, AMBER, 1, "Human lead's direct prompt", False, "The person running the team. Their call settles it.", "always wins"),
        (2, TEAL, 1, "ENGINEERING-AGENT-DOSSIER.md", True, "Architecture, test placement and gate rules for this project.", "overrides skill defaults"),
        (3, TEAL, 0.5, "Specs / ADRs / CONTEXT.md", False, "Domain vocabulary and module-specific decisions.", None),
        (4, SLATE, 0.7, "General skills (skills/)", False, "Their methodology applies, constrained by tiers 2 and 3.", "follows tiers 2 and 3"),
    ]
    y0, h, g, x, w = 236, 118, 14, 150, 740
    for i, (n, c, op, title, mono, note, pill) in enumerate(tiers):
        y = y0 + i * (h + g)
        F.rect(x, y, w, h, stroke=c, sop=op)
        F.badge_num(x + 42, y + h / 2, n)
        F.text(x + 80, y + 36, f"TIER {n}", 14, mono=True, fill=SLATE, ls=2, box=(x, y, w, h))
        if mono:
            F.text(x + 80, y + 68, title, 22, 700, fill=TEAL, mono=True, box=(x, y, w, h))
        else:
            F.text(x + 80, y + 68, title, 24, 700, box=(x, y, w, h))
        F.text(x + 80, y + 96, note, 16, fill=SLATE, box=(x, y, w, h))
        if pill:
            pw = tw(pill, 14) + 28
            F.chip(x + w - 20 - pw, y + 18, pill, c, size=14, h=28)
    # right column
    X, Wd = 940, 596
    F.rect(X, 236, Wd, 214)
    F.text(X + 28, 276, "Skills teach HOW", 24, 700)
    F.text(X + 28, 304, "skills/ stays untouched. Same methodology in every project.", 16, fill=SLATE, box=(X, 236, Wd, 214))
    cx, cy = X + 28, 330
    for sk in ["/tdd", "/prototype", "/diagnosing-bugs", "/codebase-design", "/code-review"]:
        ww = tw(sk, 16, mono=True) + 28
        if cx + ww > X + Wd - 28:
            cx, cy = X + 28, cy + 46
        F.chip(cx, cy, sk, SLATE, 16, mono=True)
        cx += ww + 12
    F.text(X + 28, 426, "On conflict, a skill default gives way to the dossier.", 16, fill=SLATE, box=(X, 236, Wd, 214))

    F.rect(X, 470, Wd, 280, stroke=TEAL, sop=0.8)
    F.text(X + 28, 512, "The dossier defines", 24, 700)
    F.text(X + 28, 540, "Project truth that every skill works inside:", 16, fill=SLATE)
    rows = [("WHERE", "code and tests live"), ("WHICH", "gates run, and when"), ("WHAT", "architectural boundaries exist")]
    for i, (k, v) in enumerate(rows):
        yy = 566 + i * 58
        F.chip(X + 28, yy, k, TEAL, 16, h=36, mono=True, w=104, bold=True)
        F.text(X + 148, yy + 24, v, 20, box=(X, 470, Wd, 280))
    # bottom note
    F.doc(150, 784, 30, 38, fold=10)
    F.text(198, 800, "Paste this exact block into the root CLAUDE.md and every scoped CLAUDE.md.", 20)
    F.text(198, 826, "Every agent then resolves conflicts the same way, no matter which folder it starts in.", 16, fill=SLATE)
    return F
