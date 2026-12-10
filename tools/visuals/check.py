import sys, subprocess, os, re, html
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
JS = r"""
<script>
window.addEventListener('load',()=>{
const out=[];const svg=document.querySelector('svg');const W=+svg.getAttribute('width'),H=+svg.getAttribute('height');
const ts=[...svg.querySelectorAll('text')];const R=ts.map(t=>t.getBoundingClientRect());
ts.forEach((t,i)=>{const r=R[i];const s=t.textContent.slice(0,40);
 if(r.left<2||r.top<2||r.right>W-2||r.bottom>H-2)out.push('OUT_OF_CANVAS: '+s);
 const b=t.getAttribute('data-box');if(b){const [x,y,w,h]=b.split(' ').map(Number);
  const tol=3; if(r.left<x+tol||r.right>x+w-tol||r.top<y+1||r.bottom>y+h-1)out.push('OVERFLOW '+[Math.round(r.left-x),Math.round(x+w-r.right),Math.round(r.top-y),Math.round(y+h-r.bottom)].join(',')+': '+s);}
});
for(let i=0;i<ts.length;i++)for(let j=i+1;j<ts.length;j++){const a=R[i],b=R[j];
 const ix=Math.min(a.right,b.right)-Math.max(a.left,b.left), iy=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);
 if(ix>1&&iy>3)out.push('OVERLAP: "'+ts[i].textContent.slice(0,30)+'" x "'+ts[j].textContent.slice(0,30)+'"');}
const p=document.createElement('pre');p.id='out';p.textContent='%%'+'BEGIN'+out.join('\n')+'%%'+'END';document.body.appendChild(p);});
</script>"""
for fn in sys.argv[1:]:
    svg = open(fn).read()
    w = re.search(r'width="(\d+)"', svg).group(1); h = re.search(r'height="(\d+)"', svg).group(1)
    tmp = fn + ".check.html"
    open(tmp, "w").write('<html><body style="margin:0">' + svg + JS + "</body></html>")
    r = subprocess.run([CH, "--headless=new", "--disable-gpu", f"--window-size={w},{h}", "--virtual-time-budget=3000",
                        "--dump-dom", "file://" + os.path.abspath(tmp)], capture_output=True, text=True)
    m = re.search(r"%%BEGIN(.*?)%%END", r.stdout, re.S)
    res = html.unescape(m.group(1)).strip() if m else "NO RESULT"
    print(f"== {os.path.basename(fn)}: {'OK' if not res else ''}")
    if res: print(res)
    os.remove(tmp)
