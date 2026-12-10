import os
import os
P = os.path.dirname(os.path.abspath(__file__))
LANES = [("Logic","#7AA2F7","core/"),("Screens","#B794F4","web/"),("Devices","#F687B3","desktop/"),
         ("Graphics","#F6AD55","assets/"),("Quality check","#68D391","tests/"),("Coordinator","#4FD1C5","router/")]
AMBER="#F2A93B"; TEAL="#4FD1C5"; BLUE="#7AA2F7"; VIOLET="#B794F4"; GREEN="#68D391"; RED="#F56565"; SLATE="#9FB0C8"; PAPER="#F4F1EA"

SCENES = []  # (id, dur)

def human_svg():
    return ('<svg viewBox="0 0 100 100"><circle cx="50" cy="38" r="15" fill="none" stroke="#F2A93B" stroke-width="5"/>'
            '<path d="M22 82 C24 62 76 62 78 82" fill="none" stroke="#F2A93B" stroke-width="5" stroke-linecap="round"/></svg>')

def doc(id_, x, y, w, h, text, color=TEAL, extra=""):
    f = 18
    return (f'<div id="{id_}" class="doc" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;color:{color};{extra}">'
            f'<svg viewBox="0 0 {w} {h}"><path d="M2 2 H{w-f} L{w-2} {f} V{h-2} H2 Z" fill="#0F1B2D" stroke="{color}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<path d="M{w-f} 2 V{f} H{w-2}" fill="none" stroke="{color}" stroke-width="2.5" stroke-linejoin="round"/></svg><span>{text}</span></div>')

def agent(id_, x, y, w, h, name, role, lane, extra=""):
    r = f'<div class="arole">{role}</div>' if role else ''
    n = f'<div><div class="aname">{name}</div>{r}</div>' if name else ''
    return (f'<div id="{id_}" class="agent" style="--lane:{lane};left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}">'
            f'<div class="bar"></div><div class="bot"><i></i><i></i></div>{n}</div>')

def header(p, fig, title, sub):
    return (f'<div class="hdr"><div id="{p}-tag" class="tag">DOSSIER · FIG {fig}</div>'
            f'<h2 id="{p}-title" class="title">{title}</h2><p id="{p}-sub" class="sub">{sub}</p></div>')

HDR_JS = """
function hdrIn(p, t0) {
  tl.fromTo('#'+p+'-tag', {opacity:0}, {opacity:1, duration:0.2, ease:'power2.out'}, t0);
  tl.fromTo('#'+p+'-title', {opacity:0, filter:'blur(8px)'}, {opacity:1, filter:'blur(0px)', duration:0.2, ease:'power4.out'}, t0+0.1);
  tl.fromTo('#'+p+'-sub', {opacity:0, filter:'blur(6px)'}, {opacity:1, filter:'blur(0px)', duration:0.2, ease:'power4.out'}, t0+0.35);
}
function popIn(sel, t, from) {
  tl.fromTo(sel, Object.assign({opacity:0, scale:0.6}, from||{}), {opacity:1, scale:1, x:0, y:0, duration:0.35, ease:'back.out(1.6)'}, t);
}
function riseIn(sel, t, dy, stagger) {
  tl.fromTo(sel, {opacity:0, y:dy||24}, {opacity:1, y:0, duration:0.45, ease:'expo.out', stagger:stagger||0}, t);
}
function blurIn(sel, t) {
  tl.fromTo(sel, {opacity:0, filter:'blur(8px)'}, {opacity:1, filter:'blur(0px)', duration:0.2, ease:'power4.out'}, t);
}
function stampIn(sel, t, rot) {
  tl.fromTo(sel, {opacity:0, scale:1.9, rotation:rot}, {opacity:1, scale:1, rotation:rot, duration:0.22, ease:'power4.in'}, t);
}
"""

def scene(sid, dur, body, js, css=""):
    SCENES.append((sid, dur))
    html = f"""<template>
  <link rel="stylesheet" href="assets/dossier.css" />
  <style>
    #root {{ position: absolute; inset: 0; }}
    #{sid}-wrap {{ position: absolute; inset: 0; }}
{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1920" data-height="1080">
    <div id="{sid}-wrap">
{body}
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{HDR_JS}
{js}
    tl.to('#{sid}-wrap', {{opacity:0, filter:'blur(8px)', duration:0.22, ease:'power3.in'}}, {dur - 0.3:.2f});
    window.__timelines["{sid}"] = tl;
  </script>
</template>
"""
    open(f"{P}/compositions/{sid}.html", "w").write(html)

# ---------- S1 title ----------
bars = "".join(f'<div id="s1-lane{i}" class="lanebar" style="left:{120+i*232}px;background:{c}"></div>' for i,(n,c,r) in enumerate(LANES))
scene("s1", 5.0, f"""
  <div id="s1-tag" class="tag" style="position:absolute;left:120px;top:296px;font-size:28px">DOSSIER · FIG 00</div>
  <h1 id="s1-title" class="title" style="position:absolute;left:114px;top:340px;font-size:112px;margin:0;width:1700px">Engineering Agent Dossier</h1>
  <p id="s1-sub" class="sub" style="position:absolute;left:120px;top:500px;font-size:42px;margin:0;color:#9FB0C8">How I run a team of AI coding agents on big projects</p>
  {bars}
  <div id="s1-note" class="note" style="position:absolute;left:120px;top:640px">One rulebook. One job each. You have the final say.</div>
  <div id="s1-stamp" class="stamp" style="left:1290px;top:760px;font-size:40px">Team playbook</div>
""", """
blurIn('#s1-sub', 0.35);
tl.fromTo('.lanebar', {scaleX:0}, {scaleX:1, duration:0.4, ease:'expo.out', stagger:0.08, transformOrigin:'0% 50%'}, 0.8);
blurIn('#s1-note', 1.3);
stampIn('#s1-stamp', 2.0, -6);
""", css="    .lanebar { position:absolute; top:600px; width:216px; height:10px; border-radius:5px; }")

# ---------- S2 problem ----------
q = ""
for i in range(10):
    n,c,r = LANES[i % 6]
    q += agent(f"s2-a{i}", 1230 - i*112, 560, 100, 92, "", "", c, "padding:0;justify-content:center")
lock_svg = ('<svg viewBox="0 0 100 110" style="width:110px;height:120px"><path d="M28 48 V32 a22 22 0 0 1 44 0 V48" fill="none" stroke="#F56565" stroke-width="8" stroke-linecap="round"/>'
            '<rect x="14" y="48" width="72" height="56" rx="8" fill="none" stroke="#F56565" stroke-width="8"/><circle cx="50" cy="74" r="7" fill="#F56565"/></svg>')
scene("s2", 6.5, f"""
  {header("s2","01","The problem","Ten AI teammates, no rules.")}
  {doc("s2-d0", 120, 330, 220, 66, "rules A")}
  {doc("s2-d1", 380, 330, 220, 66, "rules B")}
  {doc("s2-d2", 640, 330, 220, 66, "rules C")}
  <div id="s2-c1" class="lbl" style="position:absolute;left:920px;top:342px">They follow different instructions</div>
  <div id="s2-b0" class="panel lbl" style="left:220px;top:444px;padding:6px 20px;border-radius:12px">my way!</div>
  <div id="s2-b1" class="panel lbl" style="left:440px;top:444px;padding:6px 20px;border-radius:12px">no, my way!</div>
  <div id="s2-c2" class="lbl" style="position:absolute;left:740px;top:452px">They redo each other's work</div>
  {q}
  <div id="s2-lock" class="panel" style="left:1380px;top:430px;width:420px;height:330px;border-color:#F56565;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">
    {lock_svg}<div class="lbl">One build at a time</div></div>
  <div id="s2-wait" class="note" style="position:absolute;left:214px;top:690px">They wait in line for one build</div>
  <div id="s2-stamp" class="stamp" style="left:1420px;top:800px;font-size:36px;color:#F56565;border-color:#F56565">Bottleneck</div>
""", """
hdrIn('s2', 0.1);
tl.fromTo('#s2-d0,#s2-d1,#s2-d2', {opacity:0, y:-20, rotation:0}, {opacity:1, y:0, rotation:(i)=>[-4,3,-2][i], duration:0.45, ease:'expo.out', stagger:0.12}, 0.6);
tl.fromTo('#s2-lock', {opacity:0, scale:0.9}, {opacity:1, scale:1, duration:0.4, ease:'expo.out'}, 0.7);
tl.fromTo('[id^=s2-a]', {opacity:0, x:-520}, {opacity:1, x:0, duration:0.6, ease:'expo.out', stagger:0.08}, 1.0);
blurIn('#s2-wait', 2.3);
blurIn('#s2-c1', 1.0);
popIn('#s2-b0', 3.0); popIn('#s2-b1', 3.25); blurIn('#s2-c2', 3.4);
stampIn('#s2-stamp', 4.2, -6);
""")

# ---------- S3 precedence ----------
tiers = [("You (final say)","Your direct instructions.",AMBER,False),
         ("Team rulebook","One rulebook everyone reads first.",TEAL,False),
         ("Project notes","Decisions about this project.",SLATE,False),
         ("General know-how","Good habits. Never beats the rulebook.",SLATE,False)]
rows = ""
for i,(n,d,c,mono) in enumerate(tiers):
    y = 300 + i*140
    icon = f'<div class="human" style="position:relative;width:64px;height:64px;flex:none">{human_svg()}</div>' if i==0 else ""
    dstyle = f'font-family:\'JetBrains Mono\',Menlo,monospace;color:{TEAL};font-size:28px' if mono else ''
    rows += (f'<div id="s3-t{i}" class="agent" style="--lane:{c};left:300px;top:{y}px;width:1220px;height:120px;gap:24px;padding-left:36px;{'border-color:'+c if i<2 else ''}">'
             f'<div class="bar"></div><div class="num">{i+1}</div>{icon}<div class="aname" style="font-size:36px;width:340px">{n}</div>'
             f'<div class="note" style="{dstyle}">{d}</div></div>')
scene("s3", 5.5, f"""
  {header("s3","02","Chain of command","When instructions clash, the higher one wins.")}
  {rows}
  <svg id="s3-arrow" style="position:absolute;left:1560px;top:300px;width:60px;height:540px;overflow:visible">
    <line x1="30" y1="536" x2="30" y2="14" stroke="#F2A93B" stroke-width="3" stroke-linecap="round"/>
    <polygon points="30,0 18,22 42,22" fill="#F2A93B"/></svg>
  <div id="s3-wins" class="lbl" style="position:absolute;left:1640px;top:300px;width:220px;color:#F2A93B;font-weight:700">Higher wins</div>
""", """
hdrIn('s3', 0.1);
['#s3-t3','#s3-t2','#s3-t1','#s3-t0'].forEach((s,i)=>{
  tl.fromTo(s, {opacity:0, y:-70}, {opacity:1, y:0, duration:0.45, ease:'expo.out'}, 0.8 + i*0.45);
});
tl.fromTo('#s3-arrow', {opacity:0, scaleY:0}, {opacity:1, scaleY:1, transformOrigin:'50% 100%', duration:0.5, ease:'power3.out'}, 2.8);
blurIn('#s3-wins', 3.2);
""")

# ---------- S4 lanes ----------
rows = ""
for i,(n,c,r) in enumerate(LANES):
    y = 300 + i*110
    rows += agent(f"s4-a{i}", 80, y, 430, 92, n, "AI teammate", c)
    rows += (f'<div id="s4-s{i}" class="panel" style="left:530px;top:{y}px;width:970px;height:92px;overflow:hidden">'
             f'<div id="s4-p{i}" class="prog" style="background:{c}"></div></div>')
scene("s4", 6.5, f"""
  {header("s4","03","Everyone has one job","Each AI teammate works in its own space and passes shared notes.")}
  {rows}
  <div id="s4-h" class="panel" style="left:1530px;top:300px;width:310px;height:642px">
    <div class="human" style="left:90px;top:26px;width:130px;height:130px">{human_svg()}</div>
    <div class="lbl" style="position:absolute;left:0;width:306px;top:172px;text-align:center;font-weight:700;color:#F2A93B">You (final say)</div>
    <div class="note" style="position:absolute;left:0;width:306px;top:216px;text-align:center;font-size:24px">You approve decisions</div>
  </div>
  {doc("s4-d0", 700, 316, 240, 60, "shared notes")}
  {doc("s4-d1", 1240, 426, 240, 60, "shared notes")}
  {doc("s4-d2", 700, 646, 240, 60, "shared notes")}
  {doc("s4-d3", 1180, 866, 260, 60, "a decision")}
  <div id="s4-stamp" class="stamp" style="left:1572px;top:590px;font-size:30px;padding:6px 14px">Approved</div>
  <div id="s4-ok" class="badge ok" style="left:1436px;top:762px">&#10003;</div>
""", """
hdrIn('s4', 0.1);
for (let i=0;i<6;i++) tl.fromTo('#s4-a'+i+',#s4-s'+i, {opacity:0, x:-40}, {opacity:1, x:0, duration:0.45, ease:'expo.out'}, 0.6 + i*0.08);
tl.fromTo('#s4-h', {opacity:0, x:40}, {opacity:1, x:0, duration:0.45, ease:'expo.out'}, 1.0);
const rates = [4.2, 5.0, 3.6, 4.6, 5.2, 3.9];
for (let i=0;i<6;i++) tl.fromTo('#s4-p'+i, {scaleX:0}, {scaleX:1, transformOrigin:'0% 50%', duration:rates[i], ease:'none'}, 1.2);
function hand(id, t, dx, dy) {
  tl.fromTo(id, {opacity:0, scale:0.6}, {opacity:1, scale:1, duration:0.3, ease:'back.out(1.6)'}, t);
  tl.fromTo(id, {x:0, y:0}, {x:dx, y:dy, duration:0.6, ease:'power2.inOut'}, t+0.35);
}
hand('#s4-d0', 1.9, 300, 110);
hand('#s4-d1', 2.6, -480, 110);
hand('#s4-d2', 3.3, 300, 110);
hand('#s4-d3', 4.0, 380, -160);
stampIn('#s4-stamp', 5.1, -8);
popIn('#s4-ok', 5.45);
""", css="    .prog { position:absolute; left:0; bottom:0; width:100%; height:10px; opacity:0.85; }")

# ---------- S5 architecture ----------
shells = ""
for i,n in enumerate(["website","desktop","phone"]):
    x = 600 + i*300
    shells += (f'<div id="s5-sh{i}" class="panel" style="left:{x}px;top:320px;width:260px;height:120px;border-color:{VIOLET};display:flex;flex-direction:column;justify-content:center;padding-left:24px;gap:6px">'
               f'<div class="lbl" style="color:{VIOLET};font-weight:700">{n}</div>'
               f'<div class="mono" style="font-size:24px;color:#9FB0C8">showing: <span style="position:relative;display:inline-block"><span id="s5-v{i}a">old</span><span id="s5-v{i}b" style="position:absolute;left:0;top:0;color:#7AA2F7">new</span></span></div></div>')
scene("s5", 6.0, f"""
  {header("s5","04","Build it once, use it everywhere","One shared brain does the thinking. Every screen just displays it.")}
  {shells}
  <div id="s5-core" class="panel" style="left:560px;top:620px;width:940px;height:290px;border-color:#7AA2F7">
    <div class="mono" style="position:absolute;left:28px;top:22px;color:#7AA2F7;font-size:34px;font-family:Inter,Arial,sans-serif;font-weight:700">Shared brain</div>
    <div class="note" style="position:absolute;left:28px;top:226px">rules, data and decisions, written once</div>
    <div id="s5-state" class="panel" style="left:520px;top:90px;width:370px;height:110px;border-color:#7AA2F7;background:#0F1B2D;display:flex;align-items:center;padding-left:28px">
      <div class="mono" style="font-size:30px;color:#F4F1EA">knows: <span style="position:relative;display:inline-block"><span id="s5-sa">old</span><span id="s5-sb" style="position:absolute;left:0;top:0;color:#7AA2F7">new</span></span></div></div>
  </div>
  <div id="s5-hook" class="panel" style="left:80px;top:690px;width:300px;height:110px;display:flex;align-items:center;justify-content:center">
    <div class="lbl">New message</div></div>
  <div id="s5-l1" class="note" style="position:absolute;left:80px;top:830px;width:420px">Something happens</div>
  <svg id="s5-svg" style="position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible">
    <line id="s5-arr" x1="384" y1="745" x2="1066" y2="745" stroke="#9FB0C8" stroke-width="3" stroke-linecap="round" stroke-dasharray="682" stroke-dashoffset="682"/>
    <polygon id="s5-head" points="1078,745 1058,734 1058,756" fill="#9FB0C8"/>
    <g id="s5-obs" stroke="#9FB0C8" stroke-width="3" stroke-dasharray="10 5" fill="none">
      <path d="M1150 710 L730 444"/><path d="M1240 710 L1030 444"/><path d="M1330 710 L1330 444"/>
    </g>
  </svg>
  <div id="s5-ev" style="position:absolute;left:372px;top:733px;width:24px;height:24px;border-radius:50%;background:#7AA2F7"></div>
  <div id="s5-l2" class="note" style="position:absolute;left:1540px;top:520px;width:320px">Each screen shows what the brain knows.</div>
""", """
hdrIn('s5', 0.1);
riseIn('#s5-sh0,#s5-sh1,#s5-sh2', 0.6, 24, 0.1);
tl.fromTo('#s5-core', {opacity:0, y:30}, {opacity:1, y:0, duration:0.5, ease:'expo.out'}, 0.9);
tl.fromTo('#s5-hook', {opacity:0, x:-40}, {opacity:1, x:0, duration:0.45, ease:'expo.out'}, 1.2);
tl.fromTo('#s5-arr', {strokeDashoffset:682}, {strokeDashoffset:0, duration:0.5, ease:'power2.inOut'}, 1.6);
tl.fromTo('#s5-head', {opacity:0}, {opacity:1, duration:0.1}, 2.05);
blurIn('#s5-l1', 1.7);
tl.fromTo('#s5-ev', {opacity:0, x:0}, {opacity:1, x:0, duration:0.1}, 2.2);
tl.fromTo('#s5-ev', {x:0}, {x:700, duration:0.7, ease:'power2.inOut', immediateRender:false}, 2.3);
tl.fromTo('#s5-ev', {opacity:1}, {opacity:0, duration:0.12, immediateRender:false}, 3.0);
tl.fromTo('#s5-sa', {opacity:1}, {opacity:0, duration:0.12}, 3.0);
tl.fromTo('#s5-sb', {opacity:0}, {opacity:1, duration:0.15}, 3.05);
tl.fromTo('#s5-obs', {opacity:0}, {opacity:1, duration:0.3}, 3.3);
for (let i=0;i<3;i++) {
  tl.fromTo('#s5-v'+i+'a', {opacity:1}, {opacity:0, duration:0.12}, 3.6 + i*0.08);
  tl.fromTo('#s5-v'+i+'b', {opacity:0}, {opacity:1, duration:0.15}, 3.65 + i*0.08);
}
blurIn('#s5-l2', 3.7);
""")

# ---------- S6 test tiers ----------
tier = [("Full check","only before release","before release",1,[3.6]),
        ("Screen checks","when screens change","a few minutes",2,[2.2,4.0]),
        ("Bigger checks","when the brain changes","about a minute",3,[1.4+0.55*k for k in range(7)]),
        ("Quick checks","after every change","seconds",4,[1.1+0.17*k for k in range(25)])]
rows = ""; ticks_js = ""
for i,(n,trig,bud,tn,times) in enumerate(tier):
    y = 300 + i*150
    t4 = i==0
    rows += (f'<div id="s6-r{i}" class="agent" style="--lane:{GREEN};left:80px;top:{y}px;width:1760px;height:128px;gap:22px">'
             f'<div class="bar"></div>'
             f'<div style="width:500px"><div class="aname" style="font-size:32px">{n}</div><div class="note">{trig}</div></div>'
             f'<div class="lbl" style="color:#68D391;font-weight:700;width:300px">{bud}</div></div>')
    if t4:
        rows += f'<div id="s6-ci" class="panel" style="left:1100px;top:{y+24}px;width:700px;height:80px;border-color:#68D391;display:flex;align-items:center;justify-content:center;gap:18px"><div class="badge ok" style="position:relative">&#10003;</div><div class="lbl">Runs on separate machines</div></div>'
    else:
        for k,t in enumerate(times):
            x = 1060 + k*30
            rows += f'<div id="s6-k{i}_{k}" class="tick" style="left:{x}px;top:{y+34}px"></div>'
            ticks_js += f"tl.fromTo('#s6-k{i}_{k}', {{opacity:0, scaleY:0.2}}, {{opacity:1, scaleY:1, duration:0.12, ease:'power4.out'}}, {t:.2f});\n"
scene("s6", 6.0, f"""
  {header("s6","05","Check work constantly","Quick checks after every change. The full check only before release.")}
  {rows}
""", """
hdrIn('s6', 0.1);
['#s6-r3','#s6-r2','#s6-r1','#s6-r0'].forEach((s,i)=>{
  tl.fromTo(s, {opacity:0, y:30}, {opacity:1, y:0, duration:0.45, ease:'expo.out'}, 0.6 + i*0.12);
});
""" + ticks_js + """
tl.fromTo('#s6-ci', {opacity:0, scale:0.9}, {opacity:1, scale:1, duration:0.35, ease:'expo.out'}, 3.6);
""", css="    .tick { position:absolute; width:14px; height:60px; border-radius:4px; background:#68D391; }")

# ---------- S7 bug fix once ----------
def win(id_, x, y, w, h, label):
    return (f'<div id="{id_}" class="panel" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-color:{VIOLET}">'
            f'<div style="position:absolute;left:0;right:0;top:0;height:34px;border-bottom:2px solid #2A3D5A"></div>'
            f'<div style="position:absolute;left:16px;top:11px;width:12px;height:12px;border-radius:50%;background:{VIOLET}"></div>'
            f'<div style="position:absolute;left:36px;top:11px;width:12px;height:12px;border-radius:50%;background:#2A3D5A"></div>'
            f'<div data-layout-allow-overflow class="mono" style="position:absolute;left:0;right:0;bottom:-48px;text-align:center;color:{VIOLET};font-size:28px">{label}</div></div>')
steps = [("1","Bug shows up on the phone"),("2","Write a check that catches it"),("3","Fix it once. Every device works.")]
st = "".join(f'<div id="s7-st{i}" style="position:absolute;left:1500px;top:{330+i*110}px;width:360px;display:flex;gap:18px;align-items:flex-start"><div class="num">{a}</div><div class="lbl" style="font-size:28px;line-height:1.25">{b}</div></div>' for i,(a,b) in enumerate(steps))
scene("s7", 5.6, f"""
  {header("s7","06","Fix it once, fixed everywhere","A bug on the phone gets fixed in the shared brain.")}
  {win("s7-w0", 100, 320, 470, 250, "website")}
  {win("s7-w1", 620, 320, 470, 250, "desktop")}
  <div id="s7-w2" class="panel" style="left:1180px;top:300px;width:160px;height:290px;border-color:{VIOLET};border-radius:26px">
    <div style="position:absolute;left:55px;top:12px;width:46px;height:8px;border-radius:4px;background:#2A3D5A"></div>
    <div data-layout-allow-overflow class="mono" style="position:absolute;left:-40px;right:-40px;bottom:-56px;text-align:center;color:{VIOLET};font-size:28px">phone</div></div>
  <div id="s7-bug" class="badge bad" style="left:1236px;top:420px">&#10005;</div>
  <svg id="s7-svg" style="position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible">
    <g id="s7-up" stroke="#68D391" stroke-width="3" stroke-linecap="round" fill="none">
      <path d="M335 750 V630"/><path d="M855 750 V630"/><path d="M1260 750 V650"/></g>
  </svg>
  <div id="s7-core" class="panel" style="left:100px;top:750px;width:1240px;height:190px;border-color:#7AA2F7">
    <div class="mono" style="position:absolute;left:28px;top:20px;color:#7AA2F7;font-size:32px;font-family:Inter,Arial,sans-serif;font-weight:700">Shared brain</div>
    <div id="s7-test" class="panel" style="left:300px;top:52px;width:600px;height:84px;background:#0F1B2D;border-color:#F56565;display:flex;align-items:center;padding-left:26px">
      <div class="mono" style="font-size:28px;color:#F4F1EA">check: screen fits</div></div>
    <div id="s7-tb" class="badge bad" style="left:920px;top:70px">&#10005;</div>
    <div id="s7-tg" class="badge ok" style="left:920px;top:70px">&#10003;</div>
  </div>
  <div id="s7-ok0" class="badge ok" style="left:311px;top:422px">&#10003;</div>
  <div id="s7-ok1" class="badge ok" style="left:831px;top:422px">&#10003;</div>
  <div id="s7-ok2" class="badge ok" style="left:1236px;top:420px">&#10003;</div>
  {st}
""", """
hdrIn('s7', 0.1);
riseIn('#s7-w0,#s7-w1,#s7-w2', 0.5, 24, 0.08);
tl.fromTo('#s7-core', {opacity:0, y:30}, {opacity:1, y:0, duration:0.45, ease:'expo.out'}, 0.8);
popIn('#s7-bug', 1.2); blurIn('#s7-st0', 1.25);
tl.fromTo('#s7-test', {opacity:0, scale:0.9}, {opacity:1, scale:1, duration:0.3, ease:'expo.out'}, 1.9);
popIn('#s7-tb', 2.05); blurIn('#s7-st1', 2.0);
tl.fromTo('#s7-tb', {opacity:1}, {opacity:0, duration:0.1, immediateRender:false}, 3.0);
popIn('#s7-tg', 3.0);
tl.fromTo('#s7-test', {borderColor:'#F56565'}, {borderColor:'#68D391', duration:0.2}, 3.0);
tl.fromTo('#s7-up path', {strokeDasharray:130, strokeDashoffset:130}, {strokeDashoffset:0, duration:0.35, ease:'power2.out'}, 3.2);
tl.fromTo('#s7-bug', {opacity:1}, {opacity:0, duration:0.1, immediateRender:false}, 3.5);
popIn('#s7-ok0', 3.5); popIn('#s7-ok1', 3.58); popIn('#s7-ok2', 3.66);
blurIn('#s7-st2', 3.5);
""")

# ---------- S8 end ----------
bars = "".join(f'<div id="s8-lane{i}" class="lanebar" style="left:{120+i*232}px;background:{c}"></div>' for i,(n,c,r) in enumerate(LANES))
scene("s8", 3.9, f"""
  <div id="s8-tag" class="tag" style="position:absolute;left:120px;top:296px;font-size:28px">DOSSIER · OPEN TEMPLATE</div>
  <h1 id="s8-title" class="title" style="position:absolute;left:114px;top:340px;font-size:112px;margin:0;width:1700px">Engineering Agent Dossier</h1>
  {bars}
  <div id="s8-url" class="mono" style="position:absolute;left:120px;top:540px;font-size:44px;color:#4FD1C5">github.com/carter-hanford/engineering-agent-dossier</div>
  <div id="s8-note" class="note" style="position:absolute;left:120px;top:640px">Copy it into your repo. Point every agent at it.</div>
""", """
tl.fromTo('#s8-tag', {opacity:0}, {opacity:1, duration:0.2}, 0.1);
blurIn('#s8-title', 0.15);
tl.fromTo('.lanebar', {scaleX:0}, {scaleX:1, duration:0.4, ease:'expo.out', stagger:0.06, transformOrigin:'0% 50%'}, 0.4);
blurIn('#s8-url', 0.7);
blurIn('#s8-note', 1.1);
""", css="    .lanebar { position:absolute; top:490px; width:216px; height:10px; border-radius:5px; }")

# ---------- index ----------
t = 0; hosts = ""
for sid, dur in SCENES:
    hosts += (f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{t:g}" '
              f'data-duration="{dur:g}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080"></div>\n')
    t += dur
total = t
index = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <link rel="stylesheet" href="assets/dossier.css" />
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #0F1B2D; }}
      #root {{ width: 100%; height: 100%; font-family: Inter, Arial, sans-serif; }}
      #ground {{ position: absolute; inset: 0; background-color: #0F1B2D;
        background-image: linear-gradient(#1A2A42 1px, transparent 1px), linear-gradient(90deg, #1A2A42 1px, transparent 1px);
        background-size: 48px 48px; }}
      #footer {{ position: absolute; right: 80px; bottom: 40px; font-family: Inter, Arial, sans-serif; font-size: 20px; color: #5E7391; z-index: 10; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total:g}" data-width="1920" data-height="1080">
      <div id="ground" class="clip" data-start="0" data-duration="{total:g}" data-track-index="0" data-layout-ignore></div>
{hosts}      <div id="footer" class="clip" data-start="0" data-duration="{total:g}" data-track-index="2" data-layout-ignore>engineering-agent-dossier · github.com/carter-hanford</div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(f"{P}/index.html","w").write(index)
print("total", total)
