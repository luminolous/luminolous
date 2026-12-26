"""Draw the two activity panels in the README from the public contribution calendar.

usage: python3 scripts/activity.py <github-user> <output-dir>
Standard library only. Fonts and the wolf live in pixel-assets.json as plain paths.
"""
import datetime as dt
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = json.load(open(os.path.join(HERE, "pixel-assets.json"), encoding="utf-8"))

NAVY, DEEP, GRID = "#00105B", "#000836", "#13247F"
SHADE, INDIGO, LAVENDER, CREAM = "#43449A", "#6061B6", "#C9B5E0", "#FCF9EC"
SOFT = "#9B9CE4"
LEVELS = ["#0D1E74", "#3A3C9C", "#6F70C6", LAVENDER, CREAM]
W = 1200


def fetch(user):
    """Return [(date, count, level)] for the last year, oldest first."""
    req = urllib.request.Request(
        f"https://github.com/users/{user}/contributions",
        headers={"User-Agent": f"{user}-profile-readme"},
    )
    return parse(urllib.request.urlopen(req, timeout=30).read().decode("utf-8"))


def parse(page):
    cells = {}
    for tag in re.findall(r"<td[^>]*data-date=[^>]*>", page):
        attr = dict(re.findall(r'([\w-]+)="([^"]*)"', tag))
        cells[attr["id"]] = (dt.date.fromisoformat(attr["data-date"]), int(attr["data-level"]))
    days = []
    for cell_id, text in re.findall(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>([^<]*)<', page):
        if cell_id in cells:
            count = re.match(r"\s*([\d,]+)", text)
            date, level = cells[cell_id]
            days.append((date, int(count.group(1).replace(",", "")) if count else 0, level))
    if len(days) < 300:
        raise SystemExit(f"only {len(days)} days parsed, GitHub's markup probably changed")
    return sorted(days)


class Panel:
    """A navy card with notched pixel corners."""

    def __init__(self, height, title, css=""):
        self.h, self.title, self.css = height, title, css
        self.defs, self.body = {}, []
        steps = [(15, 0), (5, 5), (5, 10)]
        d = "".join(f"M{x} {y}h{W - 2 * x}v5h-{W - 2 * x}z" for x, y in steps)
        d += "".join(f"M{x} {height - 5 - y}h{W - 2 * x}v5h-{W - 2 * x}z" for x, y in steps)
        self.add(f'<path fill="{NAVY}" d="{d}M0 15h{W}v{height - 30}h-{W}z"/>')

    def add(self, markup):
        self.body.append(markup)

    def rect(self, x, y, w, h, fill, extra=""):
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" {extra}/>')

    def text(self, s, x, y, size, fill, anchor="start"):
        k = size / 1000
        width = sum(ASSETS["glyphs"][c][0] for c in s) * k
        x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
        out, pen = [], 0
        for c in s:
            advance, path = ASSETS["glyphs"][c]
            if path:
                self.defs[f"g{ord(c)}"] = path
                out.append(f'<use href="#g{ord(c)}" x="{pen}"/>')
            pen += advance
        self.add(f'<g fill="{fill}" shape-rendering="geometricPrecision" transform="translate({x:.1f} {y:g}) scale({k:g})">{"".join(out)}</g>')
        return width

    def save(self, path):
        defs = "".join(f'<path id="{k}" d="{d}"/>' for k, d in self.defs.items())
        with open(path, "w", encoding="utf-8") as f:
            f.write(
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{self.h}" viewBox="0 0 {W} {self.h}" '
                f'role="img" shape-rendering="crispEdges"><title>{self.title}</title>'
                f"<style>{self.css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
                f'<defs>{defs}<pattern id="dither" width="10" height="10" patternUnits="userSpaceOnUse">'
                f'<path fill="{INDIGO}" d="M0 0h5v5h-5zM5 5h5v5h-5z"/></pattern></defs>'
                + "".join(self.body) + "</svg>"
            )


def label(date):
    return f"{date:%b} {date.day}".lower()


def nice_step(top):
    for step in (1, 2, 5, 10, 20, 25, 50, 100, 200, 500, 1000):
        if top <= step * 5:
            return step
    return top // 5 + 1


def draw_month(days, path):
    """The last 31 days as a stepped pixel skyline."""
    days = days[-31:]
    total, peak = sum(d[1] for d in days), max(days, key=lambda d: d[1])
    left, right, top, base = 85, W - 45, 95, 330
    p = Panel(
        395, f"{total} contributions in the last 31 days",
        "@keyframes bl{50%{opacity:.25}}.bl{animation:bl 1.6s steps(2) infinite}",
    )
    p.text(f"{total} contributions", left - 40, 52, 26, CREAM)
    p.text(f"{label(days[0][0])} - {label(days[-1][0])}", right, 52, 20, SOFT, "end")

    step = nice_step(max(peak[1], 1))
    ticks = -(-max(peak[1], 1) // step)
    unit = (base - top) / (ticks * step)
    for i in range(ticks + 1):
        y = round((base - i * step * unit) / 5) * 5
        for x in range(left, right, 20):
            p.rect(x, y, 5, 5, GRID)
        p.text(str(i * step), left - 14, y + 9, 18, SOFT, "end")

    slot = (right - left) / len(days)
    for i, (date, count, _) in enumerate(days):
        x0 = round((left + i * slot) / 5) * 5
        x1 = round((left + (i + 1) * slot) / 5) * 5
        width = x1 - x0 - 5
        height = max(round(count * unit / 5) * 5, 5) if count else 0
        if height:
            top_color = CREAM if date == peak[0] else LAVENDER
            body = max(height - 5, 0)
            mid = min(body, 5 * round(body * 0.45 / 5))
            if body:
                p.rect(x0, base - body, width, mid, INDIGO)
                p.rect(x0, base - body + mid, width, body - mid, SHADE)
                p.rect(x0, base - body + mid, width, min(10, body - mid), "url(#dither)")
            p.rect(x0, base - height, width, 5, top_color)
        else:
            p.rect(x0, base - 5, width, 5, GRID)
        if date == peak[0] and count:
            cx = x0 + width / 2
            p.text(str(count), cx, base - height - 14, 22, CREAM, "middle")
            p.rect(cx - 27, base - height - 26, 5, 5, LAVENDER, 'class="bl"')
            p.rect(cx + 22, base - height - 26, 5, 5, LAVENDER, 'class="bl"')
        if (len(days) - 1 - i) % 5 == 0:
            p.text(str(date.day), x0 + width / 2, base + 32, 18, SOFT, "middle")
    p.rect(left, base, right - left, 5, INDIGO)
    p.save(path)


def longest_streak(days):
    best = run = 0
    for _, count, _ in days:
        run = run + 1 if count else 0
        best = max(best, run)
    return best


def draw_year(days, path):
    """The year grid. A small moon crosses above it and lights each week as it passes."""
    cell, pitch, lap = 17, 21, 26
    first = days[0][0]
    start = first - dt.timedelta(days=(first.weekday() + 1) % 7)
    weeks = (days[-1][0] - start).days // 7 + 1
    left, top = round((W - weeks * pitch + pitch - cell) / 2), 92
    total, peak = sum(d[1] for d in days), max(days, key=lambda d: d[1])
    span = weeks * pitch
    p = Panel(
        400, f"{total:,} contributions in the last year",
        f"@keyframes go{{from{{transform:translateX(0)}}to{{transform:translateX({span}px)}}}}.moon{{animation:go {lap}s steps({weeks}) infinite}}"
        f"@keyframes lit{{0%{{opacity:.75}}2%{{opacity:.35}}5%,100%{{opacity:0}}}}.lit{{opacity:0;animation:lit {lap}s steps(1) infinite}}"
        "@keyframes wag{50%{opacity:0}}@keyframes wag2{50%{opacity:1}}.fa{animation:wag .84s steps(1) infinite}"
        ".fb{opacity:0;animation:wag2 .84s steps(1) infinite}"
        "@keyframes blink{0%,92%{opacity:0}93%,97%{opacity:1}98%{opacity:0}}.fc{opacity:0;animation:blink 5s steps(1) infinite}"
        f".O{{fill:{DEEP}}}.D{{fill:#43449A}}.W{{fill:{CREAM}}}.L{{fill:{LAVENDER}}}.I{{fill:{INDIGO}}}",
    )
    columns, month, last_x = {}, None, -99
    for date, count, level in days:
        col, row = divmod((date - start).days, 7)
        x, y = left + col * pitch, top + row * pitch
        columns.setdefault(col, []).append((x, y, level))
        if date.month != month and row == 0:
            if month is not None or date.day <= 14:
                if x - last_x > 50:
                    p.text(f"{date:%b}".lower(), x, top - 14, 18, SOFT)
                    last_x = x
            month = date.month
    paths = {}
    for col, cells in columns.items():
        for x, y, level in cells:
            paths.setdefault(level, []).append(f"M{x} {y}h{cell}v{cell}h-{cell}z")
    for level, d in sorted(paths.items()):
        p.add(f'<path fill="{LEVELS[level]}" d="{"".join(d)}"/>')
    for col, cells in columns.items():
        d = "".join(f"M{x} {y}h{cell}v{cell}h-{cell}z" for x, y, level in cells if level)
        if d:
            p.add(f'<path class="lit" style="animation-delay:{col * lap / weeks - lap:.2f}s" fill="#FFFFFF" d="{d}"/>')

    # moon on its track
    p.add(f'<g class="moon"><g transform="translate({left - 2} 24)"><path fill="{CREAM}" '
          'd="M6 0h9v3h-9zM3 3h15v3h-15zM0 6h21v9h-21zM3 15h15v3h-15zM6 18h9v3h-9z"/>'
          f'<path fill="{LAVENDER}" d="M12 6h3v3h-3zM6 9h3v3h-3zM15 12h6v3h-6zM12 15h6v3h-6zM9 18h6v3h-6z"/></g></g>')

    # ground and wolf
    ground = 375
    p.add(f'<path fill="{DEEP}" d="M0 {ground}h{W}v10h-5v5h-5v5h-5v5h-{W - 30}v-5h-5v-5h-5v-5h-5z"/>')
    frame = lambda n: "".join(f'<path class="{c}" d="{d}"/>' for c, d in ASSETS["wolf"][n])
    p.add(f'<g transform="translate({W - left - 57 * 2 - 6} {ground - 58 * 2 + 4}) scale(2)"><g class="fa">{frame("a")}</g>'
          f'<g class="fb">{frame("wag")}</g><g class="fc">{frame("blink")}</g></g>')

    # numbers
    p.text(f"{total:,} contributions in the last year", left, 296, 26, CREAM)
    p.text(f"longest streak {longest_streak(days)} days  ·  best day {peak[1]} on {label(peak[0])}", left, 332, 18, SOFT)
    x = W - left - 57 * 2 - 40
    p.text("more", x, 332, 18, SOFT, "end")
    x -= 58
    for color in reversed(LEVELS):
        x -= pitch
        p.rect(x, 317, cell, cell, color)
    p.text("less", x - 10, 332, 18, SOFT, "end")
    p.save(path)


if __name__ == "__main__":
    user, out = sys.argv[1], sys.argv[2]
    data = fetch(user) if len(sys.argv) < 4 else parse(open(sys.argv[3], encoding="utf-8").read())
    os.makedirs(out, exist_ok=True)
    draw_month(data, os.path.join(out, "activity.svg"))
    draw_year(data, os.path.join(out, "commits.svg"))
    print(f"{sum(d[1] for d in data)} contributions, {data[0][0]} to {data[-1][0]}")
