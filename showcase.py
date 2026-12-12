"""Draw the 24-hour example from Sentinel v0.1.0, using the same scale for both series."""
from pathlib import Path

# python sentinel.py --demo --top 24 --json, sorted by UTC hour
ATTEMPTS = (54, 49, 45, 53, 50, 63, 65, 76, 72, 74, 86, 92,
            88, 94, 88, 91, 82, 77, 79, 66, 64, 62, 56, 55)
SOURCES = (22, 20, 20, 23, 22, 23, 23, 23, 22, 23, 23, 24,
           24, 21, 24, 63, 24, 24, 24, 22, 22, 22, 22, 23)
PAPER, INK, MUTED, ACCENT = "#151618", "#f0efec", "#b4b6bb", "#ff693c"


def showcase(mobile):
    width, height = (390, 212) if mobile else (900, 242)
    left, right = (42, 364) if mobile else (60, 865)
    top, bottom = 54, height - 38
    size = 13 if mobile else 16
    spacing = (right - left) / 23

    def x(i):
        return left + i * spacing

    def y(value):
        return bottom - value * (bottom - top) / 100

    items = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<title>Hourly login activity in the synthetic Sentinel demo</title>',
        '<desc>Between 13:00 and 15:00 UTC, login attempts fell from 94 to 91 while distinct sources rose from 21 to 63.</desc>',
        f'<rect width="{width}" height="{height}" fill="{PAPER}"/>',
        f'<g font-family="Arial, Helvetica, sans-serif" font-size="{size}" fill="{MUTED}">',
    ]
    add = items.append
    for tick in (0, 50, 100):
        add(f'<path d="M{left} {y(tick)}H{right}" stroke="#37383a"/>')
        add(f'<text x="{left-10}" y="{y(tick)+5}" text-anchor="end">{tick}</text>')
    for hour in (0, 6, 12, 18, 23):
        add(f'<text x="{x(hour)}" y="{bottom+23}" text-anchor="middle">{hour:02}:00</text>')
    add(f'<text x="{right}" y="29" text-anchor="end">UTC</text>')
    for offset, title, series, color in [
        (0, "Login attempts", ATTEMPTS, INK),
        (134 if mobile else 180, "Distinct sources", SOURCES, ACCENT),
    ]:
        pos = left + offset
        add(f'<path d="M{pos} 24h18" stroke="{color}" stroke-width="3"/>')
        add(f'<text x="{pos+26}" y="29" fill="{INK}">{title}</text>')
        points = " ".join(f"{x(i):g},{y(count):.2f}" for i, count in enumerate(series))
        add(f'<polyline points="{points}" stroke="{color}" fill="none" stroke-width="2.3" stroke-linejoin="round"/>')
    for hour, anchor, direction in [(13, "end", -1), (15, "start", 1)]:
        count = SOURCES[hour]
        add(f'<circle cx="{x(hour)}" cy="{y(count)}" r="4.5" stroke="{PAPER}" stroke-width="1.5" fill="{ACCENT}"/>')
        add(f'<text x="{x(hour)+direction*9}" y="{y(count)-10 if hour == 13 else y(count)+5}" text-anchor="{anchor}" font-weight="bold" fill="{ACCENT}">{count}</text>')
    return "\n".join(items + ["</g></svg>", ""])


if __name__ == "__main__":
    assets = Path(__file__).with_name("assets")
    for small, name in [(True, "sentinel-small.svg"), (False, "sentinel.svg")]:
        (assets / name).write_text(showcase(small), encoding="utf-8", newline="\n")
