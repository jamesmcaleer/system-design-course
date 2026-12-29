"""Draw the README banner from the roadmap and lesson records.

python3 course/banner/banner.py            refresh, keep the current palette
python3 course/banner/banner.py cobalt     switch palette
"""
import math
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).with_name("banner.svg")
ESTIMATED_HOURS = 131  # the sum of the estimates in the roadmap
SHORT = {
    "What system design is": "Intro", "Anatomy of a system": "Anatomy", "The server": "Server",
    "The database": "Database", "Scaling the stateless tier": "Scaling", "Scaling the data": "Data",
    "Correctness and async": "Async", "Surviving production": "Production",
}

# units: one color per unit. off: unfinished lessons (None = a faint version of the unit's color).
PALETTES = {
    "midnight": dict(bg="#17151f", card="#262233", text="#ffffff", sub="#cfcadd", muted="#aaa4bd", line="#b9a8ff", off=None,
        units=["#ff6b6b", "#ff9f43", "#feca57", "#a8e05f", "#1dd1a1", "#48dbfb", "#54a0ff", "#a06bff", "#ff6bc1"]),
    "sunset": dict(bg="#0b3d3a", card="#145350", text="#ffffff", sub="#d3ebe5", muted="#a5d0c8", line="#8fe3d2", off="#1d5b57",
        units=["#fff1a8", "#ffdf6b", "#ffc145", "#ffa24c", "#ff8560", "#ff6f7d", "#f7659f", "#d977d0", "#b08be8"]),
    "cobalt": dict(bg="#1f3fd6", card="#1832b0", text="#ffffff", sub="#dfe6ff", muted="#c3cffc", line="#ffffff", off="#3a58e6",
        units=["#ffe14d", "#ff9ecf", "#7df0c8", "#ffb36b", "#c7b8ff", "#8fe3ff", "#ffd1dc", "#d8ff7a", "#ff8a75"]),
    "terminal": dict(bg="#050a07", card="#0d1a12", text="#d9ffe6", sub="#8fe0ab", muted="#6fbf8c", line="#35ff8a", off="#12291b",
        units=["#0b8a43", "#0fae55", "#14c463", "#1fdb72", "#35ff8a", "#5cffa0", "#84ffb7", "#aaffcd", "#d2ffe4"]),
    "marigold": dict(bg="#ffc220", card="#ffd666", text="#1f1700", sub="#4a3600", muted="#5c4300", line="#7a5600", off="#e6a800",
        units=["#c81d3a", "#1d4ed8", "#0f6e66", "#9d174d", "#5b21b6", "#a63a0a", "#166534", "#075985", "#1f2937"]),
    "swiss": dict(bg="#ecece8", card="#dcdcd6", text="#111111", sub="#3d3d3a", muted="#595955", line="#111111", off="#cdcdc6",
        units=["#e10600"] * 9),
    "raspberry": dict(bg="#b8124f", card="#960c3e", text="#ffffff", sub="#ffe1ea", muted="#ffd0df", line="#ffc4d6", off="#d13a70",
        units=["#ffe45c", "#ffffff", "#6ff0df", "#ffb14a", "#c5f56b", "#a9d8ff", "#ffc2e8", "#ffd9a0", "#d6c4ff"]),
}

# Faint background diagram: (kind, x, y, width, height), then the lines between them.
SHAPES = [("box", -46, -18, 118, 58), ("store", 330, -34, 74, 70), ("box", 985, 26, 104, 54), ("store", 1150, 20, 78, 72),
          ("queue", -60, 392, 150, 46), ("box", 190, 384, 112, 60), ("store", 400, 382, 76, 80), ("box", 575, 388, 120, 60),
          ("clock", 790, 378, 62, 62), ("queue", 930, 392, 150, 44), ("box", 1140, 376, 110, 60)]
LINES = ["M72 10H330", "M404 6H1037V26", "M1089 53H1150", "M1189 92V376", "M90 415H190", "M302 415H400", "M476 415H575",
         "M695 409H790", "M852 409H930", "M1080 409H1140"]
MOVING = [1, 3, 4, 6, 8]  # lines with a dot travelling along them


def read_roadmap(text):
    """Return [(unit label, unit title, [(lesson number, title, type, status)])]."""
    units = []
    for line in text.splitlines():
        if line.startswith("## "):
            head = re.match(r"## (?:Unit (\d+): (.+)|(Capstone))", line)
            units.append((head[1] or "C", head[2] or head[3], []) if head else None)
        lesson = re.match(r"(\d+)\. \*\*(.+?)\*\* · (.+?) · (todo|partial|done)\s*$", line)
        if lesson and units and units[-1]:
            units[-1][2].append(lesson.groups())
    return [u for u in units if u and u[2]]


def read_hours():
    total = 0
    for record in ROOT.glob("units/[0-9][0-9]-*/lessons/*.md"):
        hours = re.search(r"^hours:\s*([\d.]+)", record.read_text(), re.M)
        total += float(hours[1]) if hours else 0
    return total


def draw(name, units, hours):
    p = PALETTES[name]
    lessons = [(u[0], *l) for u in units for l in u[2]]
    done = sum(l[4] == "done" for l in lessons)
    labs = [l for l in lessons if l[3] == "grading"]
    passed = sum(l[4] == "done" for l in labs)
    pct = f"{100 * done // len(lessons)}%"
    current = next((l for l in lessons if l[4] != "done"), None)
    now = "Course complete"
    if current:
        title = "Lab prep" if current[3] == "lab prep" else current[2]
        now = f"{current[0]}.{current[1]}  {title}"
    now_size = max(16, min(24, int(360 / (0.54 * len(now)))))

    def text(x, y, s, size, color, weight=400, anchor="start"):
        return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" '
                f'text-anchor="{anchor}">{escape(str(s))}</text>')

    def unit_color(i):
        return p["units"][i % len(p["units"])]

    label = f"SD101, Intro to System Design. {pct} complete. Current lesson: {now}"
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 430" data-palette="{name}" role="img" '
           f'aria-label="{escape(label)}" font-family="-apple-system,\'Segoe UI\',Helvetica,Arial,sans-serif">',
           '<clipPath id="edge"><rect width="1200" height="430" rx="18"/></clipPath>',
           f'<g clip-path="url(#edge)"><rect width="1200" height="430" fill="{p["bg"]}"/>',
           f'<g fill="none" stroke="{p["line"]}" stroke-opacity=".18" stroke-width="2.5">']
    for kind, x, y, w, h in SHAPES:
        if kind == "box":
            svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7"/>'
                       f'<path d="M{x + 14} {y + h // 2 - 6}h{w // 2}M{x + 14} {y + h // 2 + 8}h{w * 3 // 10}"/>')
        elif kind == "store":
            svg.append(f'<path d="M{x} {y + 9}v{h - 18}a{w / 2} 9 0 0 0 {w} 0v-{h - 18}M{x} {y + h // 2}a{w / 2} 9 0 0 0 {w} 0"/>'
                       f'<ellipse cx="{x + w / 2}" cy="{y + 9}" rx="{w / 2}" ry="9"/>')
        elif kind == "queue":
            bars = "".join(f"M{x + w * n // 5} {y}v{h}" for n in range(1, 5))
            svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/><path d="{bars}"/>')
        else:
            svg.append(f'<circle cx="{x + w / 2}" cy="{y + h / 2}" r="{w / 2}"/><path d="M{x + w // 2} {y + 14}v17l12 8"/>')
    svg += [f'<path d="{d}"/>' for d in LINES] + ["</g>"]
    for n, i in enumerate(MOVING):
        svg.append(f'<circle r="5" fill="{p["line"]}" fill-opacity=".38"><animateMotion dur="{3 + n * 0.7:.1f}s" '
                   f'begin="-{n}s" repeatCount="indefinite" path="{LINES[i]}"/></circle>')
    svg.append("</g>")

    # Ring
    around, start, gap = 2 * math.pi * 128, 0, 7
    for i, (_, _, unit_lessons) in enumerate(units):
        length = around * len(unit_lessons) / len(lessons)
        finished = sum(l[3] == "done" for l in unit_lessons) / len(unit_lessons)
        arcs = [(1, p["off"] or unit_color(i), 1 if p["off"] else 0.2), (finished, unit_color(i), 1)]
        for share, color, opacity in arcs:
            if share:
                svg.append(f'<circle cx="195" cy="215" r="128" fill="none" stroke="{color}" stroke-opacity="{opacity}" '
                           f'stroke-width="30" stroke-dasharray="{(length - gap) * share:.1f} {around:.1f}" '
                           f'stroke-dashoffset="{-start:.1f}" transform="rotate(-90 195 215)"/>')
        start += length
    svg += [text(195, 229, pct, 62, p["text"], 700, "middle"),
            text(195, 261, f"{done} of {len(lessons)} lessons", 19, p["muted"], anchor="middle"),
            text(400, 102, "SD101", 74, p["text"], 800), text(642, 102, "Intro to System Design", 30, p["sub"])]

    # Cards
    for x, w, title, value, size in [(400, 400, "Current lesson", now, now_size),
                                     (816, 158, "Hours", f"{hours:g} / {ESTIMATED_HOURS}", 24),
                                     (990, 160, "Labs passed", f"{passed} / {len(labs)}", 24)]:
        svg += [f'<rect x="{x}" y="135" width="{w}" height="92" rx="12" fill="{p["card"]}"/>',
                text(x + 20, 167, title, 18, p["muted"]), text(x + 20, 203, value, size, p["text"], 600)]

    # One bar per unit, one segment per lesson. The bars share the width of the cards above.
    pitch = 762 / len(units)
    bar = pitch - 12
    for i, (number, title, unit_lessons) in enumerate(units):
        x, w = round(400 + i * pitch, 1), (bar - 2 * (len(unit_lessons) - 1)) / len(unit_lessons)
        here = bool(current) and current[0] == number
        for k, lesson in enumerate(unit_lessons):
            is_done, is_now = lesson[3] == "done", here and current[1] == lesson[0]
            color = unit_color(i) if is_done or is_now or not p["off"] else p["off"]
            opacity = 1 if is_done or is_now or p["off"] else 0.2
            blink = ('<animate attributeName="fill-opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/>'
                     if is_now else "")
            svg.append(f'<rect x="{x + k * (w + 2):.1f}" y="275" width="{w:.1f}" height="54" rx="2" fill="{color}" '
                       f'fill-opacity="{opacity}">{blink}</rect>')
        reached = here or all(l[3] == "done" for l in unit_lessons)
        svg.append(text(x, 358, SHORT.get(title, title), 15, p["text"] if reached else p["muted"], 600 if here else 400))
    return "\n".join(svg + ["</svg>"]) + "\n"


def main():
    saved = re.search(r'data-palette="(\w+)"', OUT.read_text()) if OUT.exists() else None
    name = sys.argv[1] if len(sys.argv) > 1 else saved[1] if saved else "midnight"
    if name not in PALETTES:
        sys.exit(f"No palette called {name!r}. Choose from: {', '.join(PALETTES)}")
    OUT.write_text(draw(name, read_roadmap((ROOT / "course/roadmap.md").read_text()), read_hours()))
    print(f"Drew {OUT.relative_to(ROOT)} with {name}")


if __name__ == "__main__":
    main()
