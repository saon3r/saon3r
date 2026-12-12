"""Build the two GitHub profile views of the Sentinel v0.1.0 demo."""

from pathlib import Path

# Hourly volumes from python sentinel.py --demo --top 24 --json, sorted by hour.
EVENTS = (54, 49, 45, 53, 50, 63, 65, 76, 72, 74, 86, 92,
          88, 94, 88, 91, 82, 77, 79, 66, 64, 62, 56, 55)
HIGHLIGHTS = {3: "#42e8ff", 15: "#ffb76c"}


def plot(x, y, width):
    bars = []
    step = width / len(EVENTS)
    for hour, volume in enumerate(EVENTS):
        color = HIGHLIGHTS.get(hour, "#4a94ff")
        fill = color if hour in HIGHLIGHTS else "url(#blue)"
        left = hour * step
        bars.append(f'''<g transform="translate({left:.2f} 0)">
<rect class="bar" style="animation-delay:{hour * 38}ms" x="1" y="{-volume}" width="{step-3:.2f}" height="{volume}" fill="{fill}"/>
<rect x="1" y="{-volume}" width="{step-3:.2f}" height="2" fill="{color}"/>
</g>''')
    return f'''<g transform="translate({x} {y})">
<text class="label" y="-127">LOGINS BY HOUR</text>
<text class="label" x="{width}" y="-127" text-anchor="end">DEMO / UTC</text>
<path d="M0 -100h{width} M0 -50h{width} M0 0h{width}" stroke="#20416a" stroke-dasharray="3 4"/>
{"".join(bars)}
<rect y="-100" width="{width}" height="100" fill="url(#rows)"/>
<rect class="scan" x="-4" y="-108" width="2" height="114" fill="white" opacity="0" style="--width:{width}px"/>
<g font-size="15" font-weight="600">
<rect y="20" width="9" height="9" fill="{HIGHLIGHTS[3]}"/>
<text x="17" y="30">03:00<tspan fill="{HIGHLIGHTS[3]}">   43.4% failed</tspan></text>
<rect x="{width-142}" y="20" width="9" height="9" fill="{HIGHLIGHTS[15]}"/>
<text x="{width-125}" y="30">15:00<tspan fill="{HIGHLIGHTS[15]}">   63 sources</tspan></text>
</g></g>'''


def showcase(mobile):
    width, height = (384, 354) if mobile else (900, 242)
    x, y = (24, 22) if mobile else (34, 36)
    graph = plot(24, 300, 336) if mobile else plot(466, 173, 400)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<title>Sentinel | Offline anomaly detection for login logs</title>
<desc>Event counts in a synthetic day. At 03:00 UTC, 43.4% of logins failed. At 15:00, logins came from 63 distinct sources.</desc>
<defs>
<linearGradient id="sky" x2="1" y2="0.35">
  <stop stop-color="#031125"/><stop offset="1" stop-color="#071e42"/>
</linearGradient>
<linearGradient id="blue" x2="0" y2="1">
  <stop stop-color="#357eff"/><stop offset="1" stop-color="#0d3a89"/>
</linearGradient>
<pattern id="rows" width="8" height="6" patternUnits="userSpaceOnUse">
  <rect y="0" width="8" height="1" fill="#051932" opacity=".8"/>
</pattern>
<style>
text {{font-family:Arial,Helvetica,sans-serif}}
svg {{fill:#edf6ff}}
.label {{font: bold 13px Consolas,monospace;letter-spacing:1.55px;fill:#96caff}}
@media (prefers-reduced-motion:no-preference) {{
  .bar {{animation:load .55s ease-out backwards}}
  .scan {{animation:scan 1.45s ease-in-out 1s 2}}
  @keyframes load {{from {{opacity:.65}} 50% {{opacity:1}}}}
  @keyframes scan {{0% {{opacity:0}} 15%,85% {{opacity:.6}} 100% {{opacity:0;transform:translateX(var(--width))}}}}
}}
</style>
</defs>
<rect width="{width}" height="{height}" rx="10" fill="url(#sky)"/>
<g transform="translate({x} {y})">
<g transform="translate(0 2)" fill="#54e9ff"><path d="M0 0h5v5H0zM8 0h5v5H8zM0 8h5v5H0zM8 8h5v5H8z"/></g>
<text class="label" x="24" y="14">FEATURED PROJECT</text>
<text y="{62 if mobile else 81}" font-size="{40 if mobile else 51}" font-weight="700" letter-spacing="-2">Sentinel</text>
<path d="M0 17 17 0M2 0H17V15" fill="none" stroke="#52dbff" stroke-width="3" transform="translate({166 if mobile else 206} {37 if mobile else 51})"/>
<text y="{93 if mobile else 120}" font-size="{17 if mobile else 20}" fill="#cee3ff">Find unusual hours in login logs</text>
<text y="{116 if mobile else 146}" font-size="{17 if mobile else 20}" fill="#cee3ff">and see what changed.</text>
</g>
{graph}
</svg>
'''


if __name__ == "__main__":
    assets = Path(__file__).with_name("assets")
    for small, name in [(True, "sentinel-small.svg"), (False, "sentinel.svg")]:
        (assets / name).write_text(showcase(small), encoding="utf-8", newline="\n")
