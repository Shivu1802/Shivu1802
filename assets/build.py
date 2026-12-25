"""Draws the profile README visuals. Run: python assets/build.py"""
from pathlib import Path
OUT = Path(__file__).parent
BG, BAR, LINE, TXT, MUTED, FAIL = "#0c1628", "#17263f", "#ffcb2e", "#ffffff", "#a9b9d3", "#ff8a75"
FONT = "Consolas,'SF Mono',Menlo,'DejaVu Sans Mono',monospace"

def t(x, y, s, size=17, w=400, cls="", a="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" class="{cls}" text-anchor="{a}">{s}</text>'

def window(name, h, title, body, css=""):
    dots = "".join(f'<circle cx="{26+i*20}" cy="20" r="6" fill="{c}"/>' for i, c in enumerate((FAIL, LINE, MUTED)))
    (OUT / name).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {h}" role="img" aria-label="{title}">
<style>text{{font-family:{FONT};fill:{TXT};white-space:pre}}.m{{fill:{MUTED}}}.y{{fill:{LINE}}}.r{{fill:{FAIL}}}.l{{fill:none;stroke:{LINE};stroke-width:7;stroke-linecap:round;stroke-linejoin:round}}.f{{fill:none;stroke:{FAIL};stroke-width:5;stroke-dasharray:3 11;stroke-linecap:round}}.s{{fill:{BG};stroke:{TXT};stroke-width:5}}
{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect x="1" y="1" width="838" height="{h-2}" rx="12" fill="{BG}" stroke="#2c4166" stroke-width="2"/>
<path d="M2 40V13A11 11 0 0 1 13 2H827A11 11 0 0 1 838 13V40Z" fill="{BAR}"/>{dots}
{t(420, 26, title, 16, 400, "m", "middle")}
{body}
</svg>
''', encoding="utf-8")

# ---------- header: whoami, a release log, and the destroy drill ----------
GLYPH = {"S": "01111 10000 10000 01110 00001 00001 11110", "H": "10001 10001 10001 11111 10001 10001 10001",
         "I": "111 010 010 010 010 010 111", "V": "10001 10001 10001 10001 10001 01010 00100",
         "A": "01110 10001 10001 11111 10001 10001 10001", "M": "10001 11011 10101 10101 10001 10001 10001"}
px, col, cells = 12, 0, []
for ch in "SHIVAM":
    rows = GLYPH[ch].split()
    for c in range(len(rows[0])):
        cells += [f'<rect x="{36+(col+c)*px}" y="{100+r*px}" width="{px-1.5}" height="{px-1.5}" rx="1.5" class="p" style="animation-delay:{(col+c)*.09:.2f}s"/>'
                  for r, row in enumerate(rows) if row[c] == "1"]
    col += len(rows[0]) + 1

CYCLE = 16
css = f".p{{fill:{LINE};animation:shine 5s ease-in-out infinite}}@keyframes shine{{0%,16%,100%{{fill:{LINE}}}8%{{fill:#fff6d6}}}}\n"
css += f".c{{fill:{LINE};animation:blink 1.1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}\n"
log = ["tests passed", "images built and smoke-tested", "Trivy report saved", "pushed by digest, signed in with OIDC",
       "preprod healthy", "same digest promoted, tag locked", "production healthy"]
body = [t(36, 78, '<tspan class="y">shivam@altiusoft</tspan>:~$ whoami', 18)] + cells
body += [t(36, 216, "DevOps &amp; Cloud Engineer", 23, 700),
         t(36, 260, '<tspan class="y">shivam@altiusoft</tspan>:~$ release --to production', 18)]
for i, s in enumerate(log):
    on = 6 + i * 7
    css += f".g{i}{{animation:g{i} {CYCLE}s steps(1) infinite}}@keyframes g{i}{{0%{{opacity:0}}{on}%,96%{{opacity:1}}}}\n"
    body.append(f'<g class="g{i}">' + t(36, 290 + i * 25, f'[ <tspan class="y">ok</tspan> ] <tspan class="m">{s}</tspan>', 17) + "</g>")
body.append('<rect class="c" x="36" y="452" width="11" height="19"/>')
body.append(f'<rect x="556" y="64" width="248" height="390" rx="10" fill="{BAR}"/>' + t(680, 96, "destroy drill", 19, 700, a="middle"))
for i in range(6):
    x, y = 582 + i % 2 * 102, 122 + i // 2 * 88
    off, back = 40 + i * 1.5, 56 + i * 5
    css += f".b{i}{{animation:b{i} {CYCLE}s ease-out infinite;transform-box:fill-box;transform-origin:center}}@keyframes b{i}{{0%,{off}%,{back+4}%,100%{{opacity:1;transform:none}}{off+3}%,{back}%{{opacity:0;transform:scale(.6)}}}}\n"
    body.append(f'<rect x="{x+3}" y="{y+3}" width="88" height="66" rx="6" fill="none" stroke="{FAIL}" stroke-width="2.5" stroke-dasharray="6 7"/>'
                f'<g class="b{i}"><rect x="{x}" y="{y}" width="94" height="72" rx="8" fill="{LINE}"/>'
                + "".join(f'<rect x="{x+14+k*18}" y="{y+16}" width="8" height="40" rx="2" fill="{BG}" opacity=".8"/>' for k in range(4)) + "</g>")
body += [t(680, 410, "containers back in", 17, 400, "m", "middle"), t(680, 437, "14 seconds", 22, 700, "y", "middle")]
window("terminal.svg", 490, "shivam: production", "\n".join(body), css)

# ---------- pipeline ----------
p = "M100 116H716Q770 116 770 170V224Q770 278 716 278H100"
css = f'.t{{offset-path:path("{p}");offset-rotate:auto;animation:go 11s cubic-bezier(.45,0,.55,1) infinite}}@keyframes go{{0%{{offset-distance:0%}}88%,100%{{offset-distance:100%}}}}\n'
stop = lambda x, y: f'<circle class="s" cx="{x}" cy="{y}" r="13"/>'
b = [f'<path class="l" d="{p}"/>', '<path class="f" d="M386 388H130Q100 388 100 362V346"/>', f'<path d="M90 350L100 336L110 350Z" fill="{FAIL}"/>']
for i, (x, n, d) in enumerate([(100, "test", "unit + database"), (300, "build", "+ smoke test"), (500, "scan", "Trivy report"), (700, "publish", "digest, OIDC")]):
    a, xx = ("start", 40) if i == 0 else ("middle", x)
    b += [stop(x, 116), t(xx, 162, n, 22, 700, a=a), t(xx, 187, d, 16, 400, "m", a)]
for x, n, d in [(700, "preprod", "install, check"), (400, "promote", "same digest"), (100, "production", "backup, then check")]:
    a, xx = ("start", 124) if x == 100 else ("middle", x)
    b += [stop(x, 278), t(xx, 324, n, 22, 700, a=a), t(xx, 349, d, 16, 400, "m", a)]
b += [f'<circle cx="400" cy="388" r="11" fill="{BG}" stroke="{FAIL}" stroke-width="5"/>', t(424, 394, "check fails? previous release returns", 17),
      f'<g class="t"><rect x="-17" y="-8" width="34" height="16" rx="6" fill="{TXT}" stroke="{BG}" stroke-width="3"/></g>']
window("release.svg", 412, "release pipeline", f'<g transform="translate(0 -14)">{"".join(b)}</g>', css)

# ---------- cards ----------
def card(name, file, title, lines, art, css=""):
    window(name, 196, file, "\n".join([f'<g transform="translate(0 34)">{art}</g>', t(262, 82, title, 22, 700)]
           + [t(262, 114 + 26 * i, s, 17, 400, "m") for i, s in enumerate(lines)]), css)

card("promote.svg", "promote.log", "Build once, promote the same image",
     ["Production gets the image that passed preprod.", "Nothing is rebuilt on the way. If a check fails,", "the previous release is restored."],
     '<path class="l" d="M44 82H206"/>' + "".join(f'<rect x="{x}" y="60" width="44" height="44" rx="8" fill="{BG}" stroke="{TXT}" stroke-width="5"/><path d="M{x+13} 82l7 8 12-15" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' for x in (30, 103, 176)))
card("drill.svg", "destroy-drill.log", "A server that can be thrown away",
     ["App data lives in PostgreSQL and Blob Storage.", "Containers were back in 14 seconds in a drill.", "A full VM rebuild takes under 30 minutes."],
     f'<path class="l" d="M100 82H140M140 82Q152 82 152 70V52H176M140 82Q152 82 152 94V112H176"/><rect class="v" x="30" y="50" width="70" height="64" rx="8" fill="{BG}" stroke="{FAIL}" stroke-width="5" stroke-dasharray="9 8"/>'
     + "".join(f'<path d="M176 {y-14}v28c0 11 46 11 46 0v-28" fill="{BG}" stroke="{TXT}" stroke-width="5"/><ellipse cx="199" cy="{y-14}" rx="23" ry="8" fill="{BG}" stroke="{TXT}" stroke-width="5"/>' for y in (50, 116)),
     ".v{animation:gone 6s ease-in-out infinite}@keyframes gone{0%,55%,85%,100%{opacity:1}65%,75%{opacity:.12}}\n")
card("cost.svg", "daily-cost.mail", "Azure spend, read in 30 seconds",
     ["A daily email compares yesterday with the usual", "day and flags cost jumps. It signs in with a", "managed identity, so no password is stored."],
     "".join(f'<rect x="{30+i*29}" y="{132-h}" width="18" height="{h}" rx="4" fill="{FAIL if i==5 else LINE}"/>' for i, h in enumerate((36, 42, 34, 40, 37, 98, 39))))
