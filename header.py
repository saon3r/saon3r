"""Build the profile's animated contour field. No external fonts or scripts."""
from math import sin, cos, pi
from pathlib import Path


def curve(i):
    # Project a bundle of tilted loops, changing the tilt along its length.
    phase = i / 76
    tilt = -1.05 + phase * 3.4
    x = 711 + phase * 214
    y = 124 + 42 * sin(phase * 2 * pi + 0.6)
    radius = 102 + 27 * cos(phase * 2 * pi)
    points = []
    for step in range(72):
        t = 2 * pi * step / 72
        u = radius * (cos(t) + .17 * sin(2 * t + phase * 5))
        v = radius * .57 * sin(t)
        points.append(f"{x+u*cos(tilt)-v*sin(tilt):.1f},{y+u*sin(tilt)+v*cos(tilt):.1f}")
    return " ".join(points)


def render():
    lines = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="264" viewBox="0 0 1080 264">
<title>saon3r / AI and cybersecurity</title>
<defs>
  <linearGradient id="line" gradientUnits="userSpaceOnUse" x1="620" x2="1010" y1="0" y2="160">
    <stop stop-color="#2152cc"/><stop offset=".45" stop-color="#95deff"/>
    <stop offset=".74" stop-color="#378aff"/><stop offset="1" stop-color="#2349bc"/>
  </linearGradient>
  <radialGradient id="glow"><stop stop-color="#103678"/><stop offset="1" stop-color="#080c13"/></radialGradient>
  <clipPath id="frame"><rect width="1080" height="264" rx="18"/></clipPath>
  <style>
    @media (prefers-reduced-motion:no-preference) {
      .wave {animation: rise 2.8s cubic-bezier(.15,.7,.25,1) both}
      @keyframes rise {from {transform:translate(28px,6px);opacity:.2}to {transform:translate(0,0);opacity:1}}
    }
  </style>
</defs>
<g clip-path="url(#frame)">
<rect width="1080" height="264" fill="#080c13"/>
<ellipse cx="820" cy="145" rx="354" ry="260" fill="url(#glow)"/>
<g fill="none" stroke="url(#line)" stroke-width="1.25" stroke-linejoin="round">''']
    for i in range(77):
        lines.append(f'<polygon class="wave" style="animation-delay:{i*9}ms" points="{curve(i)}"/>')
    lines.append('''</g>
<text x="54" y="146" font-family="Arial, Helvetica, sans-serif" font-weight="700" font-size="108" letter-spacing="-6" fill="#f3f7ff">saon3r</text>
<text x="62" y="198" font-family="Consolas, DejaVu Sans Mono, monospace" font-size="23" letter-spacing="2.8" fill="#8bbcff">AI / CYBERSECURITY</text>
</g></svg>''')
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    Path(__file__).with_name("assets").joinpath("header.svg").write_text(render(), encoding="utf-8", newline="\n")
