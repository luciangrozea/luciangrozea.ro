# Ilustrațiile SVG pentru termenii din termeni_noi.py (aceleași culori și stil ca restul dicționarului).
from html import escape

OR, DARK, BG, MUTED, LIGHT, CARD, SKIN, RUST = "#ff7a1a", "#141414", "#141414", "#9a9a9a", "#ededed", "#1f1f1f", "#ffb36b", "#b34700"

HEAD = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 320" font-family="Segoe UI, Helvetica, Arial, sans-serif" role="img">'
        '<defs><pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="#262626"/></pattern>'
        '<marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#ff7a1a"/></marker>'
        '<marker id="ahg" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6b6b6b"/></marker></defs>'
        '<rect width="480" height="320" rx="20" fill="#141414"/><rect width="480" height="320" rx="20" fill="url(#dots)"/>')


def robot(x, y, s):
    return (f'<g transform="translate({x} {y}) scale({s})"><line x1="0" y1="-18" x2="0" y2="0" stroke="#ff7a1a" stroke-width="4"/>'
            '<circle cx="0" cy="-22" r="7" fill="#ff7a1a"/><rect x="-42" y="0" width="84" height="68" rx="16" fill="#ff7a1a"/>'
            '<circle cx="-18" cy="32" r="9" fill="#141414"/><circle cx="18" cy="32" r="9" fill="#141414"/>'
            '<rect x="-18" y="50" width="36" height="6" rx="3" fill="#141414"/><rect x="-52" y="80" width="104" height="70" rx="22" fill="#b34700"/>'
            '<circle cx="0" cy="115" r="10" fill="#ffb36b"/></g>')


def text(x, y, t, size=13, fill=LIGHT, bold=False, anchor="middle"):
    b = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{b}>{escape(t)}</text>'


def pill(cx, y, t, size=13):
    w = round(len(t) * size * 0.6 + 26)
    return (f'<rect x="{cx - w / 2}" y="{y}" width="{w}" height="28" rx="14" fill="{OR}"/>'
            + text(cx, y + 19, t, size, DARK, True))


def tool_circle(cx, cy, kind, r=28):
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#1f1f1f" stroke="#6b6b6b" stroke-width="2"/>'
    if kind == "globe":
        out += (f'<circle cx="{cx}" cy="{cy}" r="14" fill="none" stroke="#ededed" stroke-width="2.5"/>'
                f'<ellipse cx="{cx}" cy="{cy}" rx="6" ry="14" fill="none" stroke="#ededed" stroke-width="2"/>'
                f'<line x1="{cx-14}" y1="{cy}" x2="{cx+14}" y2="{cy}" stroke="#ededed" stroke-width="2"/>')
    elif kind == "mail":
        out += (f'<rect x="{cx-14}" y="{cy-10}" width="28" height="20" rx="3" fill="none" stroke="#ededed" stroke-width="2.5"/>'
                f'<path d="M{cx-14} {cy-8} L{cx} {cy+3} L{cx+14} {cy-8}" stroke="#ededed" stroke-width="2.5" fill="none"/>')
    elif kind == "calendar":
        out += (f'<rect x="{cx-13}" y="{cy-12}" width="26" height="24" rx="3" fill="none" stroke="#ededed" stroke-width="2.5"/>'
                f'<rect x="{cx-13}" y="{cy-12}" width="26" height="7" fill="#ff7a1a"/>')
    elif kind == "file":
        out += (f'<path d="M{cx-11} {cy-14} H{cx+5} L{cx+13} {cy-6} V{cy+14} H{cx-11}Z" fill="none" stroke="#ededed" stroke-width="2.5" stroke-linejoin="round"/>'
                f'<path d="M{cx+5} {cy-14} V{cy-6} H{cx+13}" fill="none" stroke="#ededed" stroke-width="2"/>')
    return out


def reasoning(L):
    s = HEAD + robot(92, 122, 0.8)
    s += '<circle cx="138" cy="92" r="4" fill="#6b6b6b"/><circle cx="153" cy="78" r="5.5" fill="#6b6b6b"/><circle cx="171" cy="66" r="7" fill="#6b6b6b"/>'
    s += '<rect x="192" y="40" width="176" height="204" rx="10" fill="#1f1f1f" stroke="#6b6b6b" stroke-width="2"/>'
    s += text(280, 66, L["draft"], 13, MUTED)
    s += '<line x1="208" y1="78" x2="352" y2="78" stroke="#262626" stroke-width="2"/>'
    for i, y in enumerate((108, 152, 196)):
        s += (f'<circle cx="216" cy="{y}" r="11" fill="{OR}"/>'
              f'<path d="M210 {y} l4 5 l8 -9" stroke="#141414" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        s += text(236, y + 5, f'{L["step"]} {i+1}', 14, LIGHT, False, "start")
        s += f'<path d="M{306 if len(L["step"]) < 6 else 300} {y+1} q6 -6 12 0 t12 0 t12 0" stroke="#6b6b6b" stroke-width="2" fill="none"/>'
    s += f'<line x1="370" y1="152" x2="383" y2="152" stroke="{OR}" stroke-width="3" marker-end="url(#ah)"/>'
    w = round(len(L["answer"]) * 13 * 0.6 + 26)
    s += pill(min(470 - w / 2, 400 + w / 2), 138, L["answer"])
    return s + "</svg>"


def open_closed(L):
    s = HEAD + '<line x1="240" y1="36" x2="240" y2="290" stroke="#262626" stroke-width="2" stroke-dasharray="6 6"/>'
    s += pill(120, 38, L["open"]) + pill(360, 38, L["closed"])
    # laptop
    s += '<rect x="55" y="96" width="130" height="88" rx="6" fill="#1f1f1f" stroke="#ededed" stroke-width="2.5"/>'
    s += '<path d="M38 190 H202 L192 202 H48Z" fill="#6b6b6b"/>'
    s += robot(120, 120, 0.4)
    # cloud with padlock
    s += ('<g fill="#2a2a2a"><circle cx="318" cy="168" r="30"/><circle cx="360" cy="146" r="42"/><circle cx="404" cy="170" r="28"/>'
          '<rect x="318" y="160" width="86" height="38"/></g>')
    s += f'<path d="M347 156 v-12 a13 13 0 0 1 26 0 v12" stroke="{OR}" stroke-width="5" fill="none"/>'
    s += f'<rect x="338" y="154" width="44" height="34" rx="6" fill="{OR}"/><circle cx="360" cy="168" r="4.5" fill="#141414"/><rect x="358" y="168" width="4" height="10" rx="1" fill="#141414"/>'
    s += text(120, 240, L["yourpc"], 14, MUTED) + text(360, 240, L["apponly"], 14, MUTED)
    return s + "</svg>"


def tools(L):
    s = HEAD + robot(86, 104, 0.8)
    s += f'<path d="M130 176 C165 176 165 160 190 160" stroke="{OR}" stroke-width="3" fill="none"/>'
    s += f'<rect x="186" y="150" width="14" height="6" fill="{OR}"/><rect x="186" y="164" width="14" height="6" fill="{OR}"/>'
    s += f'<rect x="200" y="134" width="78" height="52" rx="12" fill="{OR}"/>' + text(239, 167, "MCP", 17, DARK, True)
    s += text(239, 210, L["plug"], 12, MUTED)
    for y, kind in zip((52, 124, 196, 268), ("globe", "file", "mail", "calendar")):
        s += f'<line x1="278" y1="160" x2="372" y2="{y}" stroke="{OR}" stroke-width="2.5"/>'
        s += tool_circle(400, y, kind)
    return s + "</svg>"


def face(cx, dashed=False):
    stroke = f'stroke="{OR}" stroke-width="2.5" stroke-dasharray="8 6"' if dashed else 'stroke="#6b6b6b" stroke-width="2"'
    s = f'<rect x="{cx-80}" y="36" width="160" height="200" rx="16" fill="#1f1f1f" {stroke}/>'
    s += f'<path d="M{cx-62} 236 q0 -58 62 -58 q62 0 62 58Z" fill="{RUST}"/>'
    s += f'<circle cx="{cx}" cy="120" r="44" fill="{SKIN}"/>'
    s += f'<path d="M{cx-44} 116 a44 44 0 0 1 88 0 q-44 -26 -88 0Z" fill="{RUST}"/>'
    s += f'<circle cx="{cx-16}" cy="124" r="5" fill="#141414"/><circle cx="{cx+16}" cy="124" r="5" fill="#141414"/>'
    s += f'<path d="M{cx-15} 142 q15 13 30 0" stroke="#141414" stroke-width="3" fill="none" stroke-linecap="round"/>'
    s += f'<rect x="{cx-80}" y="36" width="160" height="200" rx="16" fill="none" {stroke}/>'
    return s


def deepfake(L):
    s = HEAD + face(130) + face(350, True)
    s += f'<ellipse cx="350" cy="121" rx="54" ry="57" fill="none" stroke="{OR}" stroke-width="2" stroke-dasharray="4 5"/>'
    s += f'<circle cx="418" cy="58" r="17" fill="{OR}"/>' + text(418, 66, "?", 22, DARK, True)
    heights = (6, 14, 24, 12, 30, 18, 8, 22, 28, 10, 16, 6)
    for cx, col in ((130, LIGHT), (350, OR)):
        for i, h in enumerate(heights):
            x = cx - 60 + i * 11
            s += f'<rect x="{x}" y="{262 - h/2}" width="5" height="{h}" rx="2.5" fill="{col}"/>'
    s += text(130, 302, L["real"], 14, MUTED) + text(350, 302, L["fake"], 14, OR, True)
    return s + "</svg>"


def agi(L):
    s = HEAD + robot(104, 112, 0.62)
    s += tool_circle(170, 196, "file", 22)
    s += text(110, 288, L["today"], 14, MUTED)
    s += '<line x1="200" y1="150" x2="248" y2="150" stroke="#6b6b6b" stroke-width="3" stroke-dasharray="6 5" marker-end="url(#ahg)"/>'
    s += robot(350, 112, 0.62)
    pos = [(350, 46), (420, 86), (420, 186), (350, 230), (280, 186), (280, 86)]
    icons = []
    for (x, y) in pos:
        icons.append(f'<circle cx="{x}" cy="{y}" r="22" fill="#1f1f1f" stroke="#6b6b6b" stroke-width="2"/>')
    (a, b), (c, d), (e, f), (g, h), (i, j), (k, l) = pos
    # creion
    icons.append(f'<path d="M{a-9} {b+9} L{a+6} {b-6} L{a+9} {b-3} L{a-6} {b+12}Z" fill="none" stroke="#ededed" stroke-width="2.2" stroke-linejoin="round"/><path d="M{a-9} {b+9} l-2 5 l5 -2" stroke="#ededed" stroke-width="2.2" fill="none"/>')
    # notă muzicală
    icons.append(f'<circle cx="{c-4}" cy="{d+7}" r="5" fill="#ededed"/><path d="M{c+1} {d+7} V{d-10} l8 3" stroke="#ededed" stroke-width="2.5" fill="none"/>')
    # sumă
    icons.append(text(e, f + 8, "Σ", 22, LIGHT, True))
    # roată dințată
    icons.append(f'<circle cx="{g}" cy="{h}" r="10" fill="none" stroke="#ededed" stroke-width="5" stroke-dasharray="4 3.85"/><circle cx="{g}" cy="{h}" r="6" fill="none" stroke="#ededed" stroke-width="2.5"/>')
    # carte
    icons.append(f'<path d="M{i} {j-8} q-7 -4 -14 -2 v18 q7 -2 14 2 q7 -4 14 -2 v-18 q-7 -2 -14 2Z M{i} {j-8} v18" fill="none" stroke="#ededed" stroke-width="2.2" stroke-linejoin="round"/>')
    # cruce medicală
    icons.append(f'<rect x="{k-4}" y="{l-12}" width="8" height="24" rx="2" fill="{OR}"/><rect x="{k-12}" y="{l-4}" width="24" height="8" rx="2" fill="{OR}"/>')
    s += "".join(icons)
    s += pill(350, 268, L["agi"])
    return s + "</svg>"


BUILDERS = dict(reasoning=reasoning, open=open_closed, tools=tools, deepfake=deepfake, agi=agi)
