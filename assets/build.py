"""Draws the profile README visuals. Run: python assets/build.py"""
from pathlib import Path
OUT = Path(__file__).parent
BG, LINE, TXT, MUTED, FAIL = "#12233f", "#ffcb2e", "#ffffff", "#b9c6dc", "#ff8a75"
FONT = "'Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"

def svg(name, h, title, body, css=""):
    (OUT / name).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {h}" role="img" aria-label="{title}">
<style>text{{font-family:{FONT};fill:{TXT}}}.m{{fill:{MUTED}}}.l{{fill:none;stroke:{LINE};stroke-width:8;stroke-linecap:round;stroke-linejoin:round}}.f{{fill:none;stroke:{FAIL};stroke-width:5;stroke-dasharray:3 11;stroke-linecap:round}}.s{{fill:{BG};stroke:{TXT};stroke-width:5}}
{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect width="840" height="{h}" rx="14" fill="{BG}"/>
{body}
</svg>
''', encoding="utf-8")

def t(x, y, s, size=20, w=400, cls="", a="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" class="{cls}" text-anchor="{a}">{s}</text>'

def stop(x, y, r=13):
    return f'<circle class="s" cx="{x}" cy="{y}" r="{r}"/>'

def train(path, secs):
    css = f'.t{{offset-path:path("{path}");offset-rotate:auto;animation:go {secs}s cubic-bezier(.45,0,.55,1) infinite}}@keyframes go{{0%{{offset-distance:0%}}88%,100%{{offset-distance:100%}}}}\n'
    return css, f'<g class="t"><rect x="-17" y="-8" width="34" height="16" rx="6" fill="{TXT}" stroke="{BG}" stroke-width="3"/></g>'

# banner
p = "M44 188H620Q650 188 664 168L700 116Q714 96 744 96H796"
css, tr = train(p, 7)
svg("banner.svg", 236, "Shivam Saini, DevOps and Cloud Engineer", "\n".join([
    t(40, 86, "Shivam Saini", 60, 700), t(42, 130, "DevOps &amp; Cloud Engineer", 27, 400, "m"),
    f'<path class="l" d="{p}"/>', stop(44, 188), stop(332, 188), stop(620, 188), stop(796, 96), tr,
    t(32, 222, "Commit", 18), t(332, 222, "Test", 18, a="middle"), t(620, 222, "Release", 18, a="middle"),
    t(808, 132, "Production", 18, a="end")]), css)

# pipeline
p = "M100 116H716Q770 116 770 170V224Q770 278 716 278H100"
css, tr = train(p, 11)
top = [(100, "Test", "pytest, Postgres, tsc"), (300, "Build", "and smoke test"), (500, "Scan", "Trivy report"), (700, "Publish", "digest, OIDC")]
bot = [(700, "Preprod", "install and check"), (400, "Promote", "same digest, locked"), (100, "Production", "back up, install, check")]
b = [t(40, 48, "How a release reaches production", 26, 700), f'<path class="l" d="{p}"/>',
     f'<path class="f" d="M386 382H130Q100 382 100 356V346"/>', f'<path d="M90 352L100 338L110 352Z" fill="{FAIL}"/>']
for i, (x, n, d) in enumerate(top):
    a, xx = ("start", 40) if i == 0 else ("middle", x)
    b += [stop(x, 116), t(xx, 162, n, 23, 700, a=a), t(xx, 187, d, 17, 400, "m", a)]
for x, n, d in bot:
    a, xx = ("start", 40) if x == 100 else ("middle", x)
    b += [stop(x, 278), t(xx, 324, n, 23, 700, a=a) if x != 100 else t(124, 324, n, 23, 700), t(xx if x != 100 else 124, 349, d, 17, 400, "m", a)]
b += [f'<circle cx="400" cy="382" r="11" fill="{BG}" stroke="{FAIL}" stroke-width="5"/>',
      t(424, 388, "If a check fails, the previous release goes back", 18), tr]
svg("pipeline.svg", 416, "Release pipeline", "\n".join(b), css)

# cards
def card(name, title, lines, art, css=""):
    svg(name, 164, title, "\n".join([art, t(262, 54, title, 27, 700)] + [t(262, 90 + 27 * i, s, 19, 400, "m") for i, s in enumerate(lines)]), css)

card("card-release.svg", "Build once, promote the same image",
     ["The image that passed preprod is the one production", "gets. Nothing is rebuilt on the way, and the installer", "restores the previous release if a check fails."],
     f'<path class="l" d="M44 82H206"/>' + "".join(f'<rect x="{x}" y="60" width="44" height="44" rx="8" fill="{BG}" stroke="{TXT}" stroke-width="5"/><path d="M{x+13} 82l7 8 12-15" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' for x in (30, 103, 176)))
card("card-vm.svg", "A server that can be thrown away",
     ["App data lives in managed PostgreSQL and Blob Storage.", "In a destroy drill, containers were back in 14 seconds.", "Rebuilding the whole VM takes under 30 minutes."],
     f'<path class="l" d="M100 82H140M140 82Q152 82 152 70V52H176M140 82Q152 82 152 94V112H176"/><rect class="v" x="30" y="50" width="70" height="64" rx="8" fill="{BG}" stroke="{FAIL}" stroke-width="5" stroke-dasharray="9 8"/>'
     + "".join(f'<path d="M176 {y-14}v28c0 11 46 11 46 0v-28" fill="{BG}" stroke="{TXT}" stroke-width="5"/><ellipse cx="199" cy="{y-14}" rx="23" ry="8" fill="{BG}" stroke="{TXT}" stroke-width="5"/>' for y in (50, 116)),
     ".v{animation:gone 6s ease-in-out infinite}@keyframes gone{0%,55%,85%,100%{opacity:1}65%,75%{opacity:.12}}\n")
card("card-cost.svg", "Azure spend, read in 30 seconds",
     ["A daily email compares yesterday with the usual day and", "flags any resource whose cost jumps. It signs in with a", "managed identity, so there is no password to store."],
     "".join(f'<rect x="{30+i*29}" y="{132-h}" width="18" height="{h}" rx="4" fill="{FAIL if i==5 else LINE}"/>' for i, h in enumerate((36, 42, 34, 40, 37, 98, 39))))
