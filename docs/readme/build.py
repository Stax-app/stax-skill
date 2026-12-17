#!/usr/bin/env python3
"""Draws the README's animated scenes from tests.json (real test_rules responses).

    python3 docs/readme/build.py FONT_DIR STAX_MARK_SVG

FONT_DIR holds PlusJakartaSans_{600SemiBold,800ExtraBold}.ttf (OFL). Needs fontTools.
Every scene comes out twice: *-day.svg for GitHub's light theme, *-night.svg for dark.
The resting state of each scene is its last frame, so it still reads with motion turned off.
"""
import base64, io, json, pathlib, random, re, sys
from html import escape
from fontTools import subset
from fontTools.ttLib import TTFont

HERE = pathlib.Path(__file__).parent
FONTS, MARK = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]).read_text()
T = json.loads((HERE / "tests.json").read_text())["tests"]
MARK_D = re.search(r'<path d="([^"]+)"', MARK).group(1)
SPX = [p["benchmark"] for p in T["rising"]["line"]]
money = lambda v: f"${v:,.0f}"

DAY = dict(sky=("#6FBDF6", "#E9F6FF"), far="#B5D4F2", mid="#93BDE6", snow="#FFFFFF", h1="#A9DB92", h2="#7CC576", h3="#57AE60",
           tree="#2F8A50", tree2="#3FA062", ink="#0B1B3B", ink2="#33486B", card="#FFFFFF", edge="#D5E3F0", cink="#0B1B3B", cink2="#56657E",
           cloud="#FFFFFF", sun="#FFD65C", tile="#EEF5FC", line="#0B1B3B", good="#0B6A43", bad="#B8392D", path="#F4E3BC")
NIGHT = dict(sky=("#0A1233", "#27407C"), far="#2C437F", mid="#233869", snow="#C9D8F6", h1="#24566B", h2="#1B4658", h3="#143745",
             tree="#0E2B37", tree2="#123543", ink="#FFFFFF", ink2="#C6D4F2", card="#101B38", edge="#2F4474", cink="#FFFFFF", cink2="#AEBEDF",
             cloud="#3A5490", sun="#F6EFD2", tile="#1A2850", line="#FFFFFF", good="#5FD39A", bad="#FF9488", path="#5D6D84")
COL = {"rising": ("#FFB42E", "#E08E00"), "great": ("#3E86FF", "#1F63E0"), "cheap": ("#22B57F", "#0F8A55"), "growers": ("#F2698C", "#CF4069"),
       "great_stop": ("#8C6BFF", "#6A45E6"), "market": ("#B9C6DA", "#8C9DB8")}


class Scene:
    def __init__(self, name, w, h, loop, label):
        self.name, self.w, self.h, self.loop, self.label = name, w, h, loop, label
        self.css, self.n, self.chars = [], 0, {600: set(), 800: set()}

    def anim(self, frames, ease="linear"):
        """frames: [(seconds, 'css')] -> a style attribute that plays them on this scene's loop"""
        self.n += 1
        body = "".join(f"{max(0, min(100, t / self.loop * 100)):.2f}%{{{c}}}" for t, c in frames)
        self.css.append(f"@keyframes k{self.n}{{{body}}}")
        return f'style="animation:k{self.n} {self.loop}s {ease} infinite"'

    def show(self, a, b=None, fade=.35, rise=10):
        """visible from a to b seconds (b=None: until just before the loop restarts)"""
        b = b or self.loop - .5
        off = f"opacity:0;transform:translateY({rise}px)"
        return self.anim([(0, off), (a, off), (a + fade, "opacity:1;transform:none"), (b, "opacity:1;transform:none"), (b + .3, "opacity:0;transform:none"), (self.loop, "opacity:0;transform:none")], "ease-out")

    def text(self, x, y, s, size, weight=600, fill="", anchor="start", extra=""):
        self.chars[weight] |= set(s)
        track = -size * .022 if size >= 24 else 0
        return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" class="w{weight}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{track:.2f}" {extra}>{escape(s)}</text>'

    def font(self):
        out = ""
        for w, f in ((600, "600SemiBold"), (800, "800ExtraBold")):
            if not self.chars[w]: continue
            o = subset.Options(); o.flavor = "woff"; o.layout_features = ["kern"]
            ft = TTFont(FONTS / f"PlusJakartaSans_{f}.ttf"); sb = subset.Subsetter(o); sb.populate(text="".join(self.chars[w])); sb.subset(ft)
            ft.flavor = "woff"; buf = io.BytesIO(); ft.save(buf)
            out += f"@font-face{{font-family:J{w};src:url(data:font/woff;base64,{base64.b64encode(buf.getvalue()).decode()})}}.w{w}{{font-family:J{w},-apple-system,'Segoe UI',sans-serif;font-weight:{w}}}"
        return out

    def save(self, theme, c, body):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" aria-label="{escape(self.label)}">'
               f'<style>{self.font()}{"".join(self.css)}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
               f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["sky"][0]}"/><stop offset="1" stop-color="{c["sky"][1]}"/></linearGradient>'
               f'<linearGradient id="mk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#00D6FF"/><stop offset=".48" stop-color="#21ADFF"/><stop offset="1" stop-color="#8045FF"/></linearGradient>'
               f'<clipPath id="frame"><rect width="{self.w}" height="{self.h}" rx="22"/></clipPath></defs><g clip-path="url(#frame)">{body}</g></svg>')
        (HERE / f"{self.name}-{theme}.svg").write_text(svg)


# ---- the world ------------------------------------------------------------
def tree(x, y, s, c):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-3" y="-12" width="6" height="14" fill="#8A6242"/><path d="M0-66 L17-34 H9 L23-10 H-23 L-9-34 H-17Z" fill="{c["tree"]}"/><path d="M0-66 L17-34 H9 L23-10 H0Z" fill="{c["tree2"]}"/></g>'

def cloud(s, x, y, k, c, drift):
    a = s.anim([(0, "transform:translateX(0)"), (s.loop / 2, f"transform:translateX({drift}px)"), (s.loop, "transform:translateX(0)")], "ease-in-out")
    return f'<g {a}><g transform="translate({x},{y}) scale({k})" fill="{c["cloud"]}" opacity=".85"><circle cx="30" cy="20" r="20"/><circle cx="58" cy="12" r="27"/><circle cx="90" cy="20" r="21"/><rect x="10" y="18" width="101" height="23" rx="11.5"/></g></g>'

def world(s, c, theme, ground, seed=1, sun=(1120, 62), mountains=True, trees=True):
    r, w, h = random.Random(seed), s.w, s.h
    o = f'<rect width="{w}" height="{h}" fill="url(#sky)"/>'
    if theme == "night":
        o += "".join(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, ground * .7):.0f}" r="{r.choice([1, 1.4, 2])}" fill="#fff" opacity="{r.uniform(.35, .9):.2f}"/>' for _ in range(46))
    o += f'<circle cx="{sun[0]}" cy="{sun[1]}" r="34" fill="{c["sun"]}"/><circle cx="{sun[0]}" cy="{sun[1]}" r="48" fill="{c["sun"]}" opacity=".22"/>'
    if theme == "night": o += f'<circle cx="{sun[0] + 13}" cy="{sun[1] - 8}" r="28" fill="{c["sky"][0]}"/>'
    o += cloud(s, 650, 30, .8, c, 26) + cloud(s, 930, 22, .6, c, -22)
    if mountains:
        b = ground + 6
        for x, hh, ww, col in ((150, 62, 260, "mid"), (430, 84, 280, "mid"), (760, 200, 280, "far"), (1080, 245, 320, "far"), (930, 140, 260, "mid")):
            o += f'<path d="M{x - ww} {b} L{x} {b - hh} L{x + ww} {b}Z" fill="{c[col]}"/>'
            if col == "far": o += f'<path d="M{x} {b - hh} l{ww * .17:.0f} {hh * .17:.0f} l-{ww * .07:.0f} -{hh * .02:.0f} l-{ww * .06:.0f} {hh * .06:.0f} l-{ww * .05:.0f} -{hh * .05:.0f} l-{ww * .07:.0f} {hh * .05:.0f} l-{ww * .09:.0f} -{hh * .04:.0f}Z" fill="{c["snow"]}" opacity=".9"/>'
    o += f'<path d="M0 {ground - 22} C{w * .2} {ground - 70} {w * .36} {ground + 10} {w * .56} {ground - 22} S{w * .86} {ground - 66} {w} {ground - 26} V{h} H0Z" fill="{c["h1"]}"/>'
    if trees:
        for x, k in ((26, .8), (64, 1.05), (w - 66, .95), (w - 26, 1.2)): o += tree(x, ground + 4, k, c)
    return o + f'<rect y="{ground}" width="{w}" height="{h - ground}" fill="{c["h2"]}"/><rect y="{ground}" width="{w}" height="7" fill="{c["h3"]}" opacity=".55"/>'

def mark(x, y, size):
    return f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{size * .235:.1f}" fill="#fff"/><svg x="{x + size * .12:.1f}" y="{y + size * .12:.1f}" width="{size * .76:.1f}" height="{size * .76:.1f}" viewBox="155 1268 28 28"><path d="{MARK_D}" fill="url(#mk)"/></svg>'

def card(x, y, w, h, c, r=18):
    return f'<rect x="{x}" y="{y + 4}" width="{w}" height="{h}" rx="{r}" fill="#0B1B3B" opacity=".10"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c["card"]}" stroke="{c["edge"]}" stroke-width="1.5"/>'

def coins(col, n, w=78, t=15):
    """a column of coins hanging down from y=0"""
    a, b = COL[col]
    o = "".join(f'<rect x="{-w / 2 + (2 if i % 3 == 1 else -1 if i % 3 == 2 else 0)}" y="{i * t}" width="{w}" height="{t + 5}" rx="7" fill="{b}"/><rect x="{-w / 2 + (2 if i % 3 == 1 else -1 if i % 3 == 2 else 0)}" y="{i * t}" width="{w}" height="{t - 3}" rx="6" fill="{a}"/>' for i in reversed(range(n)))
    return o + f'<ellipse cx="0" cy="3" rx="{w / 2}" ry="8" fill="{a}"/><ellipse cx="0" cy="3" rx="{w / 2 - 9}" ry="4.6" fill="none" stroke="{b}" stroke-width="2"/>'

def face(y=24):
    e = "".join(f'<circle cx="{x}" cy="{y}" r="8.5" fill="#fff"/><circle cx="{x + 1.5}" cy="{y + 1}" r="4.3" fill="#0B1B3B"/><circle cx="{x + 3}" cy="{y - 1}" r="1.4" fill="#fff"/>' for x in (-13, 13))
    m = f'<path d="M-9 {y + 14} Q0 {y + 25} 9 {y + 14}" fill="none" stroke="#0B1B3B" stroke-width="3" stroke-linecap="round"/>'
    return e + m

def feet(x, y, col):
    return "".join(f'<ellipse cx="{x + d}" cy="{y + 3}" rx="14" ry="6.5" fill="{COL[col][1]}"/>' for d in (-18, 18))

def flag(x, y, k=1):
    return f'<g transform="translate({x},{y}) scale({k})"><rect x="-2" y="-52" width="4" height="54" rx="2" fill="#6B7C99"/><path d="M2-52 C14-60 24-44 40-51 V-27 C24-20 14-36 2-28Z" fill="#1F63E0"/></g>'

def spark(vals, x, y, w, h, lo, hi):
    return "M" + " L".join(f"{x + i / (len(vals) - 1) * w:.1f} {y + h - (v - lo) / (hi - lo) * h:.1f}" for i, v in enumerate(vals))


# ---- 1. two ideas and the market, as growing stacks of money ---------------
def grow(s, x, G, k, v0, v1, K, t0, t1, c, size=27, label=money):
    """a coin stack that grows from v0 to v1 while coins drop onto it, its value counting up on top"""
    y0, y1, steps = G - v0 * K, G - v1 * K, 16
    at = lambda i: t0 + (t1 - t0) * i / steps
    mv = s.anim([(0, f"transform:translate({x}px,{y0:.1f}px)"), (t0, f"transform:translate({x}px,{y0:.1f}px)"), (t1, f"transform:translate({x}px,{y1:.1f}px)"), (s.loop - .5, f"transform:translate({x}px,{y1:.1f}px)"), (s.loop, f"transform:translate({x}px,{y0:.1f}px)")])
    o = feet(x, G, k)
    n = max(2, round((v1 - v0) * K / 13))
    for i in range(n):  # falling coins land on the stack as it rises
        t = t0 + (t1 - t0) * i / n; land = y0 + (y1 - y0) * i / n
        fr = [(0, f"opacity:0;transform:translateY({land - 190:.0f}px)"), (max(0, t - .45), f"opacity:0;transform:translateY({land - 190:.0f}px)"), (max(.01, t - .35), f"opacity:1;transform:translateY({land - 150:.0f}px)"), (t + .02, f"opacity:1;transform:translateY({land:.0f}px)"), (t + .06, f"opacity:0;transform:translateY({land:.0f}px)"), (s.loop, f"opacity:0;transform:translateY({land:.0f}px)")]
        o += f'<g opacity="0" {s.anim(fr, "ease-in")}><rect x="{x - 39 + (i * 7) % 11 - 5}" y="-6" width="78" height="15" rx="7" fill="{COL[k][1]}"/><rect x="{x - 39 + (i * 7) % 11 - 5}" y="-6" width="78" height="11" rx="5.5" fill="{COL[k][0]}"/></g>'
    s.n += 1; cid = f"g{s.n}"
    o += f'<clipPath id="{cid}"><rect x="{x - 90}" y="-40" width="180" height="{G + 40}"/></clipPath><g clip-path="url(#{cid})"><g transform="translate({x},{y1:.1f})" {mv}>{coins(k, int((v1 * K) // 15) + 2)}{face()}'
    for i in range(steps + 1):
        last = i == steps
        fr = [(0, f"opacity:{int(i == 0)}")] + ([(at(i), "opacity:1")] if i else []) + ([] if last else [(at(i + 1), "opacity:0")]) + [(s.loop, f"opacity:{int(last)}")]
        o += s.text(0, -17, label(v0 + (v1 - v0) * i / steps), size, 800, c["ink"], "middle", f'opacity="{int(last)}" ' + s.anim(fr, "step-end"))
    return o + "</g></g>", y1


def hero(theme, c):
    best, mid, spx = T["rising"]["result"], T["great_rising"]["result"], T["rising"]["benchmark"]
    s = Scene("hero", 1200, 520, 12, f"Got a stock idea? See what it would have made. $10,000 from 2022 to 2025 became {money(best['ending_value'])} by buying what was already going up, {money(mid['ending_value'])} in great businesses on the rise, and {money(SPX[-1])} in the S&P 500. Historical test.")
    G, K = 424, .0158
    o = world(s, c, theme, G, sun=(1130, 58))
    o += mark(48, 44, 52) + s.text(114, 79, "Stax Labs", 25, 800, c["ink"])
    for i, l in enumerate(("Got a stock idea?", "See what it would", "have made.")): o += s.text(48, 172 + i * 56, l, 50, 800, c["ink"])
    o += s.text(48, 330, "Ask Claude or ChatGPT. Stax tests it", 22, 600, c["ink2"]) + s.text(48, 359, "on real market history.", 22, 600, c["ink2"])
    front, claim = "", f"+{best['total_return']:.0f}% in four years"
    ink = "#0B1B3B" if theme == "day" else "#fff"
    for j, (k, v, l1, l2) in enumerate((("market", SPX[-1], "The S&P 500", ""), ("great", mid["ending_value"], "Great businesses", "on the rise"), ("rising", best["ending_value"], "What's already", "going up"))):
        x = 670 + j * 190
        g, y = grow(s, x, G, k, 10000, v, K, .9 + j * .25, 4.6 + j * 1.0, c)
        o += g
        front += s.text(x, G + 38, l1, 21, 800, ink, "middle") + (s.text(x, G + 64, l2, 21, 800, ink, "middle") if l2 else "")
    o += f'<g {s.show(6.9, rise=-34)}><path d="M1086 {y + 52:.0f} Q1098 {y + 62:.0f} 1108 {y + 46:.0f}" fill="none" stroke="#E08E00" stroke-width="9" stroke-linecap="round"/>{flag(1108, y + 60, 1.45)}<circle cx="1108" cy="{y + 44:.0f}" r="8" fill="#FFB42E"/></g>'
    o += front
    o += f'<g {s.show(7.1)}><rect x="48" y="{G - 24}" width="306" height="66" rx="18" fill="#0F8A55"/>{s.text(72, G + 19, claim, 28, 800, "#fff")}</g>'
    o += s.text(48, G + 76, f"The S&P 500 made +{spx['total_return']:.0f}%. Historical test, 2022 to 2025.", 18, 600, ink)
    s.save(theme, c, o)


# ---- 2. ask it like a friend ----------------------------------------------
def chat(theme, c):
    g, st, r, spx = T["great_rising"]["result"], T["great_stop"]["result"], T["rising"]["result"], T["rising"]["benchmark"]
    assert min(g["total_return"], st["total_return"], r["total_return"]) > spx["total_return"] and st["max_drawdown"] < spx["max_drawdown"]
    qa = [("great_rising", "great", "What if I only bought great", "businesses on the rise?", "That beat the market.", f"{money(g['ending_value'])} from $10,000.", f"The S&P 500 made {money(SPX[-1])}."),
          ("great_stop", "great_stop", "Can I use a stop loss", "and still do well?", "Yes, in this test.", "It dipped less than the S&P 500", "and finished ahead."),
          ("rising", "rising", "Does buying what's already", "going up work?", "It did here.", f"{money(r['ending_value'])} from $10,000.", f"The S&P 500 made {money(SPX[-1])}.")]
    s = Scene("ask", 1200, 460, 24, "Three questions asked in plain English, each answered with a chart of $10,000 against the S&P 500 from 2022 to 2025. All three finished ahead of it.")
    G = 392
    o = world(s, c, theme, G, 4, (80, 60)) + "".join(s.text(48, 178 + i * 52, l, 46, 800, c["ink"]) for i, l in enumerate(("Ask it like", "you'd ask", "a friend")))
    o += card(392, 34, 766, 392, c, 24)
    span = s.loop / 3
    for i, (k, col, q1, q2, head, a1, a2) in enumerate(qa):
        t, end, last = i * span, (i + 1) * span - .4, i == 2
        vis = f'opacity="{int(last)}"'
        vals = [p["value"] for p in T[k]["line"]]; lo, hi = 6000, 18000
        X, Y, W, H = 782, 160, 250, 186
        o += f'<g {vis} {s.show(t, end, .25, 8)}><rect x="770" y="58" width="362" height="80" rx="22" fill="#1F63E0"/>{s.text(794, 92, q1, 21, 600, "#fff")}{s.text(794, 120, q2, 21, 600, "#fff")}</g>'
        o += f'<g {vis} {s.show(t + .5, end)}>{mark(420, 162, 42)}{s.text(478, 192, head, 27, 800, c["cink"])}{s.text(478, 227, a1, 20, 600, c["cink2"])}{s.text(478, 255, a2, 20, 600, c["cink2"])}</g>'
        o += f'<g {vis} {s.show(t + .3, end, rise=40)}><clipPath id="c{i}"><rect x="460" y="280" width="140" height="145"/></clipPath><g clip-path="url(#c{i})"><g transform="translate(524,318)">{coins(col, 9, 74, 15)}{face()}</g></g></g>'
        ln = s.anim([(0, "stroke-dashoffset:1"), (t + .7, "stroke-dashoffset:1"), (t + 3, "stroke-dashoffset:0"), (s.loop, "stroke-dashoffset:0")], "ease-in-out")
        yv, ys = (Y + H - (q - lo) / (hi - lo) * H for q in (vals[-1], SPX[-1]))
        o += f'<g {vis} {s.show(t + .5, end)}><path d="M{X} {Y + H} h{W}" stroke="{c["edge"]}" stroke-width="2"/>'
        o += f'<path d="{spark(SPX, X, Y, W, H, lo, hi)}" fill="none" stroke="{c["cink2"]}" stroke-width="3" stroke-dasharray="2 6" stroke-linecap="round"/>'
        o += f'<path d="{spark(vals, X, Y, W, H, lo, hi)}" pathLength="1" stroke-dasharray="1" fill="none" stroke="{COL[col][0]}" stroke-width="5.5" stroke-linejoin="round" stroke-linecap="round" {ln}/>'
        o += s.text(X, Y + H + 28, "2022", 17, 600, c["cink2"]) + s.text(X + W, Y + H + 28, "2025", 17, 600, c["cink2"], "end") + '</g>'
        mine, theirs = f"+{T[k]['result']['total_return']:.0f}%", f"+{spx['total_return']:.0f}%"
        gap = max(0, 46 - (ys - yv)) / 2
        o += f'<g {vis} {s.show(t + 2.9, end)}><circle cx="{X + W}" cy="{yv:.1f}" r="7" fill="{COL[col][0]}"/>{s.text(X + W + 15, yv - gap + 5, mine, 25, 800, c["good"])}{s.text(X + W + 15, ys + gap + 1, theirs, 19, 800, c["cink"])}{s.text(X + W + 15, ys + gap + 20, "S&P 500", 15, 600, c["cink2"])}</g>'
    s.save(theme, c, o)


# ---- 3. the best buys inside the winning test ------------------------------
def buys(theme, c):
    names = {"AVGO": "Broadcom", "NVDA": "Nvidia", "NFLX": "Netflix", "META": "Meta"}
    top, seen = [], set()
    for t in sorted(T["rising"]["recent_trades"], key=lambda t: -t["gain_percent"]):
        if t["symbol"] not in seen: seen.add(t["symbol"]); top.append(t)
    top = top[:4]; assert [t["symbol"] for t in top] == list(names)
    s = Scene("best-buys", 1200, 490, 11, "See the stocks behind the result. The four best buys in the test of what was already going up: " + ", ".join(f"{names[t['symbol']]} up {t['gain_percent']:.0f}%" for t in top) + ".")
    G = 392
    o = world(s, c, theme, G, 9, (560, 74)) + s.text(48, 84, "See the stocks", 44, 800, c["ink"]) + s.text(48, 134, "behind the result", 44, 800, c["ink"])
    o += s.text(48, 176, "The four best buys in", 21, 600, c["ink2"]) + s.text(48, 204, "\u201cwhat's already going up\u201d", 21, 600, c["ink2"])
    ink = "#0B1B3B" if theme == "day" else "#fff"
    for j, (t, col) in enumerate(zip(reversed(top), ("growers", "cheap", "great", "rising"))):
        x = 560 + j * 170
        g, y = grow(s, x, G, col, 100, 100 + t["gain_percent"], .52, .8 + j * .3, 3.4 + j * .9, c, 28, lambda v: f"+{v - 100:.0f}%")
        o += g + s.text(x, G + 38, names[t["symbol"]], 22, 800, ink, "middle") + s.text(x, G + 64, f"bought {t['bought_on'][:4]}", 18, 600, ink, "middle")
    s.save(theme, c, o)


# ---- 4. no peeking at the future ------------------------------------------
def peek(theme, c):
    s = Scene("no-peeking", 1200, 420, 13, "It can't peek at the future. A coin stack walks from January to October. Company reports ahead of it stay locked and open only on the day they were published.")
    G = 350
    o = world(s, c, theme, G, 12, (1120, 58)) + s.text(48, 80, "It can't peek at the future", 42, 800, c["ink"])
    o += s.text(48, 116, "A test only uses company reports that were out on that day.", 22, 600, c["ink2"])
    xs, months = [270, 490, 710, 930], ["February", "April", "July", "October"]
    x0, x1, t0, t1 = 110, 1060, 1, 10.4
    at = lambda x: t0 + (t1 - t0) * (x - x0) / (x1 - x0)
    for x, m in zip(xs, months):
        t = at(x - 24)
        o += f'<rect x="{x - 3}" y="262" width="6" height="{G - 260}" fill="#8A6242"/>'
        o += f'<g><rect x="{x - 52}" y="160" width="104" height="112" rx="12" fill="{c["card"]}" stroke="{c["edge"]}" stroke-width="2"/>'
        o += "".join(f'<rect x="{x - 36}" y="{y}" width="{w}" height="8" rx="4" fill="{f}"/>' for y, w, f in ((180, 46, "#1F63E0"), (200, 72, c["edge"]), (216, 60, c["edge"]), (232, 68, c["edge"]))) + '</g>'
        cover = s.anim([(0, "opacity:1"), (t, "opacity:1"), (t + .35, "opacity:0"), (s.loop - .4, "opacity:0"), (s.loop, "opacity:1")])
        o += f'<g opacity="0" {cover}><rect x="{x - 52}" y="160" width="104" height="112" rx="12" fill="#7788A5"/><rect x="{x - 19}" y="212" width="38" height="30" rx="7" fill="#fff"/><path d="M{x - 11} 212 v-9 a11 11 0 0 1 22 0 v9" fill="none" stroke="#fff" stroke-width="5"/></g>'
        o += f'<g {s.show(t + .1)}><circle cx="{x + 48}" cy="164" r="16" fill="#0F8A55"/><path d="M{x + 41} 164 l5 6 10-11" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></g>'
        o += s.text(x, G + 38, m, 20, 800, "#0B1B3B" if theme == "day" else "#fff", "middle")
    mv = s.anim([(0, f"transform:translateX({x0}px)"), (t0, f"transform:translateX({x0}px)"), (t1, f"transform:translateX({x1}px)"), (s.loop - .5, f"transform:translateX({x1}px)"), (s.loop, f"transform:translateX({x0}px)")])
    hops = [(0, "transform:translateY(0)")]
    for i in range(24): hops += [(t0 + (t1 - t0) * (i + .5) / 24, "transform:translateY(-9px)"), (t0 + (t1 - t0) * (i + 1) / 24, "transform:translateY(0)")]
    o += f'<g transform="translate({x1},0)" {mv}><g {s.anim(hops + [(s.loop, "transform:translateY(0)")], "ease-in-out")}>{feet(0, G, "rising")}<g transform="translate(0,{G - 76})"><clipPath id="w"><rect x="-60" y="-20" width="120" height="96"/></clipPath><g clip-path="url(#w)">{coins("rising", 6, 72, 15)}{face()}</g></g></g></g>'
    s.save(theme, c, o)


# ---- 5. connect -------------------------------------------------------------
def connect(theme, c):
    s = Scene("connect", 1200, 424, 11, "Connect in three steps: add the address mcp.staxlabs.org/research to your assistant, sign in to Stax, then ask your first question.")
    G = 354
    o = world(s, c, theme, G, 21, (1120, 56)) + s.text(48, 78, "Ready in three steps", 42, 800, c["ink"])
    steps = ((48, "Add one address", "cheap"), (424, "Sign in to Stax", "great"), (800, "Ask your question", "rising"))
    for i, (x, title, k) in enumerate(steps):
        o += f'<g>{card(x, 122, 352, 190, c, 20)}<circle cx="{x + 38}" cy="162" r="18" fill="{COL[k][1]}"/>{s.text(x + 38, 169, str(i + 1), 20, 800, "#fff", "middle")}{s.text(x + 68, 170, title, 24, 800, c["cink"])}<rect x="{x + 20}" y="204" width="312" height="84" rx="14" fill="{c["tile"]}"/></g>'
    o += f'<g {s.show(.2)}>{s.text(224, 253, "mcp.staxlabs.org/research", 20, 600, c["cink"], "middle")}</g>'
    o += f'<g {s.show(1.8)}>{mark(474, 222, 48)}{s.text(536, 253, "Your Stax account", 20, 600, c["cink"])}</g>'
    o += f'<g {s.show(3.4)}><rect x="836" y="219" width="280" height="54" rx="18" fill="#1F63E0"/>{s.text(976, 253, "Do winners keep winning?", 20, 600, "#fff", "middle")}</g>'
    for i, (x, _, k) in enumerate(steps):
        o += f'<g {s.show(.3 + i * 1.6, rise=40)}>{feet(x + 296, G + 26, k)}<g transform="translate({x + 296},{G - 26}) scale(.82)"><clipPath id="p{i}"><rect x="-60" y="-20" width="120" height="84"/></clipPath><g clip-path="url(#p{i})">{coins(k, 5, 72, 15)}{face(y=22)}</g></g></g>'
    s.save(theme, c, o)


for theme, c in (("day", DAY), ("night", NIGHT)):
    for draw in (hero, chat, buys, peek, connect): draw(theme, c)
print({p.name: f"{p.stat().st_size // 1024} KB" for p in sorted(HERE.glob("*.svg"))})
