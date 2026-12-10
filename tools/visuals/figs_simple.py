"""The simple set: plain-English figures for non-technical readers (product people and anyone new to AI agents)."""
from lib import *


def S(n, title, sub, desc):
    return Fig(1600, 900, 100 + n, title, sub, desc, tag=f"DOSSIER · {n:02d}")


def takeaway(F, txt):
    y = 778
    F.rect(64, y, 1472, 58, rx=12, fill=AMBER, fop=0.08, stroke=AMBER, sw=1.5, sop=0.6)
    F.text(90, y + 37, "In plain terms:", 21, 700, AMBER)
    F.text(90 + tw("In plain terms:", 21, True) + 14, y + 37, txt, 21, box=(64, y, 1472, 58))


# ---------- icons ----------
def phone(F, cx, cy, s=1.0, color=VIOLET):
    w, h = 60 * s, 104 * s
    F.rect(cx - w / 2, cy - h / 2, w, h, rx=10 * s, fill=PANEL, stroke=color, sw=2.5)
    F.rect(cx - w / 2 + 6 * s, cy - h / 2 + 12 * s, w - 12 * s, h - 30 * s, rx=3 * s, fill=color, fop=0.12, stroke=None)
    F.circle(cx, cy + h / 2 - 9 * s, 3 * s, fill=color)


def browser(F, cx, cy, s=1.0, color=VIOLET):
    w, h = 130 * s, 96 * s
    x, y = cx - w / 2, cy - h / 2
    F.rect(x, y, w, h, rx=8 * s, fill=PANEL, stroke=color, sw=2.5)
    F.line(x, y + 22 * s, x + w, y + 22 * s, color, 2)
    for k in range(3):
        F.circle(x + 12 * s + k * 10 * s, y + 11 * s, 3 * s, fill=color)
    F.rect(x + 10 * s, y + 32 * s, w - 20 * s, h - 42 * s, rx=3 * s, fill=color, fop=0.12, stroke=None)


def monitor(F, cx, cy, s=1.0, color=VIOLET):
    w, h = 130 * s, 84 * s
    x, y = cx - w / 2, cy - h / 2 - 8 * s
    F.rect(x, y, w, h, rx=8 * s, fill=PANEL, stroke=color, sw=2.5)
    F.rect(x + 8 * s, y + 8 * s, w - 16 * s, h - 16 * s, rx=3 * s, fill=color, fop=0.12, stroke=None)
    F.line(cx, y + h, cx, y + h + 14 * s, color, 2.5)
    F.line(cx - 26 * s, y + h + 16 * s, cx + 26 * s, y + h + 16 * s, color, 3)


def device(F, kind, cx, cy, s=1.0, color=VIOLET):
    {"phone": phone, "web": browser, "desktop": monitor}[kind](F, cx, cy, s, color)


def server(F, cx, cy, s=1.0, color=SLATE):
    w, h = 92 * s, 118 * s
    x, y = cx - w / 2, cy - h / 2
    F.rect(x, y, w, h, rx=8 * s, fill=PANEL, stroke=color, sw=2.5)
    for k in range(3):
        yy = y + 14 * s + k * 34 * s
        F.rect(x + 10 * s, yy, w - 20 * s, 22 * s, rx=4 * s, fill="none", stroke=color, sw=1.5, sop=0.7)
        F.circle(x + w - 22 * s, yy + 11 * s, 3.5 * s, fill=GREEN if k == 0 else color)


# ---------- figures ----------
def simple01():
    F = S(1, "One big project, ten AI teammates, no rules",
          "More AI teammates should mean more speed. Without shared rules, you get four kinds of chaos instead.",
          "Four problems when many AI agents work on one project without rules: waiting in line for one machine, "
          "conflicting instructions, overwriting each other's work, and bugs fixed on one device only.")
    cards = [("Everyone waits in line for one machine",
              "Ten AI teammates share one computer for big jobs, so most of them sit idle."),
             ("Everyone follows different instructions",
              "Rules pile up and clash, so each AI teammate drifts in its own direction."),
             ("They redo or overwrite each other's work",
              "Two AI teammates change the same thing and undo each other's progress."),
             ("Fixed on the phone, still broken online",
              "A bug gets patched in the phone app while the website keeps the same bug.")]
    for i, (cap, body) in enumerate(cards):
        x, y, w, h = 64 + i * 376, 236, 344, 520
        cx = x + w / 2
        F.rect(x, y, w, h)
        F.xmark(x + 32, y + 32, 13)
        iy = y + 166
        capy = y + 268
        if i == 0:
            server(F, cx + 92, iy)
            for k in range(4):
                F.robot(cx - 128 + k * 46, iy + 24, [BLUE, VIOLET, PINK, ORANGE][k], 16)
            F.line(cx - 150, iy + 56, cx + 24, iy + 56, SLATE, 2, dash="6 6")
            F.text(cx - 63, capy, "waiting...", 16, fill=SLATE, anchor="middle", italic=True)
        elif i == 1:
            cols = [BLUE, PINK, ORANGE]
            for k in range(3):
                rx_ = cx - 96 + k * 96
                F.robot(rx_, iy - 34, cols[k], 18)
                F.doc(rx_ - 26, iy + 4, 52, 66, None, color=cols[k], fold=14, lines_ph=3 - (k % 2))
            F.text(cx, capy, "three versions of the rules", 16, fill=SLATE, anchor="middle", italic=True)
        elif i == 2:
            F.robot(cx - 108, iy, BLUE, 20)
            F.robot(cx + 108, iy, VIOLET, 20)
            F.doc(cx - 32, iy - 42, 64, 84, None, fold=16, lines_ph=4)
            F.arrow([(cx - 80, iy), (cx - 40, iy)], color=BLUE)
            F.arrow([(cx + 80, iy), (cx + 40, iy)], color=VIOLET)
            F.text(cx, capy, "same file, two editors", 16, fill=SLATE, anchor="middle", italic=True)
        else:
            phone(F, cx - 80, iy, 0.95)
            F.check(cx - 50, iy - 52, 13)
            browser(F, cx + 64, iy, 0.95)
            F.xmark(cx + 116, iy - 52, 13)
            F.text(cx, capy, "only one app got the fix", 16, fill=SLATE, anchor="middle", italic=True)
        ls = wrap(cap, 24, w - 56, True)
        for j, l in enumerate(ls):
            F.text(x + 28, y + 330 + j * 31, l, 24, 700, box=(x, y, w, h))
        F.para(x + 28, y + 330 + len(ls) * 31 + 18, body, w - 56, 18, 26, fill=SLATE, box=(x, y, w, h))
    takeaway(F, "adding AI teammates without rules adds traffic jams and repeat bugs, not speed.")
    return F


def simple02():
    F = S(2, "One rulebook everyone reads first",
          "Every AI teammate checks the same chain of command before it starts work.",
          "Chain of command: you have the final say, then the team rulebook, then project notes, then general know-how.")
    F.arrow([(100, 700), (100, 246)], color=AMBER, size=16)
    F.text(86, 473, "HIGHER WINS", 16, 700, AMBER, mono=True, anchor="middle", rot=-90, ls=3)
    levels = [(AMBER, 1, "You", "The final say, every time.", "always wins"),
              (TEAL, 1, "The team rulebook", "How this project is built and checked.", None),
              (TEAL, 0.5, "Project notes", "Names and decisions for each part of the project.", None),
              (SLATE, 0.7, "General know-how", "Good habits that work on any project.", None)]
    for i, (c, op, t, d, pill) in enumerate(levels):
        x, y, w, h = 150, 236 + i * 120, 780, 106
        F.rect(x, y, w, h, stroke=c, sop=op, sw=2.5 if i == 0 else 2)
        icx = x + 58
        if i == 0:
            F.human(icx, y + h / 2, 30)
        elif i < 3:
            F.doc(icx - 22, y + 24, 44, 58, None, color=TEAL, fold=12, lines_ph=3 if i == 1 else 2)
        else:
            F.rect(icx - 26, y + 26, 52, 54, rx=6, fill=PANEL, stroke=SLATE, sw=2)
            F.line(icx, y + 26, icx, y + 80, SLATE, 2)
        F.text(x + 116, y + 46, t, 28, 700, box=(x, y, w, h))
        F.text(x + 116, y + 78, d, 19, fill=SLATE, box=(x, y, w, h))
        if pill:
            pw = tw(pill, 16) + 28
            F.chip(x + w - 24 - pw, y + 20, pill, AMBER, 16, h=32)
    # example
    X, W = 980, 556
    F.rect(X, 236, W, 466)
    F.text(X + 28, 280, "When two instructions clash", 24, 700)
    F.rect(X + 28, 306, W - 56, 82, rx=12, fill=SLATE, fop=0.08, stroke=SLATE, sw=1.5, sop=0.7)
    F.text(X + 48, 338, "General know-how says:", 16, fill=SLATE)
    F.text(X + 48, 368, "“Test it the usual way.”", 20)
    F.rect(X + 28, 404, W - 56, 82, rx=12, fill=TEAL, fop=0.08, stroke=TEAL, sw=1.5)
    F.text(X + 48, 436, "The team rulebook says:", 16, fill=TEAL)
    F.text(X + 48, 466, "“On this project, test it our way.”", 20)
    F.arrow([(X + W / 2, 494), (X + W / 2, 528)])
    F.robot(X + 56, 566, GREEN, 18)
    F.text(X + 90, 562, "The AI teammate follows", 20, 700)
    F.text(X + 90, 588, "the rulebook.", 20, 700)
    F.para(X + 28, 640, "The rulebook is a short file every AI agent reads first (CLAUDE.md).", W - 56, 16, 22,
           fill=SLATE, box=(X, 236, W, 466))
    takeaway(F, "when instructions conflict, the higher one wins, and you're always on top.")
    return F


def simple03():
    F = S(3, "Everyone has one job",
          "Each AI teammate owns one area. They pass work through shared notes, and you approve the big calls.",
          "You at the top approving decisions, a coordinator passing work along, five AI teammates with one job each, "
          "and shared notes they all work from.")
    F.human(800, 270, 32)
    F.text(846, 266, "You", 22, 700)
    F.text(846, 290, "Approve the big decisions", 17, fill=SLATE)
    F.arrow([(800, 305), (800, 340)], dash="8 4")
    F.agent(620, 342, 360, 78, TEAL, "Coordinator", "Passes work along")
    jobs = [("Logic", BLUE, "How things work"), ("Screens", VIOLET, "What people see"),
            ("Devices", PINK, "Phone, web, desktop"), ("Graphics", ORANGE, "Images and art"),
            ("Quality check", GREEN, "Tests every change")]
    centers = [64 + i * 300 + 136 for i in range(5)]
    F.line(800, 420, 800, 450, SLATE, 2.5, dash="8 4")
    F.line(centers[0], 450, centers[-1], 450, SLATE, 2.5, dash="8 4")
    for cx in centers:
        F.arrow([(cx, 450), (cx, 480)], dash="8 4")
    F.text(centers[0] + 12, 440, "hand-offs and questions only", 16, fill=SLATE)
    for i, (t, c, d) in enumerate(jobs):
        x = 64 + i * 300
        F.agent(x, 482, 272, 96, c, t, d, name_size=22)
        F.arrow([(centers[i], 582), (centers[i], 634)], both=True)
    F.rect(64, 636, 1472, 118, stroke=TEAL)
    for k in range(3):
        F.doc(96 + k * 30, 660 + k * 4, 52, 66, None, fold=14, lines_ph=3)
    F.text(232, 690, "Shared notes", 26, 700, fill=TEAL)
    F.text(232, 722, "Agreed plans every AI teammate works from, instead of arguing it out.", 19, fill=SLATE)
    takeaway(F, "no stepping on each other's work, and no endless back-and-forth.")
    return F


def simple04():
    F = S(4, "Build it once, use it everywhere",
          "The thinking happens in one shared brain. The website, desktop app and phone app just show the result.",
          "One shared brain holds all the logic and feeds the website, desktop app and phone app, which only display it.")
    F.rect(100, 256, 520, 480, rx=28, fill=BLUE, fop=0.1, stroke=BLUE, sw=3)
    F.text(360, 352, "Shared brain", 40, 700, anchor="middle")
    F.text(360, 392, "All the logic, written once", 20, fill=SLATE, anchor="middle")
    for k, t in enumerate(["How things work", "What it remembers", "What happens next"]):
        F.chip(190, 446 + k * 80, t, BLUE, 20, h=56, w=340, fill_op=0.16)
    rows = [("web", "Website"), ("desktop", "Desktop app"), ("phone", "Phone app")]
    for k, (kind, nm) in enumerate(rows):
        cy = 330 + k * 166
        F.arrow([(624, 496), (700, 496), (700, cy), (800, cy)] if k != 1 else [(624, 496), (800, 496)], color=BLUE)
        device(F, kind, 890, cy, 1.0)
        F.text(990, cy - 6, nm, 28, 700)
        F.text(990, cy + 26, "Just displays it. No logic of its own.", 19, fill=SLATE)
    takeaway(F, "the logic lives in one place, so every device behaves the same.")
    return F


def simple05():
    F = S(5, "Check work constantly, in small fast steps",
          "Tiny checks run all the time. Big, slow checks run rarely. The full check waits for release day.",
          "Staircase of four checks: quick checks in seconds after every change, bigger checks less often, "
          "and the full check only before release.")
    steps = [("Quick check", "seconds", "After every change", 12, 110),
             ("Bigger check", "under 1 min", "When shared logic changes", 6, 190),
             ("Screen check", "2 to 5 min", "When the look changes", 3, 270),
             ("Full check", "release only", "Before anything ships", 1, 350)]
    base = 640
    for i, (nm, time, when, dots, h) in enumerate(steps):
        x, w = 64 + i * 376, 344
        y = base - h
        op = [0.36, 0.24, 0.15, 0.08][i]
        F.rect(x, y, w, h, rx=14, fill=GREEN, fop=op, stroke=GREEN, sw=2)
        F.text(x + w / 2, y + 66, time, 34, 700, anchor="middle", box=(x, y, w, h))
        F.text(x + 4, y - 18, nm, 26, 700)
        F.text(x + 4, base + 40, when, 19, fill=PAPER)
        for d in range(dots):
            F.circle(x + 12 + d * 27, base + 74, 8, fill=GREEN, fop=0.85)
    F.text(64, base + 112, "Each dot is one run. Quick checks run the most.", 16, fill=SLATE)
    takeaway(F, "problems get caught in seconds, not days.")
    return F


def simple06():
    F = S(6, "Fix it once, fixed everywhere",
          "If a phone bug really lives in the shared brain, patching the phone just hides it. Fix the brain instead.",
          "Right way: a phone bug is traced to the shared brain and fixed there, so the website, desktop app and phone "
          "app all work. Wrong way: patching only the phone leaves the other two broken.")
    for side in (0, 1):
        X, W = (64, 724) if side == 0 else (812, 724)
        cx = X + W / 2
        F.rect(X, 236, W, 520, stroke=GREEN if side == 0 else RED, sop=0.7)
        if side == 0:
            F.check(X + 38, 280, 15); F.text(X + 66, 288, "Right way: fix the shared brain", 24, 700)
        else:
            F.xmark(X + 38, 280, 15); F.text(X + 66, 288, "Wrong way: patch only the phone", 24, 700)
        F.chip(cx - 150, 316, "Bug reported on the phone", AMBER, 18, h=40, w=300)
        devs = [("phone", "Phone"), ("web", "Website"), ("desktop", "Desktop")]
        dx = [cx - 220, cx, cx + 220]
        if side == 0:
            F.arrow([(cx, 358), (cx, 396)])
            F.rect(cx - 170, 398, 340, 66, rx=14, fill=BLUE, fop=0.16, stroke=BLUE, sw=2.5)
            F.text(cx, 440, "Shared brain: fixed here", 22, 700, anchor="middle")
            for k in range(3):
                F.arrow([(cx, 466), (cx, 486), (dx[k], 486), (dx[k], 520)] if k != 1 else [(cx, 466), (cx, 520)])
        else:
            F.rect(cx - 120, 398, 340, 66, rx=14, fill="none", stroke=SLATE, sw=1.5, dash="6 5", sop=0.6)
            F.text(cx + 50, 440, "Shared brain: bug still here", 20, fill=SLATE, anchor="middle")
            F.arrow([(cx - 150, 336), (cx - 220, 336), (cx - 220, 520)])
            F.text(cx - 206, 500, "patched here", 16, fill=RED)
        for k, (kind, nm) in enumerate(devs):
            ok = side == 0 or k == 0
            device(F, kind, dx[k], 592, 0.85, VIOLET)
            (F.check if ok else F.xmark)(dx[k] - 30, 676, 13)
            F.text(dx[k] - 10, 683, nm, 20)
        F.text(cx, 730, "All three apps work, and a test keeps it that way." if side == 0
               else "The website and desktop app keep the bug.", 18, fill=SLATE, anchor="middle")
    takeaway(F, "fix the real cause once, and the same bug doesn't come back somewhere else.")
    return F
