"""Build the dossier figures: SVG + 2x PNG (headless Chrome), then run the layout checker.

Usage: python3 build.py            # everything
       python3 build.py simple     # just the simple set (+ hero)
       python3 build.py technical  # just the technical appendix
       python3 build.py simple03 fig07 ...
"""
import sys, os, re, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figs_a, figs_b, figs_c, figs_simple
MODS = (figs_a, figs_b, figs_c, figs_simple)
OUT = os.path.join(HERE, "..", "..", "assets", "visuals")
CHK = os.path.join(tempfile.gettempdir(), "dossier-visuals-check")
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
os.makedirs(CHK, exist_ok=True)
SIMPLE = {"simple01": "simple-01-problem", "simple02": "simple-02-rulebook", "simple03": "simple-03-jobs",
          "simple04": "simple-04-build-once", "simple05": "simple-05-check-often", "simple06": "simple-06-fix-once",
          "hero": "hero"}
TECH = {"fig01": "fig-01-why", "fig02": "fig-02-precedence", "fig03": "fig-03-team-model",
        "fig04": "fig-04-architecture", "fig05": "fig-05-test-tiers", "fig06": "fig-06-ui-workflow",
        "fig07": "fig-07-bug-fix", "fig08": "fig-08-recipes", "fig09": "fig-09-wireframe-repo",
        "fig10": "fig-10-wireframe-prototype"}
names = dict(SIMPLE)
names.update({k: "technical/" + v for k, v in TECH.items()})
args = sys.argv[1:]
if not args:
    want = list(names)
elif args == ["simple"]:
    want = list(SIMPLE)
elif args == ["technical"]:
    want = list(TECH)
else:
    want = args
checked = []
for k in want:
    mod = next(m for m in MODS if hasattr(m, k))
    F = getattr(mod, k)()
    svg = F.render()
    base = os.path.basename(names[k])
    chk = os.path.join(CHK, base + ".svg")
    open(chk, "w").write(svg)
    checked.append(chk)
    clean = re.sub(r' data-(box|rot)="[^"]*"', "", svg)
    assert "—" not in clean, "em dash in " + k
    p = os.path.join(OUT, names[k] + ".svg")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(clean)
    png = os.path.join(OUT, names[k] + ".png")
    subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                    f"--window-size={F.W},{F.H}", f"--screenshot={os.path.abspath(png)}", "file://" + os.path.abspath(p)],
                   capture_output=True)
    print("built", names[k], flush=True)
subprocess.run([sys.executable, os.path.join(HERE, "check.py")] + checked)
