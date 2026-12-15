"""Draw the Tenth Legion team figure: a wide layout, and a stacked one for phones.
Colours come from the theme tokens (.team-svg in _sass/_figures.scss).
Usage: python3 tools/figures/make_tenth_legion_team.py -> _includes/figures/tenth_legion_team.svg"""
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "_includes/figures/tenth_legion_team.svg"
LABEL = "An order goes to the commander, which sends out three agents at once, judges each result, sends one back and reports"
# Brand glyphs from Simple Icons (CC0)
MARKS = {
    "discord": "M20.317 4.3698a19.7913 19.7913 0 00-4.8851-1.5152.0741.0741 0 00-.0785.0371c-.211.3753-.4447.8648-.6083 1.2495-1.8447-.2762-3.68-.2762-5.4868 0-.1636-.3933-.4058-.8742-.6177-1.2495a.077.077 0 00-.0785-.037 19.7363 19.7363 0 00-4.8852 1.515.0699.0699 0 00-.0321.0277C.5334 9.0458-.319 13.5799.0992 18.0578a.0824.0824 0 00.0312.0561c2.0528 1.5076 4.0413 2.4228 5.9929 3.0294a.0777.0777 0 00.0842-.0276c.4616-.6304.8731-1.2952 1.226-1.9942a.076.076 0 00-.0416-.1057c-.6528-.2476-1.2743-.5495-1.8722-.8923a.077.077 0 01-.0076-.1277c.1258-.0943.2517-.1923.3718-.2914a.0743.0743 0 01.0776-.0105c3.9278 1.7933 8.18 1.7933 12.0614 0a.0739.0739 0 01.0785.0095c.1202.099.246.1981.3728.2924a.077.077 0 01-.0066.1276 12.2986 12.2986 0 01-1.873.8914.0766.0766 0 00-.0407.1067c.3604.698.7719 1.3628 1.225 1.9932a.076.076 0 00.0842.0286c1.961-.6067 3.9495-1.5219 6.0023-3.0294a.077.077 0 00.0313-.0552c.5004-5.177-.8382-9.6739-3.5485-13.6604a.061.061 0 00-.0312-.0286zM8.02 15.3312c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9555-2.4189 2.157-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.9555 2.4189-2.1569 2.4189zm7.9748 0c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9554-2.4189 2.1569-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.946 2.4189-2.1568 2.4189Z",
    "telegram": "M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z",
}
# 24-unit line icons, round caps
ICONS = {
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
    "phone": '<rect x="6.5" y="2" width="11" height="20" rx="2.6"/><path d="M10.8 18.8h2.4"/>',
    "globe": '<circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4.2" ry="9.5"/><path d="M2.5 12h19"/>',
    "laptop": '<rect x="4" y="4.5" width="16" height="11" rx="1.8"/><path d="M1.5 19.5h21"/>',
    "mic": '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 11.5a7 7 0 0 0 14 0M12 18.5V22"/>',
    "mail": '<rect x="2.5" y="5" width="19" height="14" rx="2.2"/><path d="M3.5 7l8.500 6.200L20.500 7"/>',
    "chat": '<path d="M12 3.5c5.2 0 9.5 3.4 9.5 7.8s-4.300 7.800-9.500 7.800c-1.100 0-2.200-.2-3.200-.5L4 20.700l1.200-3.900'
            'c-1.700-1.400-2.700-3.300-2.700-5.500 0-4.400 4.300-7.800 9.500-7.800z"/>',
    "plug": '<path d="M9 2.5v5M15 2.5v5M6 7.500h12v3.500a6 6 0 0 1-12 0zM12 17v4.500"/>',
    "search": '<circle cx="10.5" cy="10.5" r="7"/><path d="M15.8 15.8L21.5 21.5"/>',
    "chart": '<path d="M3 21h18M6.5 17v-5M12 17V5M17.5 17V9"/>',
    "folder": '<path d="M2.5 7.5a2 2 0 0 1 2-2h4.700l2.300 2.500h8a2 2 0 0 1 2 2V17a2 2 0 0 1-2 2h-15a2 2 0 0 1-2-2z"/>',
    "list": '<rect x="4.5" y="4" width="15" height="17.5" rx="2.2"/><path d="M9 2.500h6v3H9zM8 11l1.200 1.200 2-2.200'
            'M14 11.200h2M8 16.200l1.200 1.200 2-2.200M14 16.400h2"/>',
}
BULL = "M50 26C69 26 83 22 91 7C93 3 98 5 97 10C93 32 85 42 74 45.500C73 61 68 73 64.500 86C62.500 93 57.500 96 50 96C42.500 96 37.500 93 35.500 86C32 73 27 61 26 45.500C15 42 7 32 3 10C2 5 7 3 9 7C17 22 31 26 50 26Z"
STAR = "M0 -23C0 -5.52 5.52 0 23 0C5.52 0 0 5.52 0 23C0 5.52 -5.52 0 -23 0C-5.52 0 0 -5.52 0 -23Z"
SURFACES = (("phone", "iPhone"), ("laptop", "Mac"), ("globe", "Web"), ("mic", "Voice"), ("discord", "Discord"), ("telegram", "Telegram"))
SOURCES = (("mail", "Mail"), ("chat", "Messages"), ("plug", "MCP"))
AGENTS = (("globe", "Website agent", "website", False), ("search", "Research agent", "research", True), ("chart", "Budget agent", "budget", False))


class Sheet:
    def __init__(self, w, h, cls):
        self.o = [f'<svg class="team-svg {cls}" viewBox="0 0 {w} {h}" role="img" aria-label="{LABEL}" xmlns="http://www.w3.org/2000/svg">']

    def rect(self, x, y, w, h, hot=False, r=12, cls="box"):
        self.o.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" class="{cls}{" hot" if hot else ""}"/>')

    def text(self, x, y, t, cls="", a="middle"):
        self.o.append(f'<text x="{x:g}" y="{y:g}" text-anchor="{a}" class="{cls}">{t}</text>')

    def icon(self, n, cx, cy, s, cls="", sw=1.7):
        g = f'transform="translate({cx - s / 2:g} {cy - s / 2:g}) scale({s / 24:g})"'
        if n in MARKS:
            self.o.append(f'<path {g} class="solid {cls}" d="{MARKS[n]}"/>')
        else:
            self.o.append(f'<g {g} class="line {cls}" stroke-width="{sw}">{ICONS[n]}</g>')

    def mark(self, cx, cy, s):
        k = s / 95
        self.o.append(f'<g transform="translate({cx - 50 * k:g} {cy - 50.5 * k:g}) scale({k:g})"><path class="solid" d="{BULL}"/>'
                      f'<path class="star" transform="translate(50 52.5) rotate(45)" d="{STAR}"/></g>')

    def arrow(self, p, hot=False, k=1.0):
        (px, py), (x, y) = p[-2:]
        dx, dy = (x > px) - (x < px), (y > py) - (y < py)
        bx, by, s = x - 10 * k * dx, y - 10 * k * dy, 5.5 * k
        line = " ".join(f"{a:g},{b:g}" for a, b in p[:-1] + [(bx, by)])
        c = " hot" if hot else ""
        self.o.append(f'<polyline points="{line}" class="wire{c}" stroke-width="{2 * k:g}"/>'
                      f'<polygon points="{x:g},{y:g} {bx - s * dy:g},{by - s * dx:g} {bx + s * dy:g},{by + s * dx:g}" class="tip{c}"/>')

    def check(self, x, y, k=1.0):
        self.o.append(f'<circle cx="{x}" cy="{y}" r="{16 * k:g}" class="solid"/><polyline class="tick" stroke-width="{2.6 * k:g}" '
                      f'points="{x - 7.5 * k:g},{y:g} {x - 2 * k:g},{y + 6 * k:g} {x + 8 * k:g},{y - 6 * k:g}"/>')

    def done(self):
        return "\n".join(self.o) + "\n</svg>\n"


def wide():
    s = Sheet(1128, 612, "team-wide")
    s.o.append('<g transform="translate(-34 -42)">')
    s.rect(36, 186, 184, 308)
    s.icon("user", 98, 222, 28)
    s.text(122, 231, "You", "title", "start")
    s.o.append('<path d="M56 254H200" class="rule"/>')
    for i, (n, t) in enumerate(SURFACES):
        x, y = 85 + 86 * (i % 2), 284 + 72 * (i // 2)
        s.icon(n, x, y, 28)
        s.text(x, y + 34, t, "tag")
    s.rect(272, 48, 220, 108)
    for i, (n, t) in enumerate(SOURCES):
        s.icon(n, 312 + 70 * i, 88, 28)
        s.text(312 + 70 * i, 124, t, "tag")
    s.arrow([(382, 156), (382, 240)])
    s.text(398, 204, "keeps watch", "", "start")
    s.rect(272, 240, 220, 200, True)
    s.mark(382, 298, 84)
    s.text(382, 378, "Tenth Legion", "title")
    s.text(382, 406, "the commander")
    s.arrow([(220, 324), (272, 324)])
    s.arrow([(272, 356), (220, 356)])
    s.text(682, 72, "Working at the same time", "title")
    s.text(682, 100, "each by its own folder’s rules")
    for y, (n, t, f, hot) in zip((132, 282, 432), AGENTS):
        s.rect(540, y, 284, 116, hot)
        s.rect(560, y + 31, 54, 54, hot, 12, "slot")
        s.icon(n, 587, y + 58, 30, "hot" if hot else "")
        s.text(632, y + 53, t, "agent", "start")
        s.icon("folder", 642, y + 77, 20, "soft", 2)
        s.text(659, y + 83, f"{f} folder", "", "start")
        mid = y + 58
        s.arrow([(492, 340), (540, 340)] if hot else [(492, 340), (516, 340), (516, mid), (540, mid)])
    s.icon("list", 1000, 64, 28)
    s.text(1022, 72, "Judged", "title", "start")
    s.text(1054, 100, "on a preset checklist")
    s.rect(948, 132, 212, 416)
    for y, fix in ((190, False), (340, True), (490, False)):
        cy = y - (28 if fix else 16)
        s.check(1054, cy)
        s.text(1054, cy + 46, "Passed", "title")
        if fix:
            s.text(1054, cy + 72, "after one fix", "hot")
        else:
            s.arrow([(824, y), (948, y)])
    s.arrow([(824, 324), (948, 324)])
    s.arrow([(948, 356), (824, 356)], True)
    s.text(886, 382, "sent back", "hot")
    s.arrow([(1054, 548), (1054, 602), (382, 602), (382, 440)])
    s.text(718, 638, "Judges every result, sends back what falls short", "title")
    s.o.append("</g>")
    return s.done()


def narrow():
    k = 0.75
    s = Sheet(360, 606, "team-narrow")
    s.rect(1, 1, 206, 156)
    s.icon("user", 84, 22, 18)
    s.text(98, 27, "You", "title", "start")
    for i, (n, t) in enumerate(SURFACES):
        x, y = 38 + 66 * (i % 3), 58 + 54 * (i // 3)
        s.icon(n, x, y, 22)
        s.text(x, y + 27, t, "tag")
    s.rect(221, 1, 138, 156)
    for i, (n, t) in enumerate(SOURCES):
        s.icon(n, 250, 33 + 46 * i, 22)
        s.text(272, 37.5 + 46 * i, t, "tag", "start")
    s.arrow([(130, 157), (130, 192)], k=k)
    s.arrow([(104, 192), (104, 157)], k=k)
    s.arrow([(256, 157), (256, 192)], k=k)
    s.rect(76, 192, 208, 84, True)
    s.mark(128, 234, 50)
    s.text(162, 230, "Tenth Legion", "title", "start")
    s.text(162, 249, "the commander", "", "start")
    s.text(129, 314, "Working at the same time", "title")
    s.text(129, 332, "each by its own folder’s rules")
    s.text(300, 314, "Judged", "title")
    s.text(300, 332, "on a checklist")
    s.rect(262, 346, 76, 212)
    for y, (n, t, f, hot) in zip((346, 420, 494), AGENTS):
        mid = y + 32
        s.rect(24, y, 210, 64, hot)
        s.rect(34, y + 14, 36, 36, hot, 9, "slot")
        s.icon(n, 52, mid, 21, "hot" if hot else "")
        s.text(80, y + 28, t, "title", "start")
        s.icon("folder", 87, y + 44, 14, "soft", 2)
        s.text(98, y + 48, f"{f} folder", "", "start")
        s.arrow([(76, 234), (8, 234), (8, mid), (24, mid)], k=k)
        if hot:
            s.arrow([(234, mid - 8), (262, mid - 8)], k=k)
            s.arrow([(262, mid + 8), (234, mid + 8)], True, k)
        else:
            s.arrow([(234, mid), (262, mid)], k=k)
        cy = mid - (17 if hot else 9)
        s.check(300, cy, 0.62)
        s.text(300, cy + 27, "Passed", "title")
        if hot:
            s.text(300, cy + 43, "after one fix", "tag hot")
    s.arrow([(338, 452), (352, 452), (352, 234), (284, 234)], k=k)
    s.text(180, 590, "Judges every result, sends back what falls short", "title")
    return s.done()


OUT.write_text(wide() + narrow(), encoding="utf-8")
print(OUT)
