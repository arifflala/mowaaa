"""Build the HyperFrames project (index.html + compositions/*.html) from beats.json.

The voice is the clock: every visual, label and sound effect is placed on the
beat (or the word) that names it. Run:  python3 tools/build.py
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from narration import SCENES  # noqa: E402

BEATS = json.load(open(os.path.join(HERE, "out/beats.json")))
TARGET = 1200.0  # 20:00

PRESENTERS = {  # edit names here, then re-run build.py
    "P1": ("Presenter 1", "Introduction & Horizon Scanning"),
    "P2": ("Presenter 2", "Internal Audit"),
    "P3": ("Presenter 3", "New Model Generation"),
    "P4": ("Presenter 4", "Gap Analysis & Conclusion"),
}
STAGE = {"s1": None, "s2": "H", "s3": "I", "s4": "I", "s5": "N", "s6": "N", "s7": "G", "s8": "G", "s9": None}
STAGE_NAME = {"H": "Horizon Scanning", "I": "Internal Audit", "N": "New Model Generation", "G": "Gap Analysis"}
SECTION = {
    "s1": "Introduction", "s2": "Horizon Scanning", "s3": "Internal Audit · Current Workflow",
    "s4": "Internal Audit · Existing Digital Systems", "s5": "New Model Generation",
    "s6": "New Model · Proposed Future Workflow", "s7": "Gap Analysis", "s8": "Benefits & Challenges",
    "s9": "Conclusion",
}
SRC_DECK = "Source: LMU-PSD, LMU-MoWA project briefing (TNB, 2025) · as reported"
SRC_VID = "Footage: LMU-MoWA official videos (TNB LMU-PSD)"

# ------------------------------------------------------------------ timing
LEAD = {"s1": 0.5, "s2": 3.4, "s3": 3.4, "s4": 2.2, "s5": 3.4, "s6": 2.0, "s7": 3.4, "s8": 1.6, "s9": 1.6}
HOLD_AFTER = {"h3": 8.0, "q1a": 7.0, "q2a": 7.0, "q3a": 7.0, "q1b": 1.6, "q2b": 1.6, "q3b": 1.6,
              "cc4": 6.0, "es10": 0.6, "hs7": 0.6, "ia9": 0.4}
TAIL = {"s9": 21.0}  # references card at the end
# beats that open a new visual panel get extra breathing room (a cut needs time to land)
TRANS = set("i1 i2 i3 i4 i5 i6 hs8 hs10 hs11 q1a ia2 ia3 ia4 ia5 ia6 ia7 ia8 ia9 ia10 ia11 es2 es3 es6 es8 es9 es10 es11 es12 q2a "
            "nm2 nm3 nm4 nm5 nm6 nm7 nm8 nm9 fw10 fw14 fw16 ga2 ga3 ga4 ga6 ga8 ga10 ga11 q3a bc3 bc3b bc4 cc2 cc3 cc3b cc4".split())
TRANS_BONUS = 1.0


def layout(gap):
    scenes, t = [], 0.0
    for sid, pres, beats in SCENES:
        local = LEAD[sid]
        bl = []
        for i, (bid, _) in enumerate(beats):
            b = BEATS[bid]
            bl.append({"id": bid, "t0": round(local, 3), "dur": b["duration"]})
            if i < len(beats) - 1:
                nb = beats[i + 1][0]
                local += b["duration"] + HOLD_AFTER.get(bid, 0) + gap + (TRANS_BONUS if nb in TRANS else 0)
            else:
                local += b["duration"] + HOLD_AFTER.get(bid, 0) + 0.9
        local += TAIL.get(sid, 0)
        scenes.append({"id": sid, "pres": pres, "start": round(t, 3), "dur": round(local, 3), "beats": bl})
        t += local
    return scenes, t


lo, hi = 0.15, 3.0
for _ in range(40):
    mid = (lo + hi) / 2
    _, tot = layout(mid)
    lo, hi = (mid, hi) if tot < TARGET else (lo, mid)
GAP = round(lo, 3)
SC, TOTAL = layout(GAP)
# absorb rounding into last scene
SC[-1]["dur"] = round(SC[-1]["dur"] + (TARGET - TOTAL), 3)
TOTAL = TARGET
BT = {}
for s in SC:
    for b in s["beats"]:
        BT[b["id"]] = {**b, "scene": s["id"], "abs": round(s["start"] + b["t0"], 3)}


def bt(bid):
    return BT[bid]["t0"]


def bend(bid):
    return round(BT[bid]["t0"] + BT[bid]["dur"], 3)


def wt(bid, kw, nth=0, end=False):
    """local scene time of the word in beat `bid` that starts with kw"""
    words = BEATS[bid]["words"]
    hits = [w for w in words if re.sub(r"[^a-z0-9]", "", w["text"].lower()).startswith(kw.lower())]
    if not hits:
        raise SystemExit(f"word '{kw}' not in {bid}: {BEATS[bid]['text']}")
    w = hits[min(nth, len(hits) - 1)]
    return round(BT[bid]["t0"] + (w["end"] if end else w["start"]), 3)


# ------------------------------------------------------------------ icons (24x24 stroke)
IC = {
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "trend": '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
    "down": '<path d="M3 7l6 6 4-4 8 8"/><path d="M15 17h6v-6"/>',
    "printer": '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M6 14h12v7H6z"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5"/><circle cx="17" cy="9" r="2.6"/><path d="M17 14.2c2.3.2 4 1.8 4.5 4.6"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4.2-6 8-6s7 2 8 6"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "map": '<path d="M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15M15 6v15"/>',
    "pin": '<path d="M12 22s7-6.2 7-12a7 7 0 10-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
    "tablet": '<rect x="5" y="2" width="14" height="20" rx="2.5"/><path d="M11 18h2"/>',
    "camera": '<path d="M4 7h3l2-3h6l2 3h3v13H4z"/><circle cx="12" cy="13" r="3.5"/>',
    "cloud": '<path d="M7 18a5 5 0 01-.6-10A6 6 0 0118 9a4.5 4.5 0 01-.5 9z"/>',
    "sync": '<path d="M20 11a8 8 0 00-14.3-4.4L4 8"/><path d="M4 3v5h5"/><path d="M4 13a8 8 0 0014.3 4.4L20 16"/><path d="M20 21v-5h-5"/>',
    "shield": '<path d="M12 2l8 3v6c0 5-3.4 9-8 11-4.6-2-8-6-8-11V5z"/>',
    "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 018 0v4"/>',
    "db": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
    "check": '<path d="M4 12.5l5 5L20 6.5"/>',
    "x": '<path d="M6 6l12 12M18 6L6 18"/>',
    "doc": '<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6M9 13h8M9 17h8"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
    "route": '<circle cx="6" cy="19" r="2.5"/><circle cx="18" cy="5" r="2.5"/><path d="M8.5 19H16a3.5 3.5 0 000-7H8a3.5 3.5 0 010-7h7.5"/>',
    "dash": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M7 16v-4M12 16V8M17 16v-6"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
    "link": '<path d="M10 14a5 5 0 007 0l3-3a5 5 0 00-7-7l-1 1"/><path d="M14 10a5 5 0 00-7 0l-3 3a5 5 0 007 7l1-1"/>',
    "wifioff": '<path d="M2 8.5a15 15 0 0120 0M5 12a10 10 0 0114 0M8.5 15.5a5 5 0 017 0"/><circle cx="12" cy="19" r="1"/><path d="M3 3l18 18"/>',
    "money": '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="3"/><path d="M6 9v.01M18 15v.01"/>',
    "grad": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5"/>',
    "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "tower": '<path d="M12 2l-5 20M12 2l5 20M8.5 15h7M9.6 10h4.8M4 6h16M7 22h10"/>',
    "factory": '<path d="M2 21V10l6 4V10l6 4V6h4v15z"/><path d="M2 21h20"/>',
    "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "alert": '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.01"/>',
    "form": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
    "sat": '<path d="M5 13l6 6M3.5 14.5l6 6"/><rect x="9" y="6" width="6" height="6" transform="rotate(45 12 9)"/><path d="M15 3l6 6M18 13a5 5 0 01-5 5M21 13a8 8 0 01-8 8"/>',
    "paper": '<path d="M7 3h10v18H7z"/><path d="M4 6h3M4 18h3M10 8h4M10 12h4M10 16h2"/>',
    "star": '<path d="M12 3l2.8 5.8 6.2.9-4.5 4.4 1 6.2L12 17.4 6.5 20.3l1-6.2L3 9.7l6.2-.9z"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "smile": '<circle cx="12" cy="12" r="9"/><path d="M8.5 14.5a4.5 4.5 0 007 0"/><path d="M9 9.5v.01M15 9.5v.01"/>',
    "frown": '<circle cx="12" cy="12" r="9"/><path d="M8.5 16a4.5 4.5 0 017 0"/><path d="M9 9.5v.01M15 9.5v.01"/>',
    "nav": '<path d="M3 11l18-8-8 18-2-8z"/>',
    "excel": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18M9 3v18"/>',
    "keyboard": '<rect x="2" y="6" width="20" height="12" rx="2"/><path d="M6 10h.01M10 10h.01M14 10h.01M18 10h.01M7 14h10"/>',
}


def icon(name, size=48, color="currentColor", sw=1.8, cls=""):
    return (f'<svg class="ic {cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{IC[name]}</svg>')


# ------------------------------------------------------------------ CSS
CSS = """
#root{position:absolute;inset:0;overflow:hidden;background:#06162E;color:#fff;font-family:Inter,sans-serif}
.bgl{position:absolute;inset:-80px;opacity:1}
.panel{position:absolute;inset:0;z-index:2}
.pin{position:absolute;inset:0}
.abs{position:absolute}
.kick{font:700 22px/1 Inter;letter-spacing:.24em;text-transform:uppercase;color:#2BD46A}
.h0{font:800 118px/0.98 Montserrat;letter-spacing:-.025em}
.h1{font:800 78px/1.04 Montserrat;letter-spacing:-.02em}
.h2{font:800 54px/1.08 Montserrat;letter-spacing:-.015em}
.h3{font:700 36px/1.15 Montserrat}
.bd{font:400 30px/1.42 Inter;color:#C7D5EA}
.sm{font:400 25px/1.35 Inter;color:#A9BCD6}
.src{position:absolute;left:120px;bottom:180px;font:400 20px/1 Inter;color:#7F95B5;letter-spacing:.02em}
.g{color:#2BD46A}.a{color:#FFB547}.r{color:#FF5C61}.c{color:#5CC8F0}.mut{color:#8DA2C0}
.card{position:absolute;background:rgba(255,255,255,.055);border:1.5px solid rgba(255,255,255,.13);border-radius:22px}
.cardg{border-color:rgba(43,212,106,.55);background:rgba(43,212,106,.08)}
.carda{border-color:rgba(255,181,71,.6);background:rgba(255,181,71,.08)}
.cardr{border-color:rgba(255,92,97,.55);background:rgba(255,92,97,.08)}
.chip{display:inline-flex;align-items:center;gap:12px;padding:12px 22px;border-radius:999px;background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.18);font:700 24px/1 Inter;white-space:nowrap}
.chipg{background:#2BD46A;color:#04210F;border-color:#2BD46A}
.chipa{background:rgba(255,181,71,.14);border-color:#FFB547;color:#FFD08A}
.chipr{background:rgba(255,92,97,.14);border-color:#FF5C61;color:#FFB3B5}
.ib{display:flex;align-items:center;justify-content:center;border-radius:22px;background:rgba(43,212,106,.12);border:1.5px solid rgba(43,212,106,.5);color:#2BD46A}
.row{display:flex;align-items:center}
.col{display:flex;flex-direction:column}
.ctr{display:flex;align-items:center;justify-content:center;text-align:center}
.stroke{fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:0}
.hdr{position:absolute;left:96px;top:56px;right:96px;height:48px;display:flex;align-items:center;justify-content:space-between}
.hing{display:flex;gap:10px}
.hing span{width:46px;height:46px;border-radius:12px;display:flex;align-items:center;justify-content:center;font:800 24px Montserrat;color:#5B7395;border:1.5px solid #233C60}
.hing span.on{background:#2BD46A;color:#04210F;border-color:#2BD46A}
.hing span.done{color:#2BD46A;border-color:rgba(43,212,106,.45)}
.sect{font:700 20px Inter;letter-spacing:.2em;text-transform:uppercase;color:#9DB1CE;margin-left:22px}
.ptag{display:flex;align-items:center;gap:14px;font:600 21px Inter;color:#C7D5EA}
.ptag b{display:inline-flex;width:40px;height:40px;border-radius:50%;background:#12305A;border:1.5px solid #2BD46A;align-items:center;justify-content:center;font:800 18px Montserrat;color:#2BD46A}
.prop{position:absolute;left:50%;top:120px;margin-left:-330px;width:660px;height:46px;border-radius:999px;border:1.5px dashed #FFB547;color:#FFD08A;font:700 20px/46px Inter;letter-spacing:.2em;text-align:center;background:rgba(255,181,71,.08)}
.vbox{position:absolute;overflow:hidden;border-radius:18px;box-shadow:0 30px 80px rgba(0,0,0,.55);border:1.5px solid rgba(255,255,255,.16);background:#000}
.vbox video{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}
.vlab{position:absolute;font:600 20px/1 Inter;color:#8DA2C0;letter-spacing:.04em}
.node{position:absolute;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border-radius:22px;background:#0D2648;border:2px solid #284A78;color:#fff;font:700 24px/1.2 Inter;padding:14px}
.node.on{border-color:#2BD46A;background:#0F3A3A;box-shadow:0 0 0 6px rgba(43,212,106,.14)}
.qopt{position:absolute;left:300px;width:1320px;height:84px;border-radius:18px;background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.16);display:flex;align-items:center;font:600 32px Inter;padding-left:28px}
.qopt b{display:inline-flex;width:52px;height:52px;border-radius:14px;background:#12305A;align-items:center;justify-content:center;font:800 26px Montserrat;margin-right:26px;color:#9DB1CE}
.qok{background:rgba(43,212,106,.18);border-color:#2BD46A}
.qok b{background:#2BD46A;color:#04210F}
.tbl{position:absolute;border-collapse:separate;border-spacing:0}
"""

# background: GIS grid + parcel outlines + contour lines (static svg, drifted by GSAP)
def bg_svg(sid, variant=0):
    parcels = ""
    pts = [
        "120,640 420,560 520,760 240,880", "560,520 820,470 900,700 610,760", "980,600 1260,560 1300,820 1010,850",
        "1340,480 1640,440 1720,690 1400,740", "200,260 460,210 520,420 230,470", "1460,180 1760,150 1800,360 1500,390",
        "700,180 960,140 1010,360 760,400",
    ]
    for i, p in enumerate(pts):
        parcels += f'<polygon points="{p}" fill="rgba(43,212,106,{0.025 + 0.01 * ((i + variant) % 3)})" stroke="rgba(92,200,240,.16)" stroke-width="1.5"/>'
    contours = ""
    for k in range(7):
        y = 140 + k * 150 + variant * 20
        contours += f'<path d="M-40 {y} C 400 {y-90}, 800 {y+110}, 1200 {y-30} S 1900 {y+60}, 2100 {y-20}" stroke="rgba(255,255,255,.035)" stroke-width="2" fill="none"/>'
    grid = '<defs><pattern id="%s-grid" width="80" height="80" patternUnits="userSpaceOnUse"><path d="M80 0H0V80" fill="none" stroke="rgba(120,160,220,.07)" stroke-width="1"/></pattern>' \
           '<radialGradient id="%s-vig" cx="50%%" cy="45%%" r="75%%"><stop offset="0" stop-color="#0B2A52" stop-opacity=".9"/><stop offset="1" stop-color="#030B18" stop-opacity="1"/></radialGradient></defs>' % (sid, sid)
    return (f'<svg id="{sid}-bg" class="bgl" width="2080" height="1240" viewBox="-80 -80 2080 1240">{grid}'
            f'<rect x="-80" y="-80" width="2080" height="1240" fill="url(#{sid}-vig)"/>'
            f'<rect x="-80" y="-80" width="2080" height="1240" fill="url(#{sid}-grid)"/>{contours}{parcels}</svg>')


# ------------------------------------------------------------------ scene builder
class Scene:
    def __init__(self, s):
        self.s = s
        self.id = s["id"]
        self.dur = s["dur"]
        self.html = []
        self.top = []   # top-level media (video wrappers)
        self.js = []
        self.n = 0
        self.sfxl = []  # (local_time, file, vol)

    # ids
    def uid(self, base):
        self.n += 1
        return f"{self.id}-{base}{self.n}"

    # js helpers
    def F(self, sel, t, d=0.6, y=26, x=0):
        self.js.append(f'F("{sel}",{t:.3f},{d},{y},{x});')

    def P(self, sel, t, s=0.6):
        self.js.append(f'P("{sel}",{t:.3f},{s});')

    def D(self, sel, t, d=1.0):
        self.js.append(f'D("{sel}",{t:.3f},{d});')

    def X(self, sel, t, d=0.4):
        self.js.append(f'X("{sel}",{t:.3f},{d});')

    def C(self, sel, a, b, t, d=1.4, dec=0, pre="", suf=""):
        self.js.append(f'C("{sel}",{a},{b},{t:.3f},{d},{dec},"{pre}","{suf}");')

    def TO(self, sel, t, props, d=0.5, ease="power2.out"):
        self.js.append(f'tl.to("{sel}",Object.assign({json.dumps(props)},{{duration:{d},ease:"{ease}"}}),{t:.3f});')

    def FT(self, sel, t, a, b, d=0.5, ease="power2.out"):
        self.js.append(f'tl.fromTo("{sel}",{json.dumps(a)},Object.assign({json.dumps(b)},{{duration:{d},ease:"{ease}"}}),{t:.3f});')

    def SET(self, sel, t, props):
        self.js.append(f'tl.set("{sel}",{json.dumps(props)},{t:.3f});')

    def sfx(self, t, f, vol=0.35):
        self.sfxl.append((t, f, vol))

    # panel = timed group of visuals
    def panel(self, name, t0, t1, inner, fade=0.5):
        pid = f"{self.id}-{name}"
        t0 = max(0.0, t0)
        t1 = min(self.dur, t1)
        self.html.append(f'<div id="{pid}" class="clip panel" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" '
                         f'data-track-index="2" data-layout-allow-overlap><div class="pin" id="{pid}-p">{inner}</div></div>')
        self.js.append(f'tl.fromTo("#{pid}-p",{{opacity:0}},{{opacity:1,duration:{fade},ease:"power1.out"}},{t0:.3f});')
        self.js.append(f'tl.to("#{pid}-p",{{opacity:0,duration:0.45,ease:"power1.in"}},{t1 - 0.46:.3f});')
        return pid

    def video(self, src, t0, t1, box, label=SRC_VID, media_start=0, z=5, kb=True, rate=1.0):
        """framed footage; box=(x,y,w,h) or 'full'. Wrapper untimed, video timed."""
        vid = self.uid("v")
        t0 = max(0.0, t0)
        t1 = min(self.dur, t1)
        if box == "full":
            # source has baked letterbox bars: oversize the frame to crop them
            style = "left:-240px;top:-150px;width:2400px;height:1380px;border-radius:0;border:0"
            z = 1
            lab = ""
        else:
            x, y, w, h = box
            style = f"left:{x}px;top:{y}px;width:{w}px;height:{h}px"
            lab = f'<div class="vlab" id="{vid}-l" style="left:{x}px;top:{y + h + 14}px">{label}</div>' if label else ""
        self.top.append(
            f'<div id="{vid}-w" class="vbox" style="{style};z-index:{z}">'
            f'<video id="{vid}" class="clip" src="assets/footage/{src}.mp4" muted playsinline data-start="{t0:.3f}" '
            f'data-duration="{t1 - t0:.3f}" data-media-start="{media_start}" data-track-index="1"'
            + (f' data-playback-rate="{rate}"' if rate != 1.0 else "") + '></video></div>' + lab)
        self.js.append(f'tl.fromTo("#{vid}-w",{{opacity:0,scale:{1.0 if box == "full" else 0.96}}},{{opacity:1,scale:1,duration:0.5,ease:"power2.out"}},{t0:.3f});')
        self.js.append(f'tl.to("#{vid}-w",{{opacity:0,duration:0.4,ease:"power1.in"}},{t1 - 0.42:.3f});')
        if kb:
            self.js.append(f'tl.fromTo("#{vid}",{{scale:1.0}},{{scale:1.06,duration:{t1 - t0:.3f},ease:"none"}},{t0:.3f});')
        if lab:
            self.js.append(f'tl.fromTo("#{vid}-l",{{opacity:0}},{{opacity:1,duration:0.4}},{t0 + 0.3:.3f});')
            self.js.append(f'tl.to("#{vid}-l",{{opacity:0,duration:0.3}},{t1 - 0.4:.3f});')
        return vid

    def header(self):
        st = STAGE[self.id]
        order = ["H", "I", "N", "G"]
        spans = ""
        for L in order:
            cls = "on" if L == st else ("done" if st and order.index(L) < order.index(st) else "")
            if self.id == "s9":
                cls = "done"
            spans += f'<span class="{cls}">{L}</span>'
        name, role = PRESENTERS[self.s["pres"]]
        num = self.s["pres"][1]
        self.html.insert(0, f'<div class="hdr" id="{self.id}-hdr"><div class="row"><div class="hing">{spans}</div>'
                            f'<div class="sect">{SECTION[self.id]}</div></div>'
                            f'<div class="ptag"><b>P{num}</b>{name} · {role}</div></div>')
        self.js.append(f'tl.fromTo("#{self.id}-hdr",{{opacity:0,y:-16}},{{opacity:1,y:0,duration:0.6,ease:"power2.out"}},0.2);')

    def chapter(self, letter, title, sub, t1):
        pres = self.s["pres"]
        name, role = PRESENTERS[pres]
        inner = (f'<div class="abs ctr" id="{self.id}-chL" style="left:0;top:210px;width:1920px;height:380px">'
                 f'<div style="font:900 340px/1 Montserrat;color:#2BD46A;letter-spacing:-.04em">{letter}</div></div>'
                 f'<div class="abs ctr col" style="left:0;top:600px;width:1920px">'
                 f'<div class="h1" id="{self.id}-chT">{title}</div>'
                 f'<div class="bd" id="{self.id}-chS" style="margin-top:20px">{sub}</div>'
                 f'<div class="chip" id="{self.id}-chP" style="margin-top:34px"><span class="g">P{pres[1]}</span>{name} · {role}</div></div>')
        self.panel("chap", 0, t1, inner)
        self.FT(f"#{self.id}-chL", 0.15, {"opacity": 0, "scale": 1.25}, {"opacity": 1, "scale": 1}, 0.9, "expo.out")
        self.F(f"#{self.id}-chT", 0.55)
        self.F(f"#{self.id}-chS", 0.8)
        self.F(f"#{self.id}-chP", 1.05)
        self.sfx(0.05, "whoosh-cinematic.mp3", 0.3)

    def quiz(self, qn, qa, qb, question, opts, correct):
        t0 = bt(qa) - 0.4
        t1 = bend(qb) + 1.5
        cd0 = bend(qa) + 0.3
        p = f"{self.id}-q"
        inner = (f'<div class="abs ctr col" style="left:0;top:150px;width:1920px">'
                 f'<div class="kick" id="{p}k">Knowledge check {qn} of 3</div>'
                 f'<div class="h2" id="{p}t" style="margin-top:22px;max-width:1280px">{question}</div></div>')
        for i, o in enumerate(opts):
            L = "ABCD"[i]
            inner += f'<div class="qopt" id="{p}o{i}" style="top:{420 + i * 104}px"><b>{L}</b><span>{o}</span></div>'
        inner += (f'<svg class="abs" style="left:1680px;top:150px" width="140" height="140" viewBox="0 0 140 140">'
                  f'<circle cx="70" cy="70" r="58" stroke="#1D3A63" stroke-width="10" fill="none"/>'
                  f'<circle id="{p}ring" class="stroke" pathLength="1" cx="70" cy="70" r="58" stroke="#2BD46A" stroke-width="10" transform="rotate(-90 70 70)"/></svg>'
                  f'<div class="abs ctr" id="{p}n" style="left:1680px;top:150px;width:140px;height:140px;font:800 54px Montserrat">7</div>')
        self.panel("quiz", t0, t1, inner)
        self.F(f"#{p}k", t0 + 0.3)
        self.F(f"#{p}t", t0 + 0.5)
        for i in range(4):
            tq = wt(qa, "what") if "what" in BEATS[qa]["text"].lower() else wt(qa, "which")
            self.F(f"#{p}o{i}", tq + 0.9 + i * 0.35, 0.5, 0, -40)
            self.sfx(tq + 0.9 + i * 0.35, "click-soft.mp3", 0.18)
        # countdown 6s
        self.FT(f"#{p}ring", cd0 - 0.2, {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, 0.3)
        self.FT(f"#{p}ring", cd0 + 0.2, {"strokeDashoffset": 0}, {"strokeDashoffset": 1}, 6.5, "none")
        self.js.append(f'CD("#{p}n",{cd0 + 0.2:.3f},6.5);')
        for k in range(6):
            self.sfx(cd0 + 0.2 + k * 1.0 + 1.0, "key-press.mp3", 0.25)
        ans = bt(qb) + 0.15
        for i in range(4):
            if i == correct:
                self.SET(f"#{p}o{i}", ans, {"className": "qopt qok"})
                self.FT(f"#{p}o{i}", ans, {"scale": 1}, {"scale": 1.04}, 0.25, "back.out(3)")
                self.TO(f"#{p}o{i}", ans + 0.25, {"scale": 1}, 0.25)
            else:
                self.TO(f"#{p}o{i}", ans, {"opacity": 0.28}, 0.4)
        self.sfx(ans - 0.03, "chime.mp3", 0.3)

    def render(self):
        js = "\n".join(self.js)
        return f"""<template>
  <style>{CSS}</style>
  <div id="root" data-composition-id="{self.id}" data-width="1920" data-height="1080" data-layout-allow-overflow>
    {bg_svg(self.id, int(self.id[1]))}
    {''.join(self.html)}
    {''.join(self.top)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    const $ = (s) => document.querySelector(s);
    const F = (s,t,d,y,x) => tl.fromTo(s,{{opacity:0,y:y,x:x}},{{opacity:1,y:0,x:0,duration:d,ease:"power3.out"}},t);
    const P = (s,t,sc) => tl.fromTo(s,{{opacity:0,scale:sc}},{{opacity:1,scale:1,duration:0.55,ease:"back.out(2.2)"}},t);
    const D = (s,t,d) => tl.fromTo(s,{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:d,ease:"power2.inOut"}},t);
    const X = (s,t,d) => tl.to(s,{{opacity:0,duration:d,ease:"power2.in"}},t);
    const C = (s,a,b,t,d,dec,pre,suf) => {{ const o={{v:a}}; tl.fromTo(o,{{v:a}},{{v:b,duration:d,ease:"power2.out",onUpdate:()=>{{const el=$(s); if(el) el.textContent=pre+o.v.toLocaleString("en-US",{{minimumFractionDigits:dec,maximumFractionDigits:dec}})+suf;}}}},t); }};
    const CD = (s,t,n) => {{ const o={{v:n}}; tl.fromTo(o,{{v:n}},{{v:0.001,duration:n,ease:"none",onUpdate:()=>{{const el=$(s); if(el) el.textContent=String(Math.ceil(o.v));}}}},t); }};
    tl.fromTo("#{self.id}-bg",{{x:0,y:0}},{{x:-70,y:-30,duration:{self.dur:.3f},ease:"none"}},0);
    {js}
    window.__timelines["{self.id}"] = tl;
  </script>
</template>
"""


# =================================================================== SCENES
def s1(S):
    # ---- HOOK: 4.9 hours -> 0.84 hours over real footage
    t_end_hook = bend("h3") + 0.4
    S.video("hook_earth", 0, 5.0, "full", kb=True)
    S.video("hook_sat", 5.0, t_end_hook + 2.5, "full", kb=True)
    inner = (
        '<div class="abs" style="left:0;top:0;width:1920px;height:1080px;background:linear-gradient(90deg,rgba(3,11,24,.88),rgba(3,11,24,.35) 70%,rgba(3,11,24,.2))"></div>'
        '<div class="abs" style="left:140px;top:190px">'
        '<div class="kick" id="s1-hk">One Land Health Assessment · end to end</div>'
        '<div class="row" style="margin-top:26px;align-items:baseline"><div id="s1-hn" style="font:900 220px/1 Montserrat;letter-spacing:-.04em">0.0</div>'
        '<div id="s1-hu" style="font:800 80px Montserrat;margin-left:26px">HOURS</div></div>'
        '<div class="bd" id="s1-hs" style="margin-top:6px">desk → field → final report · <span class="a">manual method</span></div>'
        '<div class="row" id="s1-hb" style="margin-top:44px;gap:18px"><span class="chip chipg" style="font-size:34px;padding:16px 30px">−83%</span>'
        '<span class="chip" style="font-size:26px">now with LMU-MoWA</span></div>'
        '<div class="h2" id="s1-hq1" style="margin-top:44px">What changed?</div>'
        '<div class="h2 g" id="s1-hq2">What should change next?</div>'
        '</div>'
        f'<div class="src" id="s1-hsrc">{SRC_DECK}</div>'
    )
    S.panel("hook", 0, t_end_hook, inner, 0.3)
    S.F("#s1-hk", 0.5)
    S.F("#s1-hn", 0.55, 0.5, 0)
    S.C("#s1-hn", 0, 4.9, wt("h1", "four"), 1.2, 1)
    S.F("#s1-hu", wt("h1", "hours"), 0.4, 0, -20)
    S.F("#s1-hs", wt("h1", "from"), 0.5)
    S.F("#s1-hsrc", 1.0)
    # payoff: counter rolls down to 0.84 + green
    t2 = wt("h2", "less")
    S.C("#s1-hn", 4.9, 0.84, t2 - 0.1, 1.1, 2)
    S.TO("#s1-hn", t2 - 0.1, {"color": "#2BD46A"}, 0.6)
    S.SET("#s1-hs", t2, {"innerHTML": 'same assessment · <span class="g">today, with LMU-MoWA</span>'})
    S.P("#s1-hb", t2 + 0.9, 0.7)
    S.sfx(t2 + 0.9 - 10.03 + 0.15, "riser.mp3", 0.16)
    S.sfx(t2 + 0.9, "impact-bass-1.mp3", 0.45)
    S.X("#s1-hsrc", wt("h3", "what") - 0.3, 0.3)
    S.F("#s1-hq1", wt("h3", "what"))
    S.F("#s1-hq2", wt("h3", "should"))
    S.sfx(0.0, "whoosh-cinematic.mp3", 0.25)

    # ---- TITLE (music only)
    tt0 = bend("h3") + 0.2
    tt1 = bt("i1") + 0.2
    parcels = ""
    polys = ["260,690 520,640 590,830 300,880", "620,610 900,580 960,790 660,840", "1000,640 1270,610 1300,830 1030,860",
             "1330,600 1640,560 1690,790 1370,830"]
    for k, p in enumerate(polys):
        parcels += f'<polygon class="stroke" id="s1-tp{k}" pathLength="1" points="{p}" stroke="#2BD46A" stroke-width="3" fill="rgba(43,212,106,.07)"/>'
    inner = (
        f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{parcels}</svg>'
        '<div class="abs ctr col" style="left:0;top:250px;width:1920px">'
        '<div class="kick" id="s1-tk">BTM532 · Management of Digital Transformation</div>'
        '<div class="h0" id="s1-t1" style="margin-top:34px">DIGITAL TRANSFORMATION</div>'
        '<div class="h0 g" id="s1-t2">IN LAND DATA COLLECTION</div>'
        '<div class="h3" id="s1-t3" style="margin-top:34px;color:#C7D5EA;font-weight:600">A Case Study of TNB Land Management / LWM-PSD</div>'
        '</div>'
    )
    S.panel("title", tt0, tt1, inner, 0.6)
    S.F("#s1-tk", tt0 + 0.3)
    S.FT("#s1-t1", tt0 + 0.5, {"opacity": 0, "y": 40, "scale": 1.08}, {"opacity": 1, "y": 0, "scale": 1}, 1.1, "expo.out")
    S.FT("#s1-t2", tt0 + 0.85, {"opacity": 0, "y": 40, "scale": 1.08}, {"opacity": 1, "y": 0, "scale": 1}, 1.1, "expo.out")
    S.F("#s1-t3", tt0 + 1.6)
    for k in range(4):
        S.D(f"#s1-tp{k}", tt0 + 1.8 + k * 0.4, 1.2)
    S.sfx(tt0 + 0.45, "whoosh.mp3", 0.3)
    S.sfx(tt0 + 0.85, "impact-bass-2.mp3", 0.3)

    # ---- i1 course card
    a, b = bt("i1") - 0.2, bt("i2") - 0.1
    inner = ('<div class="abs" style="left:140px;top:250px;width:1640px">'
             '<div class="kick" id="s1-ck">Assignment 2 · Video Presentation</div>'
             '<div class="h1" id="s1-c1" style="margin-top:24px">BTM532</div>'
             '<div class="h2" id="s1-c2" style="color:#C7D5EA">Management of Digital Transformation</div>'
             '<div class="row" style="gap:22px;margin-top:60px">'
             f'<div class="card" id="s1-c3" style="position:relative;padding:30px 36px;width:780px"><div class="kick">Topic</div><div class="h3" style="margin-top:14px">Digital Transformation in Land Data Collection</div></div>'
             f'<div class="card cardg" id="s1-c4" style="position:relative;padding:30px 36px;width:780px"><div class="kick">Case study</div><div class="h3" style="margin-top:14px">TNB Land Management · LMU-PSD</div></div>'
             '</div></div>')
    S.panel("course", a, b, inner)
    S.F("#s1-ck", a + 0.2); S.F("#s1-c1", wt("i1", "btm")); S.F("#s1-c2", wt("i1", "management"))
    S.F("#s1-c3", wt("i1", "topic")); S.F("#s1-c4", wt("i1", "case"))
    S.sfx(wt("i1", "topic"), "pop.mp3", 0.22); S.sfx(wt("i1", "case"), "pop.mp3", 0.22)

    # ---- i2 infrastructure on land
    a, b = bt("i2") - 0.1, bt("i3") - 0.1
    items = [("factory", "Power stations", "power"), ("bolt", "Substations", "substations"), ("tower", "Transmission lines", "transmission")]
    inner = ('<div class="abs" style="left:140px;top:200px"><div class="kick" id="s1-ik">What TNB land carries</div>'
             '<div class="h1" id="s1-it" style="margin-top:20px;width:1500px">Land &amp; buildings across Malaysia</div></div>'
             '<svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="s1-il" class="stroke" pathLength="1" d="M330 640 H1590" stroke="#2BD46A" stroke-width="4" stroke-dasharray="1"/>'
             '<path id="s1-ig" class="stroke" pathLength="1" d="M180 820 L1740 820" stroke="rgba(92,200,240,.5)" stroke-width="2"/></svg>')
    for k, (ic, lab, kw) in enumerate(items):
        x = 230 + k * 560
        inner += (f'<div class="abs ctr col" id="s1-i{k}" style="left:{x}px;top:520px;width:320px">'
                  f'<div class="ib" style="width:200px;height:200px;background:#0D2648">{icon(ic, 110, "#2BD46A", 1.4)}</div>'
                  f'<div class="h3" style="margin-top:28px">{lab}</div></div>')
    S.panel("infra", a, b, inner)
    S.F("#s1-ik", a + 0.2); S.F("#s1-it", wt("i2", "manages"))
    S.D("#s1-ig", wt("i2", "land", 0), 1.2)
    for k, (_, _, kw) in enumerate(items):
        S.P(f"#s1-i{k}", wt("i2", kw), 0.7); S.sfx(wt("i2", kw), "pop.mp3", 0.2)
    S.D("#s1-il", wt("i2", "infrastructure"), 1.4)

    # ---- i3 LHA definition: parcel + encroachment
    a, b = bt("i3") - 0.1, bt("i4") - 0.1
    inner = ('<div class="abs" style="left:120px;top:210px;width:820px"><div class="kick" id="s1-lk">Land Health Assessment (LHA)</div>'
             '<div class="h2" id="s1-lt" style="margin-top:20px">An on-ground inspection to confirm illegal use of TNB land</div>'
             '<div class="row" style="gap:14px;margin-top:40px">'
             '<span class="chip chipr" id="s1-l1">Occupying</span><span class="chip chipr" id="s1-l2">Using</span><span class="chip chipr" id="s1-l3">Developing</span></div>'
             '<div class="bd" id="s1-l4" style="margin-top:34px">…land that belongs to TNB, or is <span class="g">reserved for its infrastructure</span>.</div></div>'
             '<svg class="abs" style="left:1000px;top:200px" width="820" height="640" viewBox="0 0 820 640">'
             '<polygon id="s1-lp" class="stroke" pathLength="1" points="120,90 640,60 720,520 160,580" stroke="#2BD46A" stroke-width="5" fill="rgba(43,212,106,.10)"/>'
             '<text x="170" y="140" fill="#2BD46A" font-family="Inter" font-weight="700" font-size="26">TNB LAND PARCEL</text>'
             '<g id="s1-le"><polygon points="470,330 700,300 760,470 520,520" fill="rgba(255,92,97,.25)" stroke="#FF5C61" stroke-width="4" stroke-dasharray="14 10"/>'
             '<text x="520" y="560" fill="#FF8A8E" font-family="Inter" font-weight="700" font-size="24">SUSPECTED ENCROACHMENT</text></g>'
             '<g id="s1-lm"><circle cx="300" cy="330" r="80" fill="rgba(255,255,255,.06)" stroke="#fff" stroke-width="6"/><path d="M357 387 L430 460" stroke="#fff" stroke-width="14" stroke-linecap="round"/></g>'
             '</svg>')
    S.panel("lha", a, b, inner)
    S.F("#s1-lk", wt("i3", "land")); S.F("#s1-lt", wt("i3", "inspection"))
    S.D("#s1-lp", wt("i3", "protect"), 1.4)
    S.FT("#s1-lm", wt("i3", "inspection"), {"opacity": 0, "x": -120}, {"opacity": 1, "x": 0}, 1.0)
    S.TO("#s1-lm", wt("i3", "illegally"), {"x": 230, "y": 40}, 1.2, "power2.inOut")
    S.FT("#s1-le", wt("i3", "occupying"), {"opacity": 0, "scale": 0.8, "transformOrigin": "600px 420px"}, {"opacity": 1, "scale": 1}, 0.6, "back.out(2)")
    for k, kw in enumerate(["occupying", "using", "developing"]):
        S.P(f"#s1-l{k + 1}", wt("i3", kw), 0.7); S.sfx(wt("i3", kw), "pop.mp3", 0.2)
    S.F("#s1-l4", wt("i3", "belongs"))

    # ---- i4 data -> decisions
    a, b = bt("i4") - 0.1, bt("i5") - 0.1
    inner = ('<div class="abs ctr col" style="left:0;top:220px;width:1920px">'
             '<div class="row" style="gap:40px"><div class="h1" id="s1-d1">Good land data</div><div class="h1 g" id="s1-d2">→</div><div class="h1" id="s1-d3">Good decisions</div></div>'
             '<div class="row" style="gap:20px;margin-top:90px">'
             f'<span class="chip chipr" id="s1-d4">{icon("clock", 28)}Late</span><span class="chip chipr" id="s1-d5">{icon("x", 28)}Incomplete</span><span class="chip chipr" id="s1-d6">{icon("alert", 28)}Inaccurate</span></div>'
             '<div class="h3" id="s1-d7" style="margin-top:56px;color:#FFB3B5">→ encroachment goes unnoticed · enforcement gets harder</div></div>')
    S.panel("data", a, b, inner)
    S.F("#s1-d1", wt("i4", "good")); S.F("#s1-d2", wt("i4", "depend"), 0.4, 0, -30); S.F("#s1-d3", wt("i4", "good", 1))
    for k, kw in enumerate(["late", "incomplete", "inaccurate"]):
        S.P(f"#s1-d{k + 4}", wt("i4", kw), 0.7); S.sfx(wt("i4", kw), "pop.mp3", 0.2)
    S.F("#s1-d7", wt("i4", "encroachment"))

    # ---- i5 paper -> digital, two systems
    a, b = bt("i5") - 0.1, bt("i6") - 0.1
    inner = ('<div class="abs ctr" style="left:0;top:210px;width:1920px;gap:70px">'
             f'<div class="ctr col" id="s1-p1"><div class="ib" style="width:220px;height:220px;background:rgba(255,181,71,.1);border-color:#FFB547;color:#FFB547">{icon("paper", 120, "#FFB547", 1.3)}</div><div class="h3" style="margin-top:22px">Paper</div></div>'
             '<div class="h0 g" id="s1-p2">→</div>'
             f'<div class="ctr col" id="s1-p3"><div class="ib" style="width:220px;height:220px">{icon("tablet", 120, "#2BD46A", 1.3)}</div><div class="h3" style="margin-top:22px">Digital, GIS-based</div></div></div>'
             '<div class="abs ctr" style="left:0;top:650px;width:1920px;gap:30px">'
             '<div class="card cardg" id="s1-p4" style="position:relative;padding:26px 40px"><div class="h2">MoWA</div><div class="sm">Mobile and Web Application</div></div>'
             '<div class="card" id="s1-p5" style="position:relative;padding:26px 40px"><div class="h2">SmartView</div><div class="sm">GIS view / Lite Editor</div></div></div>')
    S.panel("shift", a, b, inner)
    S.P("#s1-p1", wt("i5", "paper"), 0.7); S.F("#s1-p2", wt("i5", "to", 1), 0.5, 0, -40); S.P("#s1-p3", wt("i5", "digital"), 0.7)
    S.sfx(wt("i5", "digital"), "whoosh-short.mp3", 0.25)
    S.F("#s1-p4", wt("i5", "mowa")); S.F("#s1-p5", wt("i5", "smartview"))
    S.sfx(wt("i5", "mowa"), "pop.mp3", 0.22); S.sfx(wt("i5", "smartview"), "pop.mp3", 0.22)

    # ---- i6 HINGE
    a, b = bt("i6") - 0.1, S.dur
    items = [("H", "Horizon Scanning", "horizon", "P1"), ("I", "Internal Audit", "internal", "P2"),
             ("N", "New Model Generation", "new", "P3"), ("G", "Gap Analysis", "gap", "P4")]
    inner = '<div class="abs ctr col" style="left:0;top:180px;width:1920px"><div class="kick" id="s1-gk">Framework</div><div class="h1" id="s1-gt" style="margin-top:16px">The HINGE approach</div></div>'
    for k, (L, nm, kw, p) in enumerate(items):
        x = 150 + k * 410
        inner += (f'<div class="card" id="s1-g{k}" style="left:{x}px;top:420px;width:380px;height:360px;padding:34px">'
                  f'<div style="font:900 130px/1 Montserrat;color:#2BD46A">{L}</div><div class="h3" style="margin-top:20px">{nm}</div>'
                  f'<div class="sm" style="margin-top:16px">{PRESENTERS[p][0]}</div></div>')
    S.panel("hinge", a, b, inner)
    S.F("#s1-gk", a + 0.1); S.F("#s1-gt", wt("i6", "hinge"))
    for k, (_, _, kw, _) in enumerate(items):
        S.F(f"#s1-g{k}", wt("i6", kw), 0.6, 60); S.sfx(wt("i6", kw), "pop.mp3", 0.2)
    S.TO("#s1-g0", wt("i6", "begin"), {"borderColor": "#2BD46A", "backgroundColor": "rgba(43,212,106,.12)"}, 0.4)


def s2(S):
    S.chapter("H", "Horizon Scanning", "External forces pushing land data collection to change", bt("hs1") - 0.1)
    # ---- forces diagram grows hs1..hs7
    a, b = bt("hs1") - 0.1, bt("hs8") - 0.1
    forces = [("hs2", "target", "Accurate land information", "precise · current · verifiable"),
              ("hs3", "layers", "GIS & geospatial technology", "parcels as digital boundaries"),
              ("hs4", "tablet", "Mobile technology", "map + checklist + camera + GPS"),
              ("hs5", "doc", "Digital documentation", "time-stamped · searchable"),
              ("hs6", "db", "Data integration", "a single source of truth")]
    pos = [(150, 250), (150, 560), (1290, 250), (1290, 560), (720, 690)]
    inner = ('<div class="abs ctr col" id="s2-fc" style="left:760px;top:330px;width:400px;height:270px">'
             f'<div class="ib" style="width:150px;height:150px;border-radius:50%">{icon("sat", 80, "#2BD46A", 1.4)}</div>'
             '<div class="h3" id="s2-fct" style="margin-top:18px">Land data collection</div></div>'
             '<svg class="abs" style="left:0;top:0" width="1920" height="1080">')
    for k in range(5):
        x, y = pos[k]
        inner += f'<path id="s2-fl{k}" class="stroke" pathLength="1" d="M{x + 240} {y + 70} L960 {465}" stroke="rgba(43,212,106,.45)" stroke-width="3"/>'
    inner += '</svg>'
    for k, (bid, ic, t, s) in enumerate(forces):
        x, y = pos[k]
        inner += (f'<div class="card" id="s2-f{k}" style="left:{x}px;top:{y}px;width:480px;height:150px;padding:24px 26px;display:flex;gap:22px;align-items:center">'
                  f'<div class="ib" style="width:96px;height:96px;flex:none">{icon(ic, 54, "#2BD46A", 1.6)}</div>'
                  f'<div><div class="kick" style="font-size:17px">Force {k + 1}</div><div style="font:700 27px/1.2 Inter;margin-top:8px">{t}</div><div class="sm" style="margin-top:6px">{s}</div></div></div>')
    inner += ('<div class="abs ctr" id="s2-goal" style="left:560px;top:360px;width:800px;height:210px;border-radius:30px;background:#2BD46A;color:#04210F">'
              '<div><div style="font:700 22px Inter;letter-spacing:.22em">THE GOAL</div><div class="h1" style="color:#04210F;font-size:66px">Operational efficiency</div>'
              '<div style="font:600 24px Inter;margin-top:8px">faster · fewer errors · less waste</div></div></div>')
    S.panel("forces", a, b, inner)
    S.P("#s2-fc", a + 0.3, 0.6)
    for k, (bid, *_r) in enumerate(forces):
        t = bt(bid) + 0.1
        S.F(f"#s2-f{k}", t, 0.6, 30); S.D(f"#s2-fl{k}", t + 0.3, 0.8); S.sfx(t, "pop.mp3", 0.22)
        S.TO(f"#s2-f{k}", t, {"borderColor": "#2BD46A"}, 0.3)
        nxt = bt(forces[k + 1][0]) if k < 4 else bt("hs7")
        S.TO(f"#s2-f{k}", nxt, {"borderColor": "rgba(255,255,255,.13)"}, 0.3)
    # GIS footage peek during hs3
    S.video("gis_scan", bt("hs3") + 2.0, bt("hs3") + 2.0 + 5.2, (700, 150, 520, 293), label="", z=6, kb=True)
    tg = wt("hs7", "operational")
    S.TO("#s2-fc", tg - 0.4, {"opacity": 0}, 0.3)
    S.P("#s2-goal", tg, 0.5); S.sfx(tg, "impact-bass-2.mp3", 0.3)

    # ---- manual process (previous method)
    a, b = bt("hs8") - 0.1, bt("hs10") - 0.1
    steps = [("excel", "Master list → work packages in Excel", ("hs8", "master")),
             ("printer", "Print land grant & GIS map", ("hs9", "printed")),
             ("keyboard", "Key coordinates into navigation apps", ("hs9", "keyed")),
             ("form", "Fill in checklist on site", ("hs9", "filled")),
             ("doc", "Compile map, title, checklist & photos", ("hs9", "compiled")),
             ("paper", "Report in Word / PDF", ("hs9", "word"))]
    inner = ('<div class="abs" style="left:120px;top:150px"><div class="kick a" id="s2-mk" style="color:#FFB547">Previous method · manual LHA</div>'
             '<div class="h2" id="s2-mt" style="margin-top:16px">How LHA was carried out before</div></div>')
    for k, (ic, t, _) in enumerate(steps):
        col, rw = k % 3, k // 3
        x, y = 120 + col * 570, 330 + rw * 250
        rot = [-1.5, 1, -0.6, 1.2, -1, 0.8][k]
        inner += (f'<div class="card carda" id="s2-m{k}" style="left:{x}px;top:{y}px;width:520px;height:200px;padding:28px;transform:rotate({rot}deg);background:rgba(255,240,215,.07)">'
                  f'<div class="row" style="gap:20px"><div style="font:800 46px Montserrat;color:#FFB547">{k + 1}</div>{icon(ic, 54, "#FFB547", 1.5)}</div>'
                  f'<div style="font:600 27px/1.25 Inter;margin-top:16px">{t}</div></div>')
    inner += '<div class="src" style="color:#7F95B5">Source: LMU-PSD, "Manual Process of LHA (Previous Method)", project briefing</div>'
    S.panel("manual", a, b, inner)
    S.F("#s2-mk", a + 0.2); S.F("#s2-mt", a + 0.4)
    for k, (_, _, (bid, kw)) in enumerate(steps):
        S.FT(f"#s2-m{k}", wt(bid, kw), {"opacity": 0, "y": -40}, {"opacity": 1, "y": 0}, 0.5, "bounce.out" if False else "back.out(1.6)")
        S.sfx(wt(bid, kw), "click-soft.mp3", 0.3)

    # ---- five implications
    a, b = bt("hs10") - 0.1, bt("hs11") - 0.1
    imps = [("clock", "Time-consuming process", "time"), ("down", "Low productivity", "low"),
            ("printer", "Waste: paper, printing, man-hours", "waste"), ("eye", "Weak data integrity & monitoring", "weak"),
            ("frown", "Lower job satisfaction", "lower")]
    inner = ('<div class="abs ctr col" style="left:0;top:160px;width:1920px"><div class="kick r" id="s2-ik" style="color:#FF5C61">Implications of the manual method</div>'
             '<div class="h1" id="s2-it" style="margin-top:16px">Five pain points</div></div>')
    for k, (ic, t, kw) in enumerate(imps):
        x = 110 + k * 344
        inner += (f'<div class="card cardr" id="s2-i{k}" style="left:{x}px;top:420px;width:320px;height:330px;padding:30px;text-align:center">'
                  f'<div class="ctr" style="height:130px">{icon(ic, 100, "#FF5C61", 1.4)}</div><div style="font:700 28px/1.25 Inter;margin-top:20px">{t}</div></div>')
    inner += f'<div class="src">{SRC_DECK}</div>'
    S.panel("impl", a, b, inner)
    S.F("#s2-ik", a + 0.2); S.F("#s2-it", wt("hs10", "five"))
    for k, (_, _, kw) in enumerate(imps):
        S.P(f"#s2-i{k}", wt("hs10", kw), 0.7); S.sfx(wt("hs10", kw), "pop.mp3", 0.22)

    # ---- strong candidate
    a, b = bt("hs11") - 0.1, bt("q1a") - 0.3
    inner = ('<div class="abs ctr" style="left:0;top:300px;width:1920px;gap:40px">'
             f'<div class="card cardg ctr col" id="s2-c1" style="position:relative;width:520px;height:300px">{icon("check", 90, "#2BD46A", 2)}<div class="h3" style="margin-top:20px">Mature technology</div></div>'
             '<div class="h0" id="s2-c2">+</div>'
             f'<div class="card cardr ctr col" id="s2-c3" style="position:relative;width:520px;height:300px">{icon("alert", 90, "#FF5C61", 1.6)}<div class="h3" style="margin-top:20px">Real pain points</div></div></div>'
             '<div class="abs ctr" style="left:0;top:700px;width:1920px"><div class="h2 g" id="s2-c4">= a strong candidate for digital transformation</div></div>')
    S.panel("cand", a, b, inner)
    S.P("#s2-c1", wt("hs11", "technology"), 0.7); S.F("#s2-c2", wt("hs11", "and", 0), 0.3, 0); S.P("#s2-c3", wt("hs11", "pain"), 0.7)
    S.F("#s2-c4", wt("hs11", "strong"))
    S.quiz(1, "q1a", "q1b", "What is the biggest challenge in traditional land data collection?",
           ["Too many GIS layers to manage", "Slow, manual, paper-based work that weakens data integrity",
            "Not enough land parcels to inspect", "Too much automation in the field"], 1)


def stage_strip(S, active_list, a, b):
    """compact 6-stage strip at top; returns inner html"""
    names = ["Planning & Preparation", "Site Inspection", "Data Collection", "Data Verification", "Reporting", "Data Management"]
    h = ""
    for k, n in enumerate(names):
        x = 96 + k * 292
        h += (f'<div class="node" id="{S.id}-st{k}" style="left:{x}px;top:140px;width:272px;height:92px;font-size:20px;flex-direction:row;gap:12px">'
              f'<span style="font:800 30px Montserrat;color:#2BD46A">{k + 1}</span><span>{n}</span></div>')
    return h


def s3(S):
    S.chapter("I", "Internal Audit", "What is the workflow today, who does what, and which tools are used?", bend("ia1") + 0.3)
    # ---- ia2 six stages drawn as a flow
    a, b = bt("ia2") - 0.1, bt("ia3") - 0.1
    names = [("Planning &amp; Preparation", "Desktop Study · Plan &amp; Navigation", "planning"), ("Site Inspection", "Site Data Collection", "site"),
             ("Data Collection", "Site Data Collection", "data"), ("Data Verification", "Quality Control", "verification"),
             ("Reporting", "Reporting", "reporting"), ("Data Management", "Dashboarding", "management")]
    inner = ('<div class="abs ctr col" style="left:0;top:170px;width:1920px"><div class="kick" id="s3-sk">Land Health Assessment workflow</div>'
             '<div class="h1" id="s3-stt" style="margin-top:14px">Six stages</div></div>'
             '<svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="s3-sl" class="stroke" pathLength="1" d="M200 560 H1720" stroke="#2BD46A" stroke-width="4"/></svg>')
    for k, (n, tnb, kw) in enumerate(names):
        x = 100 + k * 290
        inner += (f'<div class="abs ctr col" id="s3-s{k}" style="left:{x}px;top:470px;width:250px">'
                  f'<div class="ctr" style="width:180px;height:180px;border-radius:50%;background:#0D2648;border:3px solid #2BD46A;font:800 72px Montserrat;color:#2BD46A">{k + 1}</div>'
                  f'<div style="font:700 26px/1.2 Inter;margin-top:22px">{n}</div><div class="sm" style="margin-top:10px;font-size:18px">TNB term: {tnb}</div></div>')
    S.panel("six", a, b, inner)
    S.F("#s3-sk", a + 0.1); S.F("#s3-stt", wt("ia2", "six"))
    S.D("#s3-sl", wt("ia2", "planning"), 3.2)
    for k, (_, _, kw) in enumerate(names):
        S.P(f"#s3-s{k}", wt("ia2", kw, 0 if kw != "data" else 0), 0.6); S.sfx(wt("ia2", kw), "pop.mp3", 0.2)

    # ---- ia3..ia9 stage walk-through with real footage
    a, b = bt("ia3") - 0.1, bt("ia10") - 0.1
    inner = stage_strip(S, None, a, b)
    texts = [
        ("ia3", 0, "Planning &amp; preparation", ["Controlled master list (nationwide)", "Check locations &amp; documents on TNB GIS", "Assign work packages to field crews"], ["master", "checks", "assigns"]),
        ("ia4", 0, "Desktop study &amp; route", ["GIS layers &amp; cadastral maps", "Satellite / drone imagery", "Cost-effective route plan"], ["gis", "satellite", "route"]),
        ("ia5", 1, "Site inspection", ["Navigate to TNB land", "Physical inspection of each parcel", "Against a checklist"], ["navigate", "physically", "checklist"]),
        ("ia6", 2, "Data collection", ["Record locations", "Photos · drone images · videos", "Interview occupants (if necessary)"], ["record", "photos", "interview"]),
        ("ia7", 3, "Data verification", ["Quality control (QAQC)", "Outcome follows TNB's standard", "Identify gaps for improvement"], ["quality", "standard", "gaps"]),
        ("ia8", 4, "Reporting", ["Maps · photos · checklists", "Finalised LHA findings", "Pre-defined report template"], ["maps", "finalised", "template"]),
        ("ia9", 5, "Data management", ["Dashboard visualisation", "Summary reporting", "Live updates &amp; monitoring"], ["dashboard", "summary", "live"]),
    ]
    for j, (bid, st, title, bullets, kws) in enumerate(texts):
        tid = f"s3-w{j}"
        inner += (f'<div class="abs" id="{tid}" style="left:110px;top:330px;width:700px">'
                  f'<div class="kick">Stage {st + 1}</div><div class="h2" style="margin-top:14px">{title}</div>')
        for q, bl in enumerate(bullets):
            inner += f'<div class="row" id="{tid}b{q}" style="gap:18px;margin-top:{34 if q == 0 else 20}px"><span class="ib" style="width:44px;height:44px;border-radius:12px;flex:none">{icon("check", 26, "#2BD46A", 2.4)}</span><span class="bd" style="color:#fff">{bl}</span></div>'
        inner += '</div>'
    inner += f'<div class="src">{SRC_DECK} · stage names grouped by the team</div>'
    S.panel("walk", a, b, inner)
    S.F("#s3-st0", a, 0.4, -10)
    for k in range(1, 6):
        S.F(f"#s3-st{k}", a + 0.08 * k, 0.4, -10)
    prev_st = None
    for j, (bid, st, title, bullets, kws) in enumerate(texts):
        t0 = bt(bid) - 0.05
        t1 = (bt(texts[j + 1][0]) - 0.1) if j < len(texts) - 1 else b
        S.F(f"#s3-w{j}", t0, 0.5, 20)
        S.X(f"#s3-w{j}", t1 - 0.35, 0.3)
        for q, kw in enumerate(kws):
            S.F(f"#s3-w{j}b{q}", wt(bid, kw), 0.45, 0, -24)
        if st != prev_st:
            S.SET(f"#s3-st{st}", t0, {"className": "node on"})
            if prev_st is not None:
                S.SET(f"#s3-st{prev_st}", t0, {"className": "node"})
            S.sfx(t0, "click.mp3", 0.25)
            prev_st = st
    S.SET("#s3-st5", b - 0.2, {"className": "node"})
    # footage per stage (right side)
    box = (880, 300, 940, 529)
    plan = [("wf_assign", bt("ia3") - 0.1, wt("ia3", "checks") - 0.1, 0),
            ("wf_present", wt("ia3", "checks") - 0.1, bt("ia4") - 0.1, 0),
            ("wf_route", bt("ia4") - 0.1, bt("ia5") - 0.1, 0),
            ("wf_field", bt("ia5") - 0.1, bt("ia6") - 0.1, 0),
            ("wf_capture", bt("ia6") - 0.1, wt("ia6", "if") - 0.1, 0),
            ("wf_checklist", wt("ia6", "if") - 0.1, bt("ia7") - 0.1, 0),
            ("wf_qa", bt("ia7") - 0.1, bt("ia8") - 0.1, 0),
            ("web_reports", bt("ia8") - 0.1, bt("ia9") - 0.1, 0),
            ("wf_dash", bt("ia9") - 0.1, b, 0)]
    for src, t0, t1, ms in plan:
        clipdur = {"wf_assign": 4.1, "wf_present": 4.1, "wf_route": 4.2, "wf_field": 3.1, "wf_capture": 5.9,
                   "wf_checklist": 6.8, "wf_qa": 3.9, "web_reports": 2.7, "wf_dash": 4.0}[src]
        span = t1 - t0
        rate = round(min(1.0, max(0.35, clipdur / span)), 3)  # slow down to fill, never freeze
        S.video(src, t0, t1, box, rate=rate)
        S.sfx(t0, "whoosh-short.mp3", 0.12)

    # ---- roles
    a, b = bt("ia10") - 0.1, bt("ia11") - 0.1
    roles = [("user", "Office users", "Assign &amp; review work", "office"), ("users", "Field crews", "Collect data on site", "field"),
             ("shield", "QA reviewers", "Quality assurance", "reviewers")]
    inner = '<div class="abs ctr col" style="left:0;top:170px;width:1920px"><div class="kick" id="s3-rk">Roles &amp; people</div><div class="h1" id="s3-rt" style="margin-top:14px">Who does what</div></div>'
    for k, (ic, t, s, kw) in enumerate(roles):
        x = 230 + k * 520
        inner += (f'<div class="card ctr col" id="s3-r{k}" style="left:{x}px;top:410px;width:460px;height:360px">'
                  f'<div class="ib" style="width:150px;height:150px;border-radius:50%">{icon(ic, 84, "#2BD46A", 1.4)}</div>'
                  f'<div class="h3" style="margin-top:26px">{t}</div><div class="bd" style="margin-top:8px">{s}</div></div>')
    S.panel("roles", a, b, inner)
    S.F("#s3-rk", a + 0.1); S.F("#s3-rt", a + 0.3)
    for k, (*_, kw) in enumerate(roles):
        S.P(f"#s3-r{k}", wt("ia10", kw), 0.7); S.sfx(wt("ia10", kw), "pop.mp3", 0.2)

    # ---- audit verdict
    a, b = bt("ia11") - 0.1, S.dur
    inner = ('<div class="card cardg" id="s3-a1" style="left:140px;top:250px;width:760px;height:500px;padding:44px">'
             f'<div class="kick">Strength</div>{icon("check", 110, "#2BD46A", 2)}<div class="h2" style="margin-top:20px">Most LHA stages are already digital</div><div class="bd" style="margin-top:14px">since MoWA was introduced</div></div>'
             '<div class="abs" style="left:1000px;top:250px;width:800px"><div class="kick a" id="s3-a2" style="color:#FFB547">Where to look next</div>')
    for k, (t, kw) in enumerate([("How well do the systems connect?", "connect"), ("How is data checked?", "checked"), ("How ready are people to use them?", "ready")]):
        inner += f'<div class="card carda" id="s3-a{k + 3}" style="position:relative;margin-top:24px;padding:28px 32px;font:700 32px Inter">{t}</div>'
    inner += '</div>'
    S.panel("verdict", a, b, inner)
    S.F("#s3-a1", wt("ia11", "strength")); S.sfx(wt("ia11", "strength"), "pop.mp3", 0.25)
    S.F("#s3-a2", wt("ia11", "next"))
    for k, kw in enumerate(["connect", "checked", "ready"]):
        S.F(f"#s3-a{k + 3}", wt("ia11", kw), 0.5, 0, 40); S.sfx(wt("ia11", kw), "click-soft.mp3", 0.25)


def s4(S):
    # ---- two systems
    a, b = 0.2, bt("es2") - 0.1
    inner = ('<div class="abs ctr col" style="left:0;top:170px;width:1920px"><div class="kick" id="s4-tk">Existing digital systems</div><div class="h1" id="s4-tt" style="margin-top:14px">Two systems selected</div></div>'
             '<div class="card cardg ctr col" id="s4-t1" style="left:300px;top:420px;width:600px;height:360px"><div class="h0" style="font-size:96px">MoWA</div><div class="bd">Mobile and Web Application</div><div class="chip" style="margin-top:20px">Esri · ArcGIS</div></div>'
             '<div class="card ctr col" id="s4-t2" style="left:1020px;top:420px;width:600px;height:360px"><div class="h0" style="font-size:96px">SmartView</div><div class="bd">TNB GIS core view (Lite Editor)</div><div class="chip" style="margin-top:20px">Smallworld side</div></div>')
    S.panel("two", a, b, inner)
    S.F("#s4-tk", 0.4); S.F("#s4-tt", 0.6)
    S.FT("#s4-t1", wt("es1", "two") , {"opacity": 0, "x": -80}, {"opacity": 1, "x": 0}, 0.6)
    S.FT("#s4-t2", wt("es1", "two") + 0.25, {"opacity": 0, "x": 80}, {"opacity": 1, "x": 0}, 0.6)
    S.sfx(wt("es1", "two"), "whoosh.mp3", 0.25)

    # ---- architecture (Esri side now, Smallworld side at es9)
    def arch_inner(pref):
        return (f'<div class="card" id="{pref}E" style="left:820px;top:250px;width:1000px;height:560px;border-style:dashed;border-color:rgba(92,200,240,.5)"></div>'
                f'<div class="kick c" style="position:absolute;left:850px;top:270px;color:#5CC8F0" id="{pref}Ek">Esri environment · LMU</div>'
                f'<div class="node" id="{pref}n1" style="left:860px;top:430px;width:260px;height:180px">{icon("db", 56, "#5CC8F0", 1.5)}<div style="margin-top:10px">ArcGIS Server<br><span class="sm">geodatabase</span></div></div>'
                f'<div class="node" id="{pref}n2" style="left:1190px;top:330px;width:260px;height:160px">{icon("globe", 50, "#2BD46A", 1.5)}<div style="margin-top:8px">MoWA Web app</div></div>'
                f'<div class="node" id="{pref}n3" style="left:1520px;top:330px;width:260px;height:160px">{icon("tablet", 50, "#2BD46A", 1.5)}<div style="margin-top:8px">MoWA Mobile app</div></div>'
                f'<div class="node" id="{pref}n4" style="left:1520px;top:600px;width:260px;height:160px">{icon("users", 50, "#fff", 1.5)}<div style="margin-top:8px">Field data collection</div></div>'
                f'<div class="card" id="{pref}S" style="left:96px;top:250px;width:640px;height:560px;border-style:dashed;border-color:rgba(255,181,71,.55)"></div>'
                f'<div class="kick" style="position:absolute;left:126px;top:270px;color:#FFB547" id="{pref}Sk">Smallworld · TNB GIS core</div>'
                f'<div class="node" id="{pref}n5" style="left:440px;top:430px;width:260px;height:180px">{icon("db", 56, "#FFB547", 1.5)}<div style="margin-top:10px">TNB GIS Core<br><span class="sm">VMDS</span></div></div>'
                f'<div class="node" id="{pref}n6" style="left:126px;top:330px;width:270px;height:180px;border-style:dashed;border-color:#FFB547">{icon("eye", 56, "#FFB547", 1.5)}<div style="margin-top:10px">SmartView /<br>Lite Editor</div></div>'
                f'<div class="node" id="{pref}n7" style="left:126px;top:600px;width:270px;height:150px">{icon("link", 46, "#fff", 1.5)}<div style="margin-top:8px;font-size:20px">Downstream GIS systems</div></div>'
                f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
                f'<path id="{pref}l1" class="stroke" pathLength="1" d="M1120 500 C1150 480,1160 420,1190 410" stroke="#5CC8F0" stroke-width="3"/>'
                f'<path id="{pref}l2" class="stroke" pathLength="1" d="M1450 410 H1520" stroke="#2BD46A" stroke-width="3"/>'
                f'<path id="{pref}l3" class="stroke" pathLength="1" d="M1650 600 V490" stroke="#2BD46A" stroke-width="3"/>'
                f'<path id="{pref}l4" class="stroke" pathLength="1" d="M860 500 H700" stroke="#FFB547" stroke-width="3"/>'
                f'<path id="{pref}l5" class="stroke" pathLength="1" d="M440 480 H396" stroke="#FFB547" stroke-width="3"/>'
                f'<path id="{pref}l6" class="stroke" pathLength="1" d="M440 560 C410 600,420 650,396 670" stroke="#FFB547" stroke-width="3"/></svg>'
                f'<div class="sm" id="{pref}lb1" style="position:absolute;left:712px;top:450px;width:150px;font-size:17px;text-align:center">existing shapefile data ⇄ reports</div>'
                f'<div class="src">Architecture redrawn from: LMU-PSD, "LHA by LMU MoWA (GIS Database Oriented)", project briefing</div>')

    a, b = bt("es2") - 0.1, bt("es3") - 0.1
    inner = ('<div class="abs" style="left:96px;top:300px;width:660px"><div class="kick" id="s4-ak">System 1</div><div class="h1" id="s4-at" style="margin-top:14px">LMU-MoWA</div>'
             '<div class="bd" id="s4-as" style="margin-top:16px">Built with Esri technology on ArcGIS Server, connected to TNB\'s existing spatial database.</div></div>'
             + arch_inner("s4-x"))
    S.panel("arch", a, b, inner)
    for sel in ["s4-xS", "s4-xSk", "s4-xn5", "s4-xn6", "s4-xn7", "s4-xl4", "s4-xl5", "s4-xl6", "s4-xlb1"]:
        S.SET(f"#{sel}", a, {"opacity": 0})
    S.F("#s4-ak", a + 0.2); S.F("#s4-at", wt("es2", "lmu")); S.F("#s4-as", wt("es2", "developed"))
    S.F("#s4-xE", wt("es2", "esri"), 0.5, 0); S.F("#s4-xEk", wt("es2", "esri"))
    S.P("#s4-xn1", wt("es2", "arcgis"), 0.7); S.sfx(wt("es2", "arcgis"), "pop.mp3", 0.2)
    S.P("#s4-xn2", wt("es2", "mobile"), 0.7); S.P("#s4-xn3", wt("es2", "web"), 0.7)
    S.D("#s4-xl1", wt("es2", "web") + 0.3, 0.6); S.D("#s4-xl2", wt("es2", "web") + 0.5, 0.6)
    S.P("#s4-xn4", wt("es2", "connected"), 0.7); S.D("#s4-xl3", wt("es2", "connected") + 0.3, 0.6)

    # ---- web app with real footage
    a, b = bt("es3") - 0.1, bt("es6") - 0.1
    feats = [("es3", "dash", "Dashboard", "visual summary of LHA progress", "dashboard"),
             ("es4", "map", "Work packages", "select · query · assign · review", "select"),
             ("es4", "route", "Assign new package", "allocate to field crews", "allocate"),
             ("es5", "users", "User management", "accounts &amp; access", "user"),
             ("es5", "doc", "Auto reports", "standard templates", "generates")]
    inner = '<div class="abs" style="left:110px;top:170px"><div class="kick" id="s4-wk">MoWA · Web application (office)</div></div>'
    for k, (bid, ic, t, s, kw) in enumerate(feats):
        inner += (f'<div class="row" id="s4-wf{k}" style="position:absolute;left:110px;top:{250 + k * 112}px;gap:20px">'
                  f'<div class="ib" style="width:84px;height:84px;flex:none">{icon(ic, 46, "#2BD46A", 1.6)}</div>'
                  f'<div><div style="font:700 30px Inter">{t}</div><div class="sm">{s}</div></div></div>')
    S.panel("web", a, b, inner)
    S.F("#s4-wk", a + 0.1)
    for k, (bid, *_r, kw) in enumerate(feats):
        S.F(f"#s4-wf{k}", wt(bid, kw), 0.5, 0, -30); S.sfx(wt(bid, kw), "click-soft.mp3", 0.25)
    box = (760, 230, 1060, 596)
    plan = [("web_intro", a, bt("es3") + 1.6), ("web_dash", bt("es3") + 1.6, bt("es4") - 0.1),
            ("web_pkg", bt("es4") - 0.1, wt("es4", "allocate") - 0.2), ("web_assign", wt("es4", "allocate") - 0.2, bt("es5") - 0.1),
            ("web_users", bt("es5") - 0.1, wt("es5", "generates") - 0.2), ("web_reports", wt("es5", "generates") - 0.2, b)]
    dmap = {"web_intro": 3.6, "web_dash": 6.5, "web_pkg": 4.5, "web_assign": 3.5, "web_users": 2.6, "web_reports": 2.7}
    for src, t0, t1 in plan:
        S.video(src, t0, t1, box, rate=round(min(1.0, max(0.35, dmap[src] / (t1 - t0))), 3))

    # ---- mobile app with real footage
    a, b = bt("es6") - 0.1, bt("es8") - 0.1
    feats = [("es6", "map", "TNB land GIS map", "assigned parcels outlined", "gis"),
             ("es7", "nav", "Navigation", "helps crews reach the site", "navigation"),
             ("es7", "form", "Digital checklist", "replaces the paper form", "digital"),
             ("es7", "lock", "Audit trail", "user log-in history", "audit")]
    inner = '<div class="abs" style="left:110px;top:170px"><div class="kick" id="s4-mk">MoWA · Mobile application (field)</div></div>'
    for k, (bid, ic, t, s, kw) in enumerate(feats):
        inner += (f'<div class="row" id="s4-mf{k}" style="position:absolute;left:110px;top:{270 + k * 130}px;gap:20px">'
                  f'<div class="ib" style="width:90px;height:90px;flex:none">{icon(ic, 50, "#2BD46A", 1.6)}</div>'
                  f'<div><div style="font:700 32px Inter">{t}</div><div class="sm">{s}</div></div></div>')
    S.panel("mob", a, b, inner)
    S.F("#s4-mk", a + 0.1)
    for k, (bid, *_r, kw) in enumerate(feats):
        S.F(f"#s4-mf{k}", wt(bid, kw), 0.5, 0, -30); S.sfx(wt(bid, kw), "click-soft.mp3", 0.25)
    plan = [("mob_map", a, wt("es6", "each")), ("mob_zoom", wt("es6", "each"), bt("es7") - 0.1),
            ("mob_nav", bt("es7") - 0.1, wt("es7", "digital") - 0.1), ("mob_check", wt("es7", "digital") - 0.1, wt("es7", "audit") - 0.1),
            ("mob_audit", wt("es7", "audit") - 0.1, b)]
    dmap = {"mob_map": 3.3, "mob_zoom": 6.4, "mob_nav": 3.5, "mob_check": 4.0, "mob_audit": 3.0}
    for src, t0, t1 in plan:
        S.video(src, t0, t1, box, rate=round(min(1.0, max(0.35, dmap[src] / (t1 - t0))), 3))

    # ---- offline sync
    a, b = bt("es8") - 0.1, bt("es9") - 0.1
    inner = ('<div class="abs ctr col" style="left:0;top:170px;width:1920px"><div class="kick" id="s4-ok">Reported in the project briefing</div><div class="h1" id="s4-ot" style="margin-top:14px">Works offline, syncs later</div></div>'
             f'<div class="node" id="s4-o1" style="left:240px;top:450px;width:340px;height:260px">{icon("tablet", 90, "#2BD46A", 1.3)}<div style="margin-top:14px">Field form</div></div>'
             f'<div class="abs ctr col" id="s4-o2" style="left:700px;top:470px;width:520px">{icon("wifioff", 90, "#FFB547", 1.5)}<div class="h3 a" style="margin-top:16px">No signal · records queued</div>'
             '<div class="row" style="gap:12px;margin-top:20px"><span class="chip" id="s4-oq1">#1</span><span class="chip" id="s4-oq2">#2</span><span class="chip" id="s4-oq3">#3</span></div></div>'
             f'<div class="node" id="s4-o3" style="left:1340px;top:450px;width:340px;height:260px">{icon("db", 90, "#5CC8F0", 1.3)}<div style="margin-top:14px">TNB GIS database</div></div>'
             f'<div class="abs ctr" id="s4-o4" style="left:700px;top:760px;width:520px"><span class="chip chipg">{icon("sync", 28, "#04210F", 2)}Connection back · synced</span></div>'
             '<div class="abs" style="left:0;top:820px;width:1920px;text-align:center"><span class="sm" id="s4-o5">Useful for rural substations, transmission corridors, remote sites</span></div>')
    S.panel("offline", a, b, inner)
    S.F("#s4-ok", a + 0.1); S.F("#s4-ot", wt("es8", "offline"))
    S.P("#s4-o1", wt("es8", "mobile"), 0.7); S.P("#s4-o3", wt("es8", "synchronise"), 0.7)
    S.F("#s4-o2", wt("es8", "offline"))
    for k in range(3):
        S.P(f"#s4-oq{k + 1}", wt("es8", "offline") + 0.4 + k * 0.25, 0.5)
    S.P("#s4-o4", wt("es8", "returns"), 0.7); S.sfx(wt("es8", "returns"), "notification.mp3", 0.2)
    S.F("#s4-o5", wt("es8", "matters"))

    # ---- SmartView in the architecture + conceptual window
    a, b = bt("es9") - 0.1, bt("es11") - 0.1
    inner = arch_inner("s4-y") + ('<div class="abs" style="left:96px;top:160px"><div class="kick a" id="s4-yk" style="color:#FFB547">System 2 · SmartView</div></div>'
                                  '<div class="abs ctr" id="s4-yc" style="left:96px;top:190px;width:1724px;height:680px;background:rgba(3,11,24,.82);border-radius:24px">'
                                  '<div class="card" style="position:relative;width:1100px;height:520px;overflow:hidden;border-color:#FFB547">'
                                  '<div style="height:56px;background:#1B2B44;display:flex;align-items:center;padding-left:22px;gap:10px"><span style="width:14px;height:14px;border-radius:50%;background:#FF5C61"></span><span style="width:14px;height:14px;border-radius:50%;background:#FFB547"></span><span style="width:14px;height:14px;border-radius:50%;background:#2BD46A"></span><span class="sm" style="margin-left:16px">GIS core viewer · conceptual</span></div>'
                                  '<svg width="1100" height="464" viewBox="0 0 1100 464"><rect width="1100" height="464" fill="#0E2036"/>'
                                  '<path d="M0 300 C200 260 380 360 560 300 S900 220 1100 280" stroke="#2C4A6E" stroke-width="18" fill="none"/>'
                                  '<polygon points="180,120 420,90 460,250 210,280" fill="rgba(43,212,106,.18)" stroke="#2BD46A" stroke-width="3"/>'
                                  '<polygon points="560,110 820,140 790,300 540,270" fill="rgba(43,212,106,.18)" stroke="#2BD46A" stroke-width="3"/>'
                                  '<polygon points="660,190 760,200 750,270 650,255" fill="rgba(255,92,97,.3)" stroke="#FF5C61" stroke-width="3" stroke-dasharray="8 6"/>'
                                  '<rect x="830" y="40" width="240" height="150" rx="10" fill="#14304F"/><text x="850" y="80" fill="#fff" font-family="Inter" font-size="20" font-weight="700">LHA report details</text>'
                                  '<rect x="850" y="100" width="190" height="10" rx="5" fill="#2C4A6E"/><rect x="850" y="125" width="150" height="10" rx="5" fill="#2C4A6E"/><rect x="850" y="150" width="170" height="10" rx="5" fill="#2C4A6E"/></svg></div>'
                                  '<div class="abs" style="left:1300px;top:240px;width:380px;transform:rotate(-8deg);border:4px solid #FFB547;border-radius:14px;padding:18px 22px;color:#FFB547;font:800 30px/1.15 Montserrat;text-align:center">CONCEPTUAL ILLUSTRATION<div style="font:600 18px Inter;margin-top:8px">not an actual SmartView screenshot</div></div></div>')
    S.panel("sv", a, b, inner)
    S.F("#s4-yk", a + 0.1)
    S.SET("#s4-yc", a, {"opacity": 0})
    S.F("#s4-yS", wt("es9", "smallworld"), 0.5, 0); S.F("#s4-ySk", wt("es9", "smallworld"))
    S.P("#s4-yn6", wt("es9", "smartview", 1), 0.7); S.sfx(wt("es9", "smartview", 1), "pop.mp3", 0.25)
    S.TO("#s4-yn6", wt("es9", "lite"), {"boxShadow": "0 0 0 10px rgba(255,181,71,.25)"}, 0.4)
    S.P("#s4-yn5", wt("es9", "core"), 0.7)
    S.D("#s4-yl4", wt("es9", "passed"), 0.8); S.F("#s4-ylb1", wt("es9", "passed"))
    S.P("#s4-yn7", wt("es9", "downstream"), 0.7); S.D("#s4-yl6", wt("es9", "downstream") + 0.2, 0.6)
    S.D("#s4-yl5", wt("es9", "viewed"), 0.6)
    S.F("#s4-yc", bt("es10") - 0.1, 0.6, 0); S.sfx(bt("es10"), "whoosh-short.mp3", 0.2)

    # ---- results 1: 83%
    a, b = bt("es11") - 0.1, bt("es12") - 0.1
    inner = ('<div class="abs ctr col" style="left:0;top:160px;width:1920px"><div class="kick" id="s4-rk">Reported results · LHA end-to-end process time</div></div>'
             '<svg class="abs" style="left:640px;top:250px" width="640" height="560" viewBox="0 0 640 560">'
             '<circle cx="320" cy="280" r="230" stroke="#1D3A63" stroke-width="44" fill="none"/>'
             '<circle id="s4-rr" class="stroke" pathLength="1" cx="320" cy="280" r="230" stroke="#2BD46A" stroke-width="44" transform="rotate(-90 320 280)"/></svg>'
             '<div class="abs ctr col" style="left:640px;top:250px;width:640px;height:560px"><div id="s4-rn" style="font:900 150px/1 Montserrat">0%</div><div class="h3">time reduction</div></div>'
             '<div class="card" id="s4-r1" style="left:150px;top:380px;width:420px;height:260px;padding:34px;text-align:center"><div class="kick a" style="color:#FFB547">Before MoWA</div><div style="font:900 110px/1.1 Montserrat">4.9<span style="font-size:48px"> h</span></div></div>'
             '<div class="card cardg" id="s4-r2" style="left:1350px;top:380px;width:420px;height:260px;padding:34px;text-align:center"><div class="kick">With MoWA</div><div style="font:900 110px/1.1 Montserrat" class="g">0.84<span style="font-size:48px"> h</span></div></div>'
             '<div class="abs ctr" style="left:0;top:830px;width:1920px;gap:20px"><span class="chip" id="s4-r3">TT11/TT12: 1.5 h → 0.16 h (90%)</span><span class="chip" id="s4-r4">TT09/TT10: 3.4 h → 0.68 h (80%)</span></div>'
             f'<div class="src" style="bottom:150px">{SRC_DECK}</div>')
    S.panel("res1", a, b, inner)
    S.F("#s4-rk", a + 0.1)
    t = wt("es11", "eighty")
    S.FT("#s4-rr", t - 0.2, {"strokeDashoffset": 1}, {"strokeDashoffset": 0.17}, 1.6, "power2.out")
    S.C("#s4-rn", 0, 83, t - 0.2, 1.6, 0, "", "%")
    S.sfx(t + 1.3, "impact-bass-2.mp3", 0.3)
    S.P("#s4-r1", wt("es11", "four"), 0.8); S.P("#s4-r2", wt("es11", "zero"), 0.8)
    S.F("#s4-r3", wt("es11", "assessment"), 0.5); S.F("#s4-r4", wt("es11", "assessment") + 0.3, 0.5)

    # ---- results 2: pages + parcels
    a, b = bt("es12") - 0.1, bt("q2a") - 0.3
    inner = ('<div class="card" id="s4-p1" style="left:140px;top:220px;width:780px;height:560px;padding:44px">'
             f'<div class="kick">Zero printing policy</div><div class="row" style="gap:24px;margin-top:30px">{icon("paper", 90, "#2BD46A", 1.3)}<div id="s4-pn" style="font:900 120px/1 Montserrat">0</div></div>'
             '<div class="h3" style="margin-top:16px">pages saved</div><div class="bd" style="margin-top:10px">FY2024 (Aug–Dec) + FY2025 (Jan–Aug)</div>'
             '<div class="sm" style="margin-top:20px">Briefing also reports RM143,862 OPEX reduction and 975 kg CO₂e</div></div>'
             '<div class="card" id="s4-p2" style="left:1000px;top:220px;width:780px;height:560px;padding:44px">'
             '<div class="kick">Parcels assessed per year (average)</div>'
             '<div class="row" style="margin-top:44px;gap:20px;align-items:flex-end;height:340px">'
             '<div class="col" style="align-items:center;width:220px"><div id="s4-pv1" style="font:800 44px Montserrat;color:#FFB547">2,500</div><div id="s4-pb1" style="width:150px;height:79px;background:#FFB547;border-radius:12px 12px 0 0;margin-top:10px;transform-origin:bottom"></div><div class="sm" style="margin-top:10px">Manual</div></div>'
             '<div class="col" style="align-items:center;width:220px"><div id="s4-pv2" style="font:800 44px Montserrat" class="g">7,000</div><div id="s4-pb2" style="width:150px;height:220px;background:#2BD46A;border-radius:12px 12px 0 0;margin-top:10px;transform-origin:bottom"></div><div class="sm" style="margin-top:10px">With MoWA</div></div>'
             '<div class="col" style="margin-left:30px"><div class="h0 g" id="s4-px" style="font-size:96px">2.5×</div><div class="sm">faster delivery<br>(21,755 parcels)</div></div></div></div>'
             f'<div class="src" style="bottom:150px">{SRC_DECK}</div>')
    S.panel("res2", a, b, inner)
    S.F("#s4-p1", wt("es12", "zero")); S.C("#s4-pn", 0, 212025, wt("es12", "saved"), 1.8, 0)
    S.F("#s4-p2", wt("es12", "increase"))
    S.FT("#s4-pb1", wt("es12", "two", 1), {"scaleY": 0}, {"scaleY": 1}, 0.8); S.F("#s4-pv1", wt("es12", "two", 1))
    S.FT("#s4-pb2", wt("es12", "seven"), {"scaleY": 0}, {"scaleY": 1}, 0.9); S.F("#s4-pv2", wt("es12", "seven"))
    S.P("#s4-px", wt("es12", "parcels") + 0.4, 0.6); S.sfx(wt("es12", "parcels") + 0.4, "pop.mp3", 0.3)
    S.quiz(2, "q2a", "q2b", "Which digital systems are selected in the TNB case study?",
           ["SAP and Microsoft Excel", "Google Maps and WhatsApp", "MoWA and SmartView", "AutoCAD and Microsoft Word"], 2)


PROPS = [("nm3", "form", "Standardised digital inspection forms", "one controlled form library"),
         ("nm4", "link", "Improved data integration", "scheduled Esri ⇄ Smallworld sync"),
         ("nm5", "pin", "GPS coordinate recording", "accuracy stored · weak-signal warning"),
         ("nm6", "camera", "Digital photo attachment", "linked to parcel + checklist item"),
         ("nm7", "check", "Automated data validation", "errors caught in the field"),
         ("nm8", "db", "Centralised data management", "one governed environment")]


def s5(S):
    S.chapter("N", "New Model Generation", "PROPOSED DIGITAL IMPROVEMENTS · a proposal by our group", bend("nm1") + 0.3)
    S.html.append('<div class="prop" id="s5-prop">PROPOSED DIGITAL IMPROVEMENTS</div>')
    S.FT("#s5-prop", bend("nm1"), {"opacity": 0}, {"opacity": 1}, 0.5)
    # ---- nm2
    a, b = bt("nm2") - 0.1, bt("nm3") - 0.1
    inner = ('<div class="abs ctr" style="left:0;top:300px;width:1920px;gap:50px">'
             f'<div class="card cardg ctr col" id="s5-a1" style="position:relative;width:440px;height:300px">{icon("check", 90, "#2BD46A", 2)}<div class="h3" style="margin-top:16px">Workflow digitised</div><div class="sm">today, with MoWA</div></div>'
             '<div class="h0 g" id="s5-a2">→</div>'
             '<div class="col" style="gap:20px">'
             '<span class="chip" id="s5-a3" style="font-size:36px;padding:20px 34px">Smarter data</span>'
             '<span class="chip" id="s5-a4" style="font-size:36px;padding:20px 34px">More connected</span>'
             '<span class="chip" id="s5-a5" style="font-size:36px;padding:20px 34px">Easier to trust</span></div></div>')
    S.panel("next", a, b, inner)
    S.P("#s5-a1", wt("nm2", "mowa"), 0.7); S.F("#s5-a2", wt("nm2", "next"), 0.4, 0, -30)
    for k, kw in enumerate(["smarter", "connected", "trust"]):
        S.F(f"#s5-a{k + 3}", wt("nm2", kw), 0.45, 0, 40); S.sfx(wt("nm2", kw), "pop.mp3", 0.22)
    # ---- six proposals: grid fills; active one large with illustration
    a, b = bt("nm3") - 0.1, bt("nm9") - 0.1
    inner = ""
    for k, (bid, ic, t, s) in enumerate(PROPS):
        x, y = 96 + (k % 2) * 380, 210 + (k // 2) * 205
        inner += (f'<div class="card" id="s5-g{k}" style="left:{x}px;top:{y}px;width:360px;height:185px;padding:22px">'
                  f'<div class="row" style="gap:14px"><div style="font:800 40px Montserrat;color:#FFB547">{k + 1}</div>{icon(ic, 42, "#2BD46A", 1.6)}</div>'
                  f'<div style="font:700 23px/1.22 Inter;margin-top:12px">{t}</div></div>')
    illus = {
        0: ('<rect x="60" y="30" width="380" height="440" rx="20" fill="#0D2648" stroke="#2BD46A" stroke-width="3"/>'
            '<text x="90" y="80" fill="#2BD46A" font-family="Inter" font-weight="800" font-size="22">LHA FORM · v1 (standard)</text>'
            + "".join(f'<text x="90" y="{140 + i * 70}" fill="#A9BCD6" font-family="Inter" font-size="20">{lab}</text><rect x="90" y="{152 + i * 70}" width="320" height="26" rx="6" fill="#14304F"/>'
                      for i, lab in enumerate(["Parcel ID *", "Land status *", "Encroachment type *", "Remarks", "Inspector *"]))),
        1: ('<rect x="20" y="170" width="170" height="160" rx="20" fill="#0D2648" stroke="#5CC8F0" stroke-width="3"/><text x="105" y="260" text-anchor="middle" fill="#5CC8F0" font-family="Inter" font-weight="800" font-size="26">Esri</text>'
            '<rect x="310" y="170" width="170" height="160" rx="20" fill="#0D2648" stroke="#FFB547" stroke-width="3"/><text x="395" y="252" text-anchor="middle" fill="#FFB547" font-family="Inter" font-weight="800" font-size="22">Smallworld</text><text x="395" y="282" text-anchor="middle" fill="#FFB547" font-family="Inter" font-size="18">GIS core</text>'
            '<path d="M200 225 H300" stroke="#2BD46A" stroke-width="5" marker-end="url(#s5-ar)"/><path d="M300 275 H200" stroke="#2BD46A" stroke-width="5" marker-end="url(#s5-ar)"/>'
            '<circle cx="250" cy="90" r="50" fill="none" stroke="#fff" stroke-width="4"/><path d="M250 60 V90 L272 104" stroke="#fff" stroke-width="4" fill="none"/><text x="250" y="400" text-anchor="middle" fill="#A9BCD6" font-family="Inter" font-size="22">scheduled · automated</text>'),
        2: ('<rect x="30" y="40" width="440" height="400" rx="20" fill="#0E2036"/><polygon points="90,110 380,90 420,380 120,400" fill="rgba(43,212,106,.15)" stroke="#2BD46A" stroke-width="3"/>'
            '<circle cx="250" cy="240" r="70" fill="rgba(92,200,240,.15)" stroke="#5CC8F0" stroke-width="3" stroke-dasharray="8 6"/><path d="M250 250 s-26-24-26-44a26 26 0 0152 0c0 20-26 44-26 44z" fill="#2BD46A"/>'
            '<text x="330" y="250" fill="#5CC8F0" font-family="Inter" font-weight="700" font-size="24">± 3 m</text><rect x="70" y="455" width="360" height="40" rx="10" fill="rgba(255,181,71,.15)" stroke="#FFB547"/><text x="250" y="482" text-anchor="middle" fill="#FFD08A" font-family="Inter" font-weight="700" font-size="19">warn if accuracy is too weak</text>'),
        3: ('<rect x="40" y="70" width="230" height="180" rx="14" fill="#14304F" stroke="#fff" stroke-width="3"/><path d="M60 230 L130 150 L180 200 L210 170 L250 230z" fill="#2C4A6E"/><circle cx="215" cy="115" r="18" fill="#FFB547"/>'
            '<text x="50" y="290" fill="#A9BCD6" font-family="Inter" font-size="19">3.1416 N, 101.6869 E · 10:42</text>'
            '<path d="M280 160 C330 160,330 110,370 110" stroke="#2BD46A" stroke-width="4" fill="none"/><path d="M280 170 C330 170,330 330,370 330" stroke="#2BD46A" stroke-width="4" fill="none"/>'
            '<rect x="370" y="70" width="110" height="80" rx="10" fill="#0D2648" stroke="#2BD46A" stroke-width="3"/><text x="425" y="118" text-anchor="middle" fill="#fff" font-family="Inter" font-size="18" font-weight="700">Parcel</text>'
            '<rect x="370" y="290" width="110" height="80" rx="10" fill="#0D2648" stroke="#2BD46A" stroke-width="3"/><text x="425" y="328" text-anchor="middle" fill="#fff" font-family="Inter" font-size="16" font-weight="700">Checklist</text><text x="425" y="350" text-anchor="middle" fill="#fff" font-family="Inter" font-size="16" font-weight="700">item 4</text>'
            '<text x="40" y="420" fill="#A9BCD6" font-family="Inter" font-size="18">(coordinates illustrative)</text>'),
        4: "".join(f'<rect x="60" y="{60 + i * 95}" width="380" height="72" rx="14" fill="#0D2648" stroke="#284A78" stroke-width="2"/><text x="90" y="{104 + i * 95}" fill="#fff" font-family="Inter" font-size="22" font-weight="600">{lab}</text>'
                   f'<g id="s5-v{i}"><circle cx="400" cy="{96 + i * 95}" r="20" fill="#FF5C61"/><path d="M392 {88 + i * 95} l16 16 M408 {88 + i * 95} l-16 16" stroke="#fff" stroke-width="4"/></g>'
                   f'<g id="s5-w{i}"><circle cx="400" cy="{96 + i * 95}" r="20" fill="#2BD46A"/><path d="M390 {96 + i * 95} l7 7 13-14" stroke="#04210F" stroke-width="4" fill="none"/></g>'
                   for i, lab in enumerate(["Required fields filled", "Photos attached", "Inside parcel boundary", "Valid date & inspector"])),
        5: ('<ellipse cx="250" cy="110" rx="150" ry="44" fill="#0D2648" stroke="#2BD46A" stroke-width="4"/><path d="M100 110 V330 c0 24 67 44 150 44 s150-20 150-44 V110" fill="#0D2648" stroke="#2BD46A" stroke-width="4"/>'
            '<path d="M100 220 c0 24 67 44 150 44 s150-20 150-44" fill="none" stroke="#2BD46A" stroke-width="4"/>'
            '<path d="M250 160 l60 22 v40 c0 36-26 62-60 76 -34-14-60-40-60-76 v-40z" fill="rgba(43,212,106,.2)" stroke="#fff" stroke-width="3"/>'
            '<text x="250" y="440" text-anchor="middle" fill="#A9BCD6" font-family="Inter" font-size="22">single version of every parcel record</text>'),
    }
    for k, (bid, ic, t, s) in enumerate(PROPS):
        inner += (f'<div class="abs" id="s5-big{k}" style="left:900px;top:190px;width:920px;height:680px">'
                  f'<div class="kick a" style="color:#FFB547">Proposal {k + 1} of 6 · conceptual</div><div class="h2" style="margin-top:12px">{t}</div><div class="bd">{s}</div>'
                  f'<svg style="margin-top:20px" width="500" height="500" viewBox="0 0 500 500"><defs><marker id="s5-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#2BD46A"/></marker></defs>{illus[k]}</svg></div>')
    S.panel("props", a, b, inner)
    for k, (bid, *_r) in enumerate(PROPS):
        t0 = bt(bid) - 0.05
        t1 = bt(PROPS[k + 1][0]) - 0.1 if k < 5 else b
        S.F(f"#s5-g{k}", t0, 0.5, 20); S.sfx(t0, "pop.mp3", 0.22)
        S.TO(f"#s5-g{k}", t0, {"borderColor": "#FFB547", "backgroundColor": "rgba(255,181,71,.10)"}, 0.3)
        if k < 5:
            S.TO(f"#s5-g{k}", t1, {"borderColor": "rgba(43,212,106,.55)", "backgroundColor": "rgba(43,212,106,.06)"}, 0.3)
        S.F(f"#s5-big{k}", t0 + 0.1, 0.55, 0, 40)
        if k < 5:
            S.X(f"#s5-big{k}", t1 - 0.35, 0.3)
    # validation ticks flip from X to check on nm7
    for i in range(4):
        S.SET(f"#s5-w{i}", bt("nm7"), {"opacity": 0})
        S.FT(f"#s5-v{i}", wt("nm7", "missing") + i * 0.35, {"opacity": 0, "scale": 0.4, "transformOrigin": "center"}, {"opacity": 1, "scale": 1}, 0.3, "back.out(3)")
        S.TO(f"#s5-v{i}", wt("nm7", "simple") + i * 0.3, {"opacity": 0}, 0.2)
        S.TO(f"#s5-w{i}", wt("nm7", "simple") + i * 0.3, {"opacity": 1}, 0.2)
        S.sfx(wt("nm7", "simple") + i * 0.3, "click-soft.mp3", 0.22)
    S.sfx(wt("nm7", "missing"), "error.mp3", 0.15)
    # ---- nm9 why these six: proposals -> audit questions
    a, b = bt("nm9") - 0.1, S.dur
    qs = [("How well do the systems connect?", "connect", [1, 5]), ("How is data checked?", "checked", [0, 2, 3, 4]),
          ("How ready are people to use them?", "ready", [0, 5])]
    inner = '<div class="abs" style="left:96px;top:190px"><div class="kick" id="s5-yk">Why these six?</div></div><svg class="abs" style="left:0;top:0" width="1920" height="1080">'
    for qi, (_, _, ps) in enumerate(qs):
        for pi in ps:
            inner += f'<path id="s5-yl{qi}{pi}" class="stroke" pathLength="1" d="M700 {290 + pi * 100} C900 {290 + pi * 100},960 {360 + qi * 200},1150 {360 + qi * 200}" stroke="rgba(43,212,106,.6)" stroke-width="3"/>'
    inner += '</svg>'
    for k, (bid, ic, t, sub) in enumerate(PROPS):
        inner += (f'<div class="card" id="s5-yp{k}" style="left:96px;top:{250 + k * 100}px;width:600px;height:80px;padding:0 22px;display:flex;align-items:center;gap:16px">'
                  f'<span style="font:800 30px Montserrat;color:#FFB547">{k + 1}</span>{icon(ic, 36, "#2BD46A", 1.6)}<span style="font:700 23px Inter">{t}</span></div>')
    for qi, (t, kw, _) in enumerate(qs):
        inner += f'<div class="card carda" id="s5-yq{qi}" style="left:1150px;top:{300 + qi * 200}px;width:670px;height:120px;padding:0 30px;display:flex;align-items:center;font:700 30px Inter">{t}</div>'
    inner += '<div class="abs sm" style="left:1150px;top:250px" id="s5-yqs">Questions from the Internal Audit</div>'
    S.panel("why", a, b, inner)
    S.F("#s5-yk", a + 0.1)
    for k in range(6):
        S.F(f"#s5-yp{k}", a + 0.2 + k * 0.1, 0.4, 0, -30)
    S.F("#s5-yqs", wt("nm9", "internal"))
    for qi, (t, kw, ps) in enumerate(qs):
        S.F(f"#s5-yq{qi}", wt("nm9", kw), 0.5, 0, 40); S.sfx(wt("nm9", kw), "pop.mp3", 0.22)
        for pi in ps:
            S.D(f"#s5-yl{qi}{pi}", wt("nm9", kw) + 0.1, 0.7)


FLOW = [("fw2", "user", "Field officer"), ("fw3", "tablet", "Mobile data collection"), ("fw4", "pin", "GPS &amp; GIS information"),
        ("fw5", "db", "Centralised data environment"), ("fw6", "check", "Data validation"), ("fw7", "eye", "Verification"),
        ("fw8", "doc", "Automated reporting"), ("fw9", "dash", "Management dashboard")]


def s6(S):
    S.html.append('<div class="prop" id="s6-prop">PROPOSED FUTURE WORKFLOW</div>')
    S.FT("#s6-prop", 0.3, {"opacity": 0}, {"opacity": 1}, 0.5)
    a, b = 0.2, bt("fw10") - 0.1
    # snake layout: row1 L->R (4), row2 R->L (4)
    pos = []
    for k in range(8):
        r = k // 4
        c = k % 4 if r == 0 else 3 - (k % 4)
        pos.append((150 + c * 430, 260 + r * 330))
    inner = '<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
    W, H = 330, 200
    for k in range(7):
        (x1, y1), (x2, y2) = pos[k], pos[k + 1]
        if y1 == y2:
            d = f"M{x1 + (W if x2 > x1 else 0)} {y1 + H / 2} H{x2 + (0 if x2 > x1 else W)}"
        else:
            d = f"M{x1 + W} {y1 + H / 2} C{x1 + W + 120} {y1 + H / 2},{x2 + W + 120} {y2 + H / 2},{x2 + W} {y2 + H / 2}"
        inner += f'<path id="s6-l{k}" class="stroke" pathLength="1" d="{d}" stroke="#2BD46A" stroke-width="4"/>'
    # reject loop validation -> officer
    vx, vy = pos[4]
    ox, oy = pos[0]
    inner += (f'<path id="s6-rej" class="stroke" pathLength="1" d="M{vx + 60} {vy + H} C{vx + 60} {vy + H + 120},{ox - 90} {vy + H + 120},{ox - 50} {oy + H / 2 + 40} L{ox} {oy + H / 2 + 40}" stroke="#FF5C61" stroke-width="3" stroke-dasharray="1"/>'
              '</svg>')
    inner += f'<div class="abs sm r" id="s6-rejl" style="left:{vx - 340}px;top:{vy + H + 80}px;color:#FF8A8E;font-weight:700">↩ flagged records returned with a clear reason</div>'
    for k, (bid, ic, t) in enumerate(FLOW):
        x, y = pos[k]
        inner += (f'<div class="node" id="s6-n{k}" style="left:{x}px;top:{y}px;width:{W}px;height:{H}px">'
                  f'<div class="row" style="gap:14px"><span style="font:800 28px Montserrat;color:#2BD46A">{k + 1}</span>{icon(ic, 50, "#2BD46A", 1.6)}</div><div style="margin-top:14px;font-size:25px">{t}</div></div>')
    inner += '<div class="abs" id="s6-dot" style="left:0;top:0;width:26px;height:26px;border-radius:50%;background:#2BD46A;box-shadow:0 0 24px #2BD46A"></div>'
    S.panel("flow", a, b, inner)
    for k in range(8):
        S.SET(f"#s6-n{k}", 0, {"opacity": 0.22})
    S.F("#s6-n0", wt("fw1", "future"), 0.5)
    S.SET("#s6-dot", 0, {"opacity": 0})
    for k, (bid, *_r) in enumerate(FLOW):
        t = bt(bid) + 0.1
        S.TO(f"#s6-n{k}", t, {"opacity": 1}, 0.3)
        S.SET(f"#s6-n{k}", t, {"className": "node on"})
        if k > 0:
            S.SET(f"#s6-n{k - 1}", t, {"className": "node"})
            S.D(f"#s6-l{k - 1}", t - 0.5, 0.6)
        x, y = pos[k]
        S.FT("#s6-dot", t - 0.5, {"opacity": 1}, {"left": x + W / 2 - 13, "top": y + H / 2 - 13, "opacity": 1}, 0.55, "power2.inOut")
        S.sfx(t, "whoosh-short.mp3" if k % 2 else "pop.mp3", 0.2)
    S.D("#s6-rej", wt("fw6", "flagged"), 1.2); S.F("#s6-rejl", wt("fw6", "returned")); S.sfx(wt("fw6", "flagged"), "error.mp3", 0.15)
    S.SET("#s6-n7", b - 0.6, {"className": "node"})

    # ---- expected benefits (targets)
    a, b = bt("fw10") - 0.1, bt("fw14") - 0.1
    bens = [("trend", "Improved efficiency", ("fw11", "first")), ("target", "Better data accuracy", ("fw11", "second")),
            ("sync", "Reduced repetitive work", ("fw12", "third")), ("eye", "Improved monitoring", ("fw13", "fourth")),
            ("star", "Better management decisions", ("fw13", "fifth"))]
    inner = ('<div class="abs ctr col" style="left:0;top:180px;width:1920px"><div class="kick a" id="s6-bk" style="color:#FFB547">Expected benefits · targets, not results</div>'
             '<div class="h1" id="s6-bt" style="margin-top:14px">What we expect</div></div>')
    for k, (ic, t, _) in enumerate(bens):
        x = 110 + k * 344
        inner += (f'<div class="card cardg ctr col" id="s6-b{k}" style="left:{x}px;top:430px;width:320px;height:330px;padding:24px">'
                  f'{icon(ic, 100, "#2BD46A", 1.4)}<div style="font:700 29px/1.2 Inter;margin-top:24px">{t}</div></div>')
    S.panel("ben", a, b, inner)
    S.F("#s6-bk", wt("fw10", "targets")); S.F("#s6-bt", a + 0.2)
    for k, (_, _, (bid, kw)) in enumerate(bens):
        S.P(f"#s6-b{k}", wt(bid, kw), 0.7); S.sfx(wt(bid, kw), "pop.mp3", 0.22)

    # ---- KPIs
    a, b = bt("fw14") - 0.1, bt("fw16") - 0.1
    kpis = [("First-time validation pass rate", "% of records", "percentage"), ("Site visit → approved report", "average days", "average"),
            ("Manual corrections", "per 100 records", "number")]
    inner = '<div class="abs ctr col" style="left:0;top:180px;width:1920px"><div class="kick" id="s6-kk">Proposed KPIs</div><div class="h1" id="s6-kt" style="margin-top:14px">How we would measure success</div></div>'
    for k, (t, u, kw) in enumerate(kpis):
        x = 170 + k * 545
        inner += (f'<div class="card" id="s6-k{k}" style="left:{x}px;top:420px;width:500px;height:340px;padding:38px">'
                  f'<div style="font:800 64px Montserrat;color:#2BD46A">KPI {k + 1}</div><div class="h3" style="margin-top:14px">{t}</div><div class="bd">{u}</div>'
                  f'<div class="chip chipa" id="s6-kb{k}" style="margin-top:26px;font-size:20px">target set after baseline</div></div>')
    S.panel("kpi", a, b, inner)
    S.F("#s6-kk", a + 0.1); S.F("#s6-kt", wt("fw14", "measure"))
    for k, (*_r, kw) in enumerate(kpis):
        S.F(f"#s6-k{k}", wt("fw14", kw), 0.55, 50); S.sfx(wt("fw14", kw), "pop.mp3", 0.22)
    for k in range(3):
        S.FT(f"#s6-kb{k}", wt("fw15", "baseline") + k * 0.15, {"scale": 1}, {"scale": 1.12}, 0.25, "back.out(3)")
        S.TO(f"#s6-kb{k}", wt("fw15", "baseline") + 0.3 + k * 0.15, {"scale": 1}, 0.3)
    S.sfx(wt("fw15", "baseline"), "click-soft.mp3", 0.3)
    # ---- phased rollout
    a, b = bt("fw16") - 0.1, S.dur
    ph = [("pin", "Pilot", "one region", "pilot"), ("users", "Review", "results with field crews", "review"), ("globe", "Scale", "wider deployment", "wider")]
    inner = ('<div class="abs ctr col" style="left:0;top:180px;width:1920px"><div class="kick a" id="s6-rk" style="color:#FFB547">Proposed implementation</div><div class="h1" id="s6-rt" style="margin-top:14px">Phased rollout</div></div>'
             '<svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="s6-rl" class="stroke" pathLength="1" d="M420 600 H1500" stroke="#2BD46A" stroke-width="4"/></svg>')
    for k, (ic, t, sub, kw) in enumerate(ph):
        x = 270 + k * 540
        inner += (f'<div class="abs ctr col" id="s6-r{k}" style="left:{x}px;top:470px;width:300px">'
                  f'<div class="ib" style="width:220px;height:220px;border-radius:50%;background:#0D2648">{icon(ic, 100, "#2BD46A", 1.4)}</div>'
                  f'<div class="h2" style="margin-top:22px">{k + 1}. {t}</div><div class="bd">{sub}</div></div>')
    S.panel("roll", a, b, inner)
    S.F("#s6-rk", a + 0.1); S.F("#s6-rt", wt("fw16", "phased")); S.D("#s6-rl", wt("fw16", "pilot"), 3.0)
    for k, (*_r, kw) in enumerate(ph):
        S.P(f"#s6-r{k}", wt("fw16", kw), 0.7); S.sfx(wt("fw16", kw), "pop.mp3", 0.22)


def s7(S):
    S.chapter("G", "Gap Analysis", "Current state  →  gap  →  future state", bend("ga1") + 0.2)
    # ---- pillars
    a, b = bt("ga2") - 0.1, bt("ga3") - 0.1
    pills = [("db", "DATA", "data"), ("users", "PEOPLE", "people"), ("grad", "SKILLS", "skills")]
    inner = '<div class="abs ctr col" style="left:0;top:170px;width:1920px"><div class="kick" id="s7-pk">Three dimensions</div></div>'
    for k, (ic, t, kw) in enumerate(pills):
        x = 260 + k * 480
        inner += (f'<div class="card cardg ctr col" id="s7-p{k}" style="left:{x}px;top:300px;width:420px;height:500px">'
                  f'{icon(ic, 140, "#2BD46A", 1.3)}<div class="h1" style="margin-top:30px">{t}</div></div>')
    S.panel("pill", a, b, inner)
    S.F("#s7-pk", a + 0.1)
    for k, (*_r, kw) in enumerate(pills):
        S.FT(f"#s7-p{k}", wt("ga2", kw), {"opacity": 0, "y": 120}, {"opacity": 1, "y": 0}, 0.6, "back.out(1.6)")
        S.sfx(wt("ga2", kw), "impact-bass-1.mp3" if k == 2 else "pop.mp3", 0.2 if k < 2 else 0.25)

    # ---- current state recognised
    a, b = bt("ga3") - 0.1, bt("ga4") - 0.1
    cur = [("Digital workflows: assignment → dashboard", "workflows"), ("GIS-based data management", "gis"), ("Reporting partly automated (templates)", "reporting")]
    inner = '<div class="abs" style="left:150px;top:200px"><div class="kick" id="s7-ck">Current state · recognised</div><div class="h1" id="s7-ct" style="margin-top:14px">Already in place</div></div>'
    for k, (t, kw) in enumerate(cur):
        inner += (f'<div class="row" id="s7-c{k}" style="position:absolute;left:150px;top:{420 + k * 130}px;gap:26px">'
                  f'<span class="ib" style="width:84px;height:84px;flex:none">{icon("check", 50, "#2BD46A", 2.4)}</span><span class="h3">{t}</span></div>')
    S.panel("cur", a, b, inner)
    S.F("#s7-ck", a + 0.1); S.F("#s7-ct", wt("ga3", "current"))
    for k, (_, kw) in enumerate(cur):
        S.F(f"#s7-c{k}", wt("ga3", kw), 0.5, 0, -30); S.sfx(wt("ga3", kw), "click-soft.mp3", 0.25)

    # ---- gap matrix builds row by row
    a, b = bt("ga4") - 0.1, bt("ga11") - 0.1
    rows = [("DATA", "Quality protected mainly by review after submission; data moves between two GIS environments",
             "Integrated, standardised data with automated validation at capture",
             "Trust in data → data standards, validation rules, clear ownership", "ga4", "ga5"),
            ("PEOPLE", "Field crews, office users and QA reviewers each do their part",
             "Reviewers focus on judgement; managers act on dashboard exceptions",
             "Change management → updated SOPs, clear 'why' for every role", "ga6", "ga7"),
            ("SKILLS", "Staff trained to use MoWA for their own tasks",
             "Continuous upskilling: GIS literacy, data quality, dashboards, cyber hygiene",
             "Not a one-time course → learning path, digital champions, refreshers", "ga8", "ga9")]
    inner = ('<div class="abs row" style="left:96px;top:170px;width:1728px;gap:0">'
             '<div style="width:200px"></div><div class="kick" id="s7-mh1" style="width:510px;color:#FFB547">Current state</div>'
             '<div class="kick" id="s7-mh2" style="width:510px">Future state (proposed)</div><div class="kick" id="s7-mh3" style="width:508px;color:#FF8A8E">Gap · how to close it</div></div>')
    for k, (dim, cur_, fut, gap, b1, b2) in enumerate(rows):
        y = 230 + k * 205
        inner += (f'<div class="abs ctr" id="s7-md{k}" style="left:96px;top:{y}px;width:180px;height:185px;border-radius:18px;background:#2BD46A;color:#04210F;font:800 30px Montserrat">{dim}</div>'
                  f'<div class="card carda" id="s7-mc{k}" style="left:296px;top:{y}px;width:490px;height:185px;padding:22px;font:500 23px/1.35 Inter">{cur_}</div>'
                  f'<div class="card cardg" id="s7-mf{k}" style="left:806px;top:{y}px;width:490px;height:185px;padding:22px;font:500 23px/1.35 Inter">{fut}</div>'
                  f'<div class="card cardr" id="s7-mg{k}" style="left:1316px;top:{y}px;width:508px;height:185px;padding:22px;font:700 23px/1.35 Inter">{gap}</div>')
    S.panel("matrix", a, b, inner)
    S.F("#s7-mh1", a + 0.2); S.F("#s7-mh2", a + 0.35); S.F("#s7-mh3", a + 0.5)
    for k, (dim, _c, _f, _g, b1, b2) in enumerate(rows):
        S.P(f"#s7-md{k}", bt(b1), 0.7); S.sfx(bt(b1), "whoosh-short.mp3", 0.2)
        kw_cur = {"ga4": "today", "ga6": "today", "ga8": "today"}[b1]
        kw_fut = {"ga4": "future", "ga6": "future", "ga8": "future"}[b1]
        S.F(f"#s7-mc{k}", wt(b1, kw_cur), 0.5, 0, -30)
        S.F(f"#s7-mf{k}", wt(b1, kw_fut), 0.5, 0, -30)
        S.F(f"#s7-mg{k}", bt(b2), 0.5, 0, -30); S.sfx(bt(b2), "pop.mp3", 0.25)
    # ga10 summary: pulse gap column
    S.TO("#s7-mg0", wt("ga10", "connected"), {"boxShadow": "0 0 0 8px rgba(255,92,97,.25)"}, 0.3)
    S.TO("#s7-mg1", wt("ga10", "prepared"), {"boxShadow": "0 0 0 8px rgba(255,92,97,.25)"}, 0.3)
    S.TO("#s7-mg2", wt("ga10", "continuously"), {"boxShadow": "0 0 0 8px rgba(255,92,97,.25)"}, 0.3)

    # ---- effectiveness + beneficiaries
    a, b = bt("ga11") - 0.1, bt("q3a") - 0.3
    who = [("users", "Field crews", "field"), ("user", "Supervisors", "supervisors"), ("shield", "QA reviewers", "quality"), ("dash", "Management", "management")]
    inner = ('<div class="abs ctr col" style="left:0;top:170px;width:1920px"><div class="h2" id="s7-et">Does LMU-MoWA facilitate work effectiveness?</div>'
             '<div class="row" id="s7-ey" style="gap:20px;margin-top:30px"><span class="chip chipg" style="font-size:40px;padding:18px 40px">YES</span><span class="sm">based on the organisation\'s reported results</span></div></div>')
    for k, (ic, t, kw) in enumerate(who):
        x = 210 + k * 390
        inner += (f'<div class="card ctr col" id="s7-w{k}" style="left:{x}px;top:520px;width:340px;height:260px">'
                  f'{icon(ic, 84, "#2BD46A", 1.4)}<div class="h3" style="margin-top:20px">{t}</div></div>')
    S.panel("eff", a, b, inner)
    S.F("#s7-et", a + 0.1); S.P("#s7-ey", wt("ga11", "yes"), 0.7); S.sfx(wt("ga11", "yes"), "pop.mp3", 0.3)
    for k, (*_r, kw) in enumerate(who):
        S.P(f"#s7-w{k}", wt("ga11", kw), 0.7)
    S.quiz(3, "q3a", "q3b", "What are the three key dimensions of Gap Analysis?",
           ["Data, People and Skills", "Cost, Time and Scope", "Hardware, Software and Network", "Plan, Do and Check"], 0)


def s8(S):
    a, b = 0.2, S.dur
    bens = [("trend", "Operational efficiency", "operational"), ("target", "Better data quality", "quality"),
            ("bolt", "Improved productivity", "productivity"), ("star", "Better decision-making", "decision")]
    chs = [("money", "Implementation costs", "costs"), ("wifioff", "Internet connectivity", "connectivity"),
           ("lock", "Cybersecurity", "cybersecurity"), ("grad", "Employee training", "training"), ("link", "System integration", "integration")]
    inner = ('<div class="abs" style="left:96px;top:170px;width:820px"><div class="h2 g" id="s8-bh">BENEFITS</div></div>'
             '<div class="abs" style="left:1000px;top:170px;width:820px"><div class="h2 a" id="s8-ch">CHALLENGES</div></div>'
             '<div class="abs" id="s8-div" style="left:958px;top:180px;width:3px;height:640px;background:rgba(255,255,255,.15)"></div>')
    for k, (ic, t, kw) in enumerate(bens):
        inner += (f'<div class="row" id="s8-b{k}" style="position:absolute;left:96px;top:{280 + k * 135}px;gap:24px">'
                  f'<div class="ib" style="width:100px;height:100px;flex:none">{icon(ic, 56, "#2BD46A", 1.6)}</div><div class="h3">{t}</div></div>')
    for k, (ic, t, kw) in enumerate(chs):
        mit = ["phased budget tied to the pilot", "offline-first forms", "role-based access + encryption", "structured training plan", "integration roadmap with GIS core team"][k]
        inner += (f'<div class="row" id="s8-c{k}" style="position:absolute;left:1000px;top:{262 + k * 118}px;gap:24px">'
                  f'<div class="ib" style="width:90px;height:90px;flex:none;background:rgba(255,181,71,.1);border-color:#FFB547;color:#FFB547">{icon(ic, 50, "#FFB547", 1.6)}</div><div><div class="h3">{t}</div>'
                  f'<div class="sm g" id="s8-mt{k}" style="color:#2BD46A;font-weight:700;margin-top:6px">→ {mit}</div></div></div>')
    inner += ('<div class="abs ctr" id="s8-m" style="left:360px;top:400px;width:1200px;height:240px;border-radius:30px;background:#0D2648;border:3px solid #2BD46A">'
              f'<div class="row" style="gap:30px">{icon("shield", 110, "#2BD46A", 1.4)}<div><div class="h2">Manageable</div><div class="bd">— if planned for from the beginning</div></div></div></div>')
    S.panel("bc", a, b, inner)
    S.F("#s8-bh", wt("bc1", "benefits")); S.F("#s8-ch", wt("bc1", "challenges")); S.FT("#s8-div", wt("bc1", "and"), {"scaleY": 0}, {"scaleY": 1}, 0.6)
    for k, (*_r, kw) in enumerate(bens):
        S.F(f"#s8-b{k}", wt("bc2", kw), 0.5, 0, -30); S.sfx(wt("bc2", kw), "pop.mp3", 0.22)
    S.FT("#s8-ch", bt("bc3"), {"scale": 1}, {"scale": 1.12, "transformOrigin": "left center"}, 0.3, "back.out(3)")
    S.TO("#s8-ch", bt("bc3") + 0.35, {"scale": 1}, 0.4)
    for k, (*_r, kw) in enumerate(chs):
        S.F(f"#s8-c{k}", wt("bc3", kw), 0.5, 0, 30); S.sfx(wt("bc3", kw), "click-soft.mp3", 0.25)
    for k, kw in enumerate(["phased", "offline", "role", "structured", "integration"]):
        S.F(f"#s8-mt{k}", wt("bc3b", kw), 0.45, 0, -20); S.sfx(wt("bc3b", kw), "click-soft.mp3", 0.22)
    t = bt("bc4")
    for k in range(4):
        S.TO(f"#s8-b{k}", t, {"opacity": 0.25}, 0.4)
    for k in range(5):
        S.TO(f"#s8-c{k}", t, {"opacity": 0.25}, 0.4)
    S.P("#s8-m", wt("bc4", "manageable"), 0.7); S.sfx(wt("bc4", "manageable"), "impact-bass-2.mp3", 0.25)


def s9(S):
    # ---- cc1 map of parcels
    a, b = 0.2, bt("cc2") - 0.1
    polys = ""
    import math
    for k in range(18):
        cx, cy = 260 + (k % 6) * 280, 300 + (k // 6) * 210
        r = 70 + (k * 37) % 40
        pts = " ".join(f"{cx + r * math.cos(j * 1.2 + k):.0f},{cy + 0.7 * r * math.sin(j * 1.2 + k):.0f}" for j in range(5))
        polys += f'<polygon id="s9-mp{k}" class="stroke" pathLength="1" points="{pts}" stroke="#2BD46A" stroke-width="3" fill="rgba(43,212,106,.08)"/>'
    inner = (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{polys}</svg>'
             '<div class="abs ctr col" style="left:0;top:380px;width:1920px;height:300px;background:linear-gradient(180deg,rgba(6,22,46,0),rgba(6,22,46,.92) 30%,rgba(6,22,46,.92) 70%,rgba(6,22,46,0))">'
             '<div class="h1" id="s9-m1">Land is a valuable asset.</div><div class="h1 g" id="s9-m2">Land data protects it.</div></div>')
    S.panel("map", a, b, inner)
    for k in range(18):
        S.D(f"#s9-mp{k}", 0.3 + k * 0.12, 1.0)
    S.F("#s9-m1", wt("cc1", "land")); S.F("#s9-m2", wt("cc1", "data"))
    # ---- cc2 recap
    a, b = bt("cc2") - 0.1, bt("cc3") - 0.1
    items = [("H", "Scanned the horizon", "scanned"), ("I", "Audited the workflow", "audited"), ("N", "Generated a new model", "generated"), ("G", "Analysed the gaps", "analysed")]
    inner = '<div class="abs ctr col" style="left:0;top:170px;width:1920px"><div class="kick" id="s9-rk">HINGE recap</div></div>'
    for k, (L, t, kw) in enumerate(items):
        x = 150 + k * 410
        inner += (f'<div class="card cardg" id="s9-r{k}" style="left:{x}px;top:330px;width:380px;height:380px;padding:34px">'
                  f'<div class="row" style="justify-content:space-between"><div style="font:900 120px/1 Montserrat;color:#2BD46A">{L}</div>{icon("check", 70, "#2BD46A", 2.4)}</div>'
                  f'<div class="h3" style="margin-top:40px">{t}</div></div>')
    S.panel("recap", a, b, inner)
    S.F("#s9-rk", a + 0.1)
    for k, (*_r, kw) in enumerate(items):
        S.P(f"#s9-r{k}", wt("cc2", kw), 0.7); S.sfx(wt("cc2", kw), "pop.mp3", 0.22)
    # ---- cc3 mobile -> dashboard -> decisions
    a, b = bt("cc3") - 0.1, bt("cc3b") - 0.1
    steps = [("tablet", "Field data", "delivering"), ("link", "Connected", "connected"), ("check", "Validated", "validated"), ("dash", "Decisions", "decisions")]
    inner = ('<div class="abs ctr col" style="left:0;top:180px;width:1920px"><div class="h2" id="s9-nt">Already delivering results. Next:</div></div>'
             '<svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="s9-nl" class="stroke" pathLength="1" d="M330 560 H1590" stroke="#2BD46A" stroke-width="4"/></svg>')
    for k, (ic, t, kw) in enumerate(steps):
        x = 210 + k * 420
        inner += (f'<div class="abs ctr col" id="s9-n{k}" style="left:{x}px;top:440px;width:240px">'
                  f'<div class="ib" style="width:200px;height:200px;border-radius:50%;background:#0D2648">{icon(ic, 96, "#2BD46A", 1.4)}</div><div class="h3" style="margin-top:22px">{t}</div></div>')
    S.panel("nxt", a, b, inner)
    S.F("#s9-nt", a + 0.1); S.D("#s9-nl", wt("cc3", "next"), 2.5)
    for k, (*_r, kw) in enumerate(steps):
        S.P(f"#s9-n{k}", wt("cc3", kw), 0.7); S.sfx(wt("cc3", kw), "pop.mp3", 0.22)
    # ---- cc3b three recommendations
    a, b = bt("cc3b") - 0.1, bt("cc4") - 0.1
    recs = [("check", "Automate validation at the point of capture", "automate"),
            ("link", "Strengthen Esri ⇄ GIS core integration", "strengthen"),
            ("grad", "Invest continuously in people &amp; digital skills", "invest")]
    inner = '<div class="abs ctr col" style="left:0;top:170px;width:1920px"><div class="kick" id="s9-ck">Key recommendations</div></div>'
    for k, (ic, t, kw) in enumerate(recs):
        x = 170 + k * 545
        inner += (f'<div class="card cardg" id="s9-c{k}" style="left:{x}px;top:300px;width:500px;height:450px;padding:40px">'
                  f'<div style="font:900 100px/1 Montserrat;color:#2BD46A">{k + 1}</div>{icon(ic, 70, "#2BD46A", 1.6)}<div class="h3" style="margin-top:24px">{t}</div></div>')
    S.panel("recs", a, b, inner)
    S.F("#s9-ck", a + 0.1)
    for k, (*_r, kw) in enumerate(recs):
        S.F(f"#s9-c{k}", wt("cc3b", kw), 0.55, 50); S.sfx(wt("cc3b", kw), "pop.mp3", 0.25)
    # ---- final statement + presenters + thank you
    a = bt("cc4") - 0.1
    b = S.dur - TAIL["s9"] + 0.3
    inner = ('<div class="abs ctr col" style="left:0;top:170px;width:1920px">'
             '<div class="h0" id="s9-f1" style="font-size:80px">BETTER DATA,</div><div class="h0 g" id="s9-f2" style="font-size:80px">SMARTER DECISIONS,</div>'
             '<div class="h0" id="s9-f3" style="font-size:80px">MORE EFFICIENT LAND MANAGEMENT.</div></div>'
             '<div class="abs ctr" id="s9-pp" style="left:0;top:640px;width:1920px;gap:26px">')
    for k in range(4):
        nm, role = PRESENTERS[f"P{k + 1}"]
        inner += (f'<div class="card ctr col" id="s9-p{k}" style="position:relative;width:390px;height:170px">'
                  f'<div class="row" style="gap:14px"><span class="ib" style="width:60px;height:60px;border-radius:50%">{icon("user", 34, "#2BD46A", 1.8)}</span><span class="h3" style="font-size:30px">{nm}</span></div>'
                  f'<div class="sm" style="margin-top:10px">{role}</div></div>')
    inner += '</div><div class="abs ctr" style="left:0;top:880px;width:1920px"><div class="kick" id="s9-ty" style="font-size:34px">Thank you for watching</div></div>'
    S.panel("final", a, b, inner)
    S.F("#s9-f1", wt("cc4", "better")); S.F("#s9-f2", wt("cc4", "smarter")); S.F("#s9-f3", wt("cc4", "more"))
    S.sfx(wt("cc4", "better"), "impact-bass-1.mp3", 0.3)
    for k in range(4):
        S.F(f"#s9-p{k}", wt("cc4", "thank") - 0.6 + k * 0.18, 0.5, 40)
    S.F("#s9-ty", wt("cc4", "thank"))
    # ---- references
    a, b = S.dur - TAIL["s9"], S.dur
    refs = [
        "LMU-PSD, Tenaga Nasional Berhad. (2025). <i>LMU-MoWA project briefing: Land Health Assessment (LHA)</i> [Unpublished internal presentation].",
        "LMU-PSD, Tenaga Nasional Berhad. (n.d.). <i>LMU-MoWA launching</i> and <i>LMU digital workflow</i> [Videos]. Supplied to the project team.",
        "Longley, P. A., Goodchild, M. F., Maguire, D. J., &amp; Rhind, D. W. (2015). <i>Geographic information science and systems</i> (4th ed.). Wiley.",
        "Matt, C., Hess, T., &amp; Benlian, A. (2015). Digital transformation strategies. <i>Business &amp; Information Systems Engineering, 57</i>(5), 339–343. https://doi.org/10.1007/s12599-015-0401-5",
        "Verhoef, P. C., Broekhuizen, T., Bart, Y., Bhattacharya, A., Dong, J. Q., Fabian, N., &amp; Haenlein, M. (2021). Digital transformation: A multidisciplinary reflection and research agenda. <i>Journal of Business Research, 122</i>, 889–901. https://doi.org/10.1016/j.jbusres.2019.09.022",
        "Vial, G. (2019). Understanding digital transformation: A review and a research agenda. <i>The Journal of Strategic Information Systems, 28</i>(2), 118–144. https://doi.org/10.1016/j.jsis.2019.01.003",
        "Westerman, G., Bonnet, D., &amp; McAfee, A. (2014). <i>Leading digital: Turning technology into business transformation</i>. Harvard Business Review Press.",
    ]
    inner = '<div class="abs" style="left:150px;top:150px;width:1620px"><div class="kick" id="s9-xk">References (APA 7th edition)</div>'
    for k, r in enumerate(refs):
        inner += f'<div id="s9-x{k}" style="margin-top:{26 if k == 0 else 16}px;padding-left:48px;text-indent:-48px;font:400 23px/1.4 Inter;color:#D7E2F2">{r}</div>'
    inner += '<div class="sm" id="s9-xn" style="margin-top:28px;color:#7F95B5">TNB figures are as reported by LMU-PSD and pending owner verification. SmartView visuals are conceptual. Footage © TNB. Narration: synthetic guide voices (Kokoro).</div></div>'
    S.panel("refs", a, b, inner)
    S.F("#s9-xk", a + 0.3)
    for k in range(len(refs)):
        S.F(f"#s9-x{k}", a + 0.5 + k * 0.12, 0.5, 14)
    S.F("#s9-xn", a + 1.5)


BUILDERS = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6, "s7": s7, "s8": s8, "s9": s9}

# =================================================================== captions
def caption_groups():
    groups = []
    for sid, pres, beats in SCENES:
        for bid, _ in beats:
            ws = BEATS[bid]["words"]
            base = BT[bid]["abs"]
            cur = []
            for i, w in enumerate(ws):
                cur.append(w)
                nxt = ws[i + 1] if i + 1 < len(ws) else None
                punct = w["text"][-1] in ".,?!:;"
                gap = (nxt["start"] - w["end"]) if nxt else 1
                if not nxt or len(cur) >= 7 or (punct and len(cur) >= 3) or (gap > 0.25 and len(cur) >= 3) or (w["text"][-1] in ".?!" and len(cur) >= 1):
                    groups.append({"s": round(base + cur[0]["start"], 3), "e": round(base + cur[-1]["end"], 3),
                                   "w": [(x["text"], round(base + x["start"], 3)) for x in cur]})
                    cur = []
    # close each group before the next starts
    for i in range(len(groups) - 1):
        groups[i]["e"] = min(max(groups[i]["e"] + 0.25, groups[i]["s"] + 0.6), groups[i + 1]["s"] - 0.02)
    groups[-1]["e"] += 0.4
    return groups


def build_captions():
    gs = caption_groups()
    html, js = [], []
    for i, g in enumerate(gs):
        words = "".join(f'<span id="cw{i}_{j}">{t} </span>' for j, (t, _) in enumerate(g["w"]))
        html.append(f'<div id="cg{i}" class="clip cg" data-start="{g["s"] - 0.05:.3f}" data-duration="{g["e"] - g["s"] + 0.05:.3f}" data-track-index="0">'
                    f'<div class="cin" id="cgi{i}">{words}</div></div>')
        js.append(f'tl.fromTo("#cgi{i}",{{opacity:0}},{{opacity:1,duration:0.12}},{g["s"] - 0.05:.3f});')
        for j, (_, t) in enumerate(g["w"]):
            js.append(f'tl.set("#cw{i}_{j}",{{color:"#FFFFFF"}},{t:.3f});')
    return f"""<template>
  <style>
    #root{{position:absolute;inset:0;pointer-events:none}}
    .cg{{position:absolute;left:0;width:1920px;bottom:70px;display:flex;justify-content:center}}
    .cin{{display:inline-block;max-width:1560px;padding:12px 28px;border-radius:14px;background:rgba(3,11,24,.72);font:600 38px/1.3 Inter,sans-serif;color:#9FB3CC;text-align:center}}
  </style>
  <div id="root" data-composition-id="captions" data-width="1920" data-height="1080">
    {''.join(html)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join(js)}
    window.__timelines["captions"] = tl;
  </script>
</template>
"""


# =================================================================== index
def build_index(all_sfx):
    hosts, audio = [], []
    for s in SC:
        hosts.append(f'<div id="{s["id"]}" data-composition-id="{s["id"]}" data-composition-src="compositions/{s["id"]}.html" '
                     f'data-start="{s["start"]:.3f}" data-duration="{s["dur"]:.3f}" data-track-index="1" data-track-kind="graphics" '
                     f'data-width="1920" data-height="1080"></div>')
    hosts.append(f'<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" '
                 f'data-duration="{TOTAL:.3f}" data-track-index="5" data-track-kind="captions" data-width="1920" data-height="1080" style="z-index:50"></div>')
    for bid, b in BT.items():
        audio.append(f'<audio id="vo-{bid}" src="assets/voice/{bid}.mp3" data-start="{b["abs"]:.3f}" data-duration="{b["dur"]:.3f}" data-track-index="10" data-volume="1"></audio>')
    # music: intro sting (original MoWA launch audio) under the hook, then a bed ducked under voice
    audio.append('<audio id="music-intro" src="assets/music/intro_sting.m4a" data-start="0" data-duration="15" data-track-index="11" data-volume="0.55" data-fade-out="2"></audio>')
    loud = []  # music-only windows: title, quiz countdowns, end
    s1 = SC[0]
    loud.append((s1["start"] + bend("h3") + 0.2, s1["start"] + bt("i1")))
    for q in ("q1a", "q2a", "q3a"):
        loud.append((BT[q]["abs"] + BT[q]["dur"] + 0.2, BT[q]["abs"] + BT[q]["dur"] + 7.0))
    loud.append((TOTAL - TAIL["s9"] - 1.0, TOTAL))
    t = 13.0
    segs = []
    for (l0, l1) in loud:
        if l0 > t:
            segs.append((t, l0, 0.09))
        segs.append((l0, l1, 0.26))
        t = l1
    for k, (a, b2, v) in enumerate(segs):
        if b2 - a < 0.3:
            continue
        audio.append(f'<audio id="music-bed{k}" src="assets/music/bed.m4a" data-start="{a:.3f}" data-duration="{b2 - a:.3f}" data-media-start="{a:.3f}" '
                     f'data-track-index="12" data-volume="{v}" data-fade-in="0.6" data-fade-out="{2.5 if b2 >= TOTAL - 0.01 else 0.6}"></audio>')
    # sfx lane(s): avoid overlaps by alternating lanes when needed
    all_sfx.sort()
    sd = json.load(open(os.path.join(HERE, "sfx_durations.json")))
    lanes_end = [0.0] * 6
    for k, (t0, f, v) in enumerate(all_sfx):
        t0 = max(0.0, t0)
        dur = min(sd[f], TOTAL - t0)
        lane = next((i for i, e in enumerate(lanes_end) if e <= t0), len(lanes_end) - 1)
        lanes_end[lane] = t0 + dur
        audio.append(f'<audio id="sfx{k}" src="assets/sfx/{f}" data-start="{t0:.3f}" data-duration="{dur:.3f}" data-track-index="{20 + lane}" data-volume="{v}"></audio>')
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <title>Digital Transformation in Land Data Collection</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #06162E; }}
      #root {{ position: relative; width: 1920px; height: 1080px; background: #06162E; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.3f}" data-width="1920" data-height="1080" data-fps="30">
      {chr(10).join('      ' + h for h in hosts)}
{chr(10).join('      ' + a for a in audio)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""


def main():
    os.makedirs(os.path.join(ROOT, "compositions"), exist_ok=True)
    all_sfx = []
    for s in SC:
        S = Scene(s)
        BUILDERS[s["id"]](S)
        S.header()
        # scene-cut whoosh
        if s["id"] not in ("s1",) and s["id"] not in ("s2", "s3", "s5", "s7"):
            S.sfx(0.0, "whoosh.mp3", 0.22)
        open(os.path.join(ROOT, "compositions", f"{s['id']}.html"), "w").write(S.render())
        all_sfx += [(round(s["start"] + t, 3), f, v) for (t, f, v) in S.sfxl]
    open(os.path.join(ROOT, "compositions", "captions.html"), "w").write(build_captions())
    open(os.path.join(ROOT, "index.html"), "w").write(build_index(all_sfx))
    # timing report
    rep = [f"GAP={GAP}s  TOTAL={TOTAL:.1f}s"]
    for s in SC:
        m, sec = divmod(s["start"], 60)
        rep.append(f'{s["id"]}  {int(m):02d}:{sec:05.2f}  dur {s["dur"]:.1f}s  {SECTION[s["id"]]}')
    open(os.path.join(HERE, "out/timing.txt"), "w").write("\n".join(rep) + "\n")
    json.dump(BT, open(os.path.join(HERE, "out/beat_times.json"), "w"), indent=1)
    print("\n".join(rep))
    print("sfx:", len(all_sfx))


if __name__ == "__main__":
    main()


# ------------------------------------------------------------------ extra deliverables
def write_deliverables():
    out = os.path.join(ROOT, "deliverables")
    os.makedirs(out, exist_ok=True)

    def ts(t):
        h, r = divmod(t, 3600); m, s_ = divmod(r, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(s_):02d},{int(round((s_ - int(s_)) * 1000)) % 1000:03d}"
    lines = []
    for i, g in enumerate(caption_groups(), 1):
        lines += [str(i), f"{ts(g['s'])} --> {ts(g['e'])}", " ".join(w for w, _ in g["w"]), ""]
    open(os.path.join(out, "subtitles_en.srt"), "w").write("\n".join(lines))
    md = ["# Narration script (timed)\n", "Times are positions in the 20:00 edit. Voices are synthetic guide tracks; "
          "each presenter can re-record their beats (same file names in `assets/voice/`) and re-run `tools/build.py`.\n"]
    for s in SC:
        name, role = PRESENTERS[s["pres"]]
        md.append(f"\n## {s['id'].upper()} · {SECTION[s['id']]} — {name} ({role})\n")
        for b in s["beats"]:
            a = s["start"] + b["t0"]
            md.append(f"- **{int(a // 60):02d}:{a % 60:05.2f}** `{b['id']}` — {BEATS[b['id']]['text']}")
    open(os.path.join(out, "narration_script.md"), "w").write("\n".join(md) + "\n")


write_deliverables()
