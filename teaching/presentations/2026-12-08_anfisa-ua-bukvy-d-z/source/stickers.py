"""Draw new sticker set (dolls, ponies, fairy-tale things) as SVG with a white die-cut border."""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'svg')
os.makedirs(OUT, exist_ok=True)
SK = '#FFDCC8'
INK = '#2B2550'

FILTER = '''<defs><filter id="s" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB">
<feMorphology in="SourceAlpha" operator="dilate" radius="7" result="d"/>
<feGaussianBlur in="d" stdDeviation="3" result="b"/><feOffset in="b" dy="4" result="o"/>
<feFlood flood-color="#2B2550" flood-opacity=".22"/><feComposite in2="o" operator="in" result="sh"/>
<feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="w"/>
<feMerge><feMergeNode in="sh"/><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'''


def svg(body, t=''):
    inner = f'<g transform="{t}">{body}</g>' if t else body
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200">{FILTER}<g filter="url(#s)">{inner}</g></svg>'


def face(cx, cy, r, skin=SK, mouth='#D81B60'):
    ex, ey = r * .38, cy + r * .08
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{skin}"/>'
            f'<ellipse cx="{cx - ex}" cy="{ey}" rx="{r * .13}" ry="{r * .17}" fill="{INK}"/><ellipse cx="{cx + ex}" cy="{ey}" rx="{r * .13}" ry="{r * .17}" fill="{INK}"/>'
            f'<circle cx="{cx - ex + r * .05}" cy="{ey - r * .07}" r="{r * .055}" fill="#fff"/><circle cx="{cx + ex + r * .05}" cy="{ey - r * .07}" r="{r * .055}" fill="#fff"/>'
            f'<ellipse cx="{cx - r * .62}" cy="{cy + r * .38}" rx="{r * .17}" ry="{r * .1}" fill="#FF8FB1" opacity=".75"/><ellipse cx="{cx + r * .62}" cy="{cy + r * .38}" rx="{r * .17}" ry="{r * .1}" fill="#FF8FB1" opacity=".75"/>'
            f'<path d="M{cx - r * .2},{cy + r * .42} Q{cx},{cy + r * .64} {cx + r * .2},{cy + r * .42}" stroke="{mouth}" stroke-width="{r * .08}" fill="none" stroke-linecap="round"/>')


def bow(x, y, s=1, c='#FF5FA2'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,0 L-16,-10 Q-20,0 -16,10 Z" fill="{c}"/><path d="M0,0 L16,-10 Q20,0 16,10 Z" fill="{c}"/>'
            f'<circle r="5" fill="{c}"/><circle r="2.2" cx="-1" cy="-1" fill="#fff" opacity=".6"/></g>')


def star(x, y, r, c='#FFD54F', face_=False):
    import math
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * .5
        pts.append(f'{x + rr * math.cos(a):.1f},{y + rr * math.sin(a):.1f}')
    s = f'<polygon points="{" ".join(pts)}" fill="{c}" stroke="#F2A900" stroke-width="2" stroke-linejoin="round"/>'
    if face_:
        s += (f'<circle cx="{x - r * .2}" cy="{y}" r="{r * .08}" fill="{INK}"/><circle cx="{x + r * .2}" cy="{y}" r="{r * .08}" fill="{INK}"/>'
              f'<path d="M{x - r * .12},{y + r * .14} Q{x},{y + r * .26} {x + r * .12},{y + r * .14}" stroke="{INK}" stroke-width="2" fill="none" stroke-linecap="round"/>')
    return s


def sparkle(x, y, r, c='#fff'):
    return f'<path d="M{x},{y - r} Q{x + r * .2},{y - r * .2} {x + r},{y} Q{x + r * .2},{y + r * .2} {x},{y + r} Q{x - r * .2},{y + r * .2} {x - r},{y} Q{x - r * .2},{y - r * .2} {x},{y - r} Z" fill="{c}"/>'


def legs(skin=SK, shoe='#C2185B', y=150):
    return (f'<rect x="84" y="{y}" width="11" height="30" rx="5" fill="{skin}"/><rect x="105" y="{y}" width="11" height="30" rx="5" fill="{skin}"/>'
            f'<ellipse cx="88" cy="{y + 31}" rx="10" ry="6" fill="{shoe}"/><ellipse cx="112" cy="{y + 31}" rx="10" ry="6" fill="{shoe}"/>')


def arms(skin=SK, y=125):
    return (f'<ellipse cx="68" cy="{y}" rx="8" ry="16" fill="{skin}" transform="rotate(25 68 {y})"/>'
            f'<ellipse cx="132" cy="{y}" rx="8" ry="16" fill="{skin}" transform="rotate(-25 132 {y})"/>')


def dress(c, c2='#fff', dots=False):
    s = f'<path d="M80,104 L120,104 L144,160 Q100,172 56,160 Z" fill="{c}"/><path d="M86,104 Q100,116 114,104 Z" fill="{c2}"/>'
    if dots:
        s += ''.join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{c2}" opacity=".9"/>' for x, y in [(90, 128), (110, 124), (100, 142), (78, 150), (122, 150), (96, 158), (112, 160)])
    return s


def doll(hair, dress_c, back, front, extra='', dots=False, shoe='#C2185B'):
    return svg(back + legs(shoe=shoe) + arms() + dress(dress_c, dots=dots) + face(100, 74, 36) + front + extra)


S = {}
# --- dolls ---
H1 = '#F7C948'
S['doll_braids'] = doll(H1, '#FF8FC7',
    back=''.join(f'<ellipse cx="{x}" cy="{y}" rx="11" ry="10" fill="{H1}"/>' for x in (58, 142) for y in (86, 104, 122, 138)) + f'<circle cx="100" cy="68" r="42" fill="{H1}"/>',
    front=f'<path d="M62,74 Q64,34 100,32 Q136,34 138,74 Q124,52 104,56 Q96,46 84,56 Q70,58 62,74 Z" fill="{H1}"/>' + bow(58, 152, .8) + bow(142, 152, .8),
    extra='<path d="M100,140 l-7,-7 a5,5 0 0 1 7,-7 a5,5 0 0 1 7,7 Z" fill="#fff"/>')
H2 = '#8B5A3C'
curls = ''.join(f'<circle cx="{100 + 44 * __import__("math").cos(a)}" cy="{70 + 44 * __import__("math").sin(a)}" r="15" fill="{H2}"/>' for a in [i * 0.42 - 3.6 for i in range(10)])
S['doll_curls'] = doll(H2, '#B99BF2', back=curls + f'<circle cx="100" cy="70" r="42" fill="{H2}"/>',
    front=f'<path d="M64,72 Q66,36 100,34 Q134,36 136,72 Q128,56 116,58 Q108,48 100,56 Q90,48 82,58 Q70,56 64,72 Z" fill="{H2}"/>' + bow(124, 40, .7, '#FFD54F'), dots=True, shoe='#7C4DEB')
H3 = '#2B2550'
S['doll_buns'] = doll(H3, '#FFD54F', back=f'<circle cx="62" cy="40" r="18" fill="{H3}"/><circle cx="138" cy="40" r="18" fill="{H3}"/><circle cx="100" cy="70" r="40" fill="{H3}"/>',
    front=f'<path d="M64,70 Q68,36 100,36 Q132,36 136,70 L122,56 L110,62 L100,52 L90,62 L78,56 Z" fill="{H3}"/>' + bow(62, 26, .55, '#FF5FA2') + bow(138, 26, .55, '#FF5FA2'),
    extra='<path d="M70,160 Q100,170 130,160" stroke="#F2A900" stroke-width="4" fill="none"/>' + sparkle(100, 136, 7), shoe='#FF5FA2')
# princess
S['princess'] = svg(f'<path d="M60,70 Q56,130 66,150 L134,150 Q144,130 140,70 Z" fill="{H1}"/><circle cx="100" cy="70" r="42" fill="{H1}"/>'
    + arms(y=122) + '<path d="M82,102 L118,102 L122,124 Q160,170 150,186 Q100,196 50,186 Q40,170 78,124 Z" fill="#9C6ADE"/>'
    '<path d="M60,176 Q100,190 140,176" stroke="#E7D3FF" stroke-width="5" fill="none"/><circle cx="80" cy="112" r="10" fill="#B794F4"/><circle cx="120" cy="112" r="10" fill="#B794F4"/>'
    + face(100, 74, 36) + f'<path d="M64,72 Q66,36 100,34 Q134,36 136,72 Q120,50 100,54 Q80,50 64,72 Z" fill="{H1}"/>'
    '<path d="M74,34 L80,10 L92,26 L100,6 L108,26 L120,10 L126,34 Z" fill="#FFD54F" stroke="#F2A900" stroke-width="2" stroke-linejoin="round"/>'
    '<circle cx="100" cy="24" r="4" fill="#FF5FA2"/><circle cx="84" cy="28" r="3" fill="#4FC3F7"/><circle cx="116" cy="28" r="3" fill="#4FC3F7"/>' + sparkle(150, 150, 8, '#FFD54F') + sparkle(48, 150, 6, '#B794F4'), t='translate(6,10) scale(.94)')
# mermaid
HR = '#FF7043'
S['mermaid'] = svg(f'<path d="M58,70 Q46,120 62,140 Q76,120 76,96 Z" fill="{HR}"/><path d="M142,70 Q154,120 138,140 Q124,120 124,96 Z" fill="{HR}"/><circle cx="100" cy="70" r="42" fill="{HR}"/>'
    '<path d="M80,118 Q100,112 120,118 Q128,150 150,160 Q138,176 112,170 Q84,160 80,118 Z" fill="#2EC4B6"/>'
    '<path d="M146,158 Q172,140 182,150 Q168,160 160,170 Q172,182 162,192 Q150,176 140,168 Z" fill="#26A69A"/>'
    + ''.join(f'<path d="M{x},{y} q6,6 12,0" stroke="#B2F5EA" stroke-width="2.5" fill="none"/>' for x, y in [(90, 128), (104, 132), (96, 142), (110, 146), (120, 156)])
    + f'<rect x="84" y="100" width="32" height="22" rx="10" fill="{SK}"/>' + arms(y=118)
    + '<circle cx="92" cy="112" r="7" fill="#B794F4"/><circle cx="108" cy="112" r="7" fill="#B794F4"/>' + face(100, 74, 36)
    + f'<path d="M64,72 Q66,36 100,34 Q134,36 136,72 Q122,46 104,54 Q86,44 64,72 Z" fill="{HR}"/>' + star(126, 44, 9, '#FFD54F') + sparkle(40, 170, 7, '#4FC3F7') + sparkle(170, 104, 6, '#B794F4'), t='translate(4,4) scale(.95)')
# fairy
S['fairy'] = svg('<ellipse cx="60" cy="100" rx="34" ry="22" fill="#BFE9FF" stroke="#fff" stroke-width="3" transform="rotate(-30 60 100)"/><ellipse cx="140" cy="100" rx="34" ry="22" fill="#BFE9FF" stroke="#fff" stroke-width="3" transform="rotate(30 140 100)"/>'
    '<ellipse cx="66" cy="134" rx="22" ry="14" fill="#D7C4FF" stroke="#fff" stroke-width="3" transform="rotate(25 66 134)"/><ellipse cx="134" cy="134" rx="22" ry="14" fill="#D7C4FF" stroke="#fff" stroke-width="3" transform="rotate(-25 134 134)"/>'
    + f'<circle cx="100" cy="70" r="41" fill="{H2}"/>' + legs(shoe='#26A69A') + arms()
    + '<path d="M80,104 L120,104 L140,156 L130,150 L122,160 L112,152 L100,162 L88,152 L78,160 L70,150 L60,156 Z" fill="#7EE0C3"/>'
    + face(100, 74, 36) + f'<path d="M64,80 Q60,36 100,34 Q140,36 136,80 Q132,56 100,54 Q68,56 64,80 Z" fill="{H2}"/>'
    + '<line x1="140" y1="132" x2="168" y2="84" stroke="#FFD54F" stroke-width="5" stroke-linecap="round"/>' + star(170, 78, 14) + sparkle(150, 52, 6, '#FF8FC7') + sparkle(184, 108, 5, '#B794F4') + bow(100, 36, .5, '#FF5FA2'), t='translate(4,6) scale(.94)')
# ballerina
S['ballerina'] = svg(f'<circle cx="100" cy="30" r="16" fill="{H2}"/><circle cx="100" cy="72" r="40" fill="{H2}"/>'
    + f'<rect x="88" y="140" width="10" height="40" rx="5" fill="{SK}"/><rect x="102" y="140" width="10" height="40" rx="5" fill="{SK}"/>'
    '<path d="M86,182 L98,182 L96,190 L88,190 Z" fill="#FF8FC7"/><path d="M102,182 L114,182 L112,190 L104,190 Z" fill="#FF8FC7"/>'
    + f'<ellipse cx="60" cy="112" rx="24" ry="7" fill="{SK}" transform="rotate(-25 60 112)"/><ellipse cx="140" cy="112" rx="24" ry="7" fill="{SK}" transform="rotate(25 140 112)"/>'
    '<path d="M84,102 L116,102 L118,136 L82,136 Z" fill="#FF8FC7"/>'
    '<path d="M44,140 Q60,124 100,126 Q140,124 156,140 Q146,150 132,146 Q120,156 100,150 Q80,156 68,146 Q54,150 44,140 Z" fill="#FFC2E0" stroke="#FF8FC7" stroke-width="3"/>'
    + face(100, 74, 36) + f'<path d="M64,74 Q64,38 100,36 Q136,38 136,74 Q118,52 100,52 Q82,52 64,74 Z" fill="{H2}"/>' + bow(100, 22, .5, '#FF8FC7') + sparkle(160, 70, 7, '#FFD54F') + sparkle(40, 80, 6, '#FFD54F'))
# teddy
BR, BL = '#C68B59', '#E8C3A0'
S['teddy'] = svg(f'<circle cx="66" cy="46" r="16" fill="{BR}"/><circle cx="134" cy="46" r="16" fill="{BR}"/><circle cx="66" cy="46" r="8" fill="{BL}"/><circle cx="134" cy="46" r="8" fill="{BL}"/>'
    f'<ellipse cx="100" cy="146" rx="42" ry="38" fill="{BR}"/><ellipse cx="100" cy="152" rx="24" ry="22" fill="{BL}"/>'
    f'<circle cx="62" cy="134" r="13" fill="{BR}"/><circle cx="138" cy="134" r="13" fill="{BR}"/><ellipse cx="74" cy="182" rx="16" ry="11" fill="{BR}"/><ellipse cx="126" cy="182" rx="16" ry="11" fill="{BR}"/>'
    f'<circle cx="100" cy="80" r="40" fill="{BR}"/><ellipse cx="100" cy="94" rx="17" ry="13" fill="{BL}"/><ellipse cx="100" cy="88" rx="7" ry="5" fill="{INK}"/>'
    f'<path d="M94,98 Q100,104 106,98" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    f'<circle cx="84" cy="74" r="5.5" fill="{INK}"/><circle cx="116" cy="74" r="5.5" fill="{INK}"/><circle cx="86" cy="72" r="2" fill="#fff"/><circle cx="118" cy="72" r="2" fill="#fff"/>'
    '<ellipse cx="72" cy="90" rx="7" ry="4" fill="#FF8FB1" opacity=".7"/><ellipse cx="128" cy="90" rx="7" ry="4" fill="#FF8FB1" opacity=".7"/>' + bow(100, 120, 1.1, '#FF5FA2')
    + '<path d="M100,160 l-8,-8 a5.5,5.5 0 0 1 8,-8 a5.5,5.5 0 0 1 8,8 Z" fill="#FF8FB1"/>')
# bunny
W, WO = '#FFFFFF', '#E3D6F5'
S['bunny'] = svg(f'<ellipse cx="80" cy="44" rx="13" ry="36" fill="{W}" stroke="{WO}" stroke-width="3" transform="rotate(-10 80 44)"/><ellipse cx="122" cy="44" rx="13" ry="36" fill="{W}" stroke="{WO}" stroke-width="3" transform="rotate(12 122 44)"/>'
    '<ellipse cx="80" cy="46" rx="6" ry="26" fill="#FFC2E0" transform="rotate(-10 80 46)"/><ellipse cx="122" cy="46" rx="6" ry="26" fill="#FFC2E0" transform="rotate(12 122 46)"/>'
    f'<ellipse cx="100" cy="150" rx="40" ry="36" fill="{W}" stroke="{WO}" stroke-width="3"/><ellipse cx="74" cy="182" rx="15" ry="9" fill="{W}" stroke="{WO}" stroke-width="3"/><ellipse cx="126" cy="182" rx="15" ry="9" fill="{W}" stroke="{WO}" stroke-width="3"/>'
    f'<circle cx="100" cy="96" r="38" fill="{W}" stroke="{WO}" stroke-width="3"/>'
    f'<circle cx="86" cy="92" r="5.5" fill="{INK}"/><circle cx="114" cy="92" r="5.5" fill="{INK}"/><circle cx="88" cy="90" r="2" fill="#fff"/><circle cx="116" cy="90" r="2" fill="#fff"/>'
    f'<ellipse cx="100" cy="104" rx="5" ry="3.5" fill="#FF8FB1"/><path d="M94,110 Q100,116 106,110" stroke="{INK}" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    '<ellipse cx="76" cy="106" rx="7" ry="4" fill="#FF8FB1" opacity=".7"/><ellipse cx="124" cy="106" rx="7" ry="4" fill="#FF8FB1" opacity=".7"/>'
    + bow(116, 66, .8, '#B99BF2') + '<path d="M86,148 L114,148 L100,176 Z" fill="#FF8A3D"/><path d="M96,148 l-4,-10 M100,148 l0,-12 M104,148 l4,-10" stroke="#22B573" stroke-width="4" stroke-linecap="round"/>'
    f'<ellipse cx="80" cy="152" rx="9" ry="8" fill="{W}" stroke="{WO}" stroke-width="2.5"/><ellipse cx="120" cy="152" rx="9" ry="8" fill="{W}" stroke="{WO}" stroke-width="2.5"/>')
# panda
S['panda'] = svg(f'<circle cx="68" cy="52" r="16" fill="{INK}"/><circle cx="132" cy="52" r="16" fill="{INK}"/>'
    f'<ellipse cx="100" cy="148" rx="40" ry="36" fill="#fff" stroke="{WO}" stroke-width="3"/><ellipse cx="64" cy="140" rx="13" ry="20" fill="{INK}" transform="rotate(20 64 140)"/><ellipse cx="136" cy="140" rx="13" ry="20" fill="{INK}" transform="rotate(-20 136 140)"/>'
    f'<ellipse cx="76" cy="182" rx="15" ry="10" fill="{INK}"/><ellipse cx="124" cy="182" rx="15" ry="10" fill="{INK}"/>'
    f'<circle cx="100" cy="88" r="40" fill="#fff" stroke="{WO}" stroke-width="3"/><ellipse cx="84" cy="86" rx="10" ry="13" fill="{INK}" transform="rotate(25 84 86)"/><ellipse cx="116" cy="86" rx="10" ry="13" fill="{INK}" transform="rotate(-25 116 86)"/>'
    '<circle cx="85" cy="85" r="4" fill="#fff"/><circle cx="115" cy="85" r="4" fill="#fff"/>'
    f'<ellipse cx="100" cy="102" rx="6" ry="4" fill="{INK}"/><path d="M94,108 Q100,114 106,108" stroke="{INK}" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    '<ellipse cx="74" cy="104" rx="7" ry="4" fill="#FF8FB1" opacity=".7"/><ellipse cx="126" cy="104" rx="7" ry="4" fill="#FF8FB1" opacity=".7"/>'
    '<path d="M100,170 l-20,-20 a12,12 0 0 1 20,-14 a12,12 0 0 1 20,14 Z" fill="#FF5FA2"/>')
# castle
S['castle'] = svg('<rect x="58" y="96" width="84" height="88" fill="#FFC2E0"/><rect x="32" y="80" width="32" height="104" fill="#FFB3D9"/><rect x="136" y="80" width="32" height="104" fill="#FFB3D9"/>'
    '<rect x="84" y="62" width="32" height="40" fill="#FFB3D9"/>'
    '<polygon points="28,82 48,36 68,82" fill="#9C6ADE"/><polygon points="132,82 152,36 172,82" fill="#9C6ADE"/><polygon points="80,64 100,16 120,64" fill="#B794F4"/>'
    '<line x1="100" y1="16" x2="100" y2="4" stroke="#7C4DEB" stroke-width="3"/><path d="M100,4 L114,8 L100,12 Z" fill="#FF5FA2"/>'
    '<line x1="48" y1="36" x2="48" y2="26" stroke="#7C4DEB" stroke-width="3"/><path d="M48,26 L58,29 L48,32 Z" fill="#FFD54F"/>'
    '<line x1="152" y1="36" x2="152" y2="26" stroke="#7C4DEB" stroke-width="3"/><path d="M152,26 L162,29 L152,32 Z" fill="#FFD54F"/>'
    '<path d="M84,184 L84,152 Q100,134 116,152 L116,184 Z" fill="#7C4DEB"/><circle cx="110" cy="166" r="2.5" fill="#FFD54F"/>'
    '<path d="M42,110 Q48,102 54,110 L54,124 L42,124 Z" fill="#7FD3FF"/><path d="M146,110 Q152,102 158,110 L158,124 L146,124 Z" fill="#7FD3FF"/><path d="M94,80 Q100,72 106,80 L106,92 L94,92 Z" fill="#7FD3FF"/>'
    '<path d="M100,128 l-7,-7 a5,5 0 0 1 7,-7 a5,5 0 0 1 7,7 Z" fill="#FF5FA2"/>' + sparkle(20, 40, 6, '#FFD54F') + sparkle(184, 120, 6, '#FFD54F'), t='translate(8,14) scale(.92)')
# wand
S['wand'] = svg('<path d="M70,168 Q50,150 64,138 Q78,150 60,178" stroke="#FF8FC7" stroke-width="6" fill="none" stroke-linecap="round"/>'
    '<line x1="62" y1="172" x2="118" y2="96" stroke="#8B5CF6" stroke-width="11" stroke-linecap="round"/><line x1="62" y1="172" x2="118" y2="96" stroke="#B794F4" stroke-width="4" stroke-linecap="round" stroke-dasharray="6 10"/>'
    + star(126, 76, 42, '#FFD54F', face_=True) + sparkle(176, 40, 9, '#7FD3FF') + sparkle(178, 110, 7, '#FF8FC7') + sparkle(66, 50, 8, '#B794F4') + sparkle(150, 150, 6, '#7FD3FF'))
# handbag
S['handbag'] = svg('<path d="M70,84 Q70,40 100,40 Q130,40 130,84" stroke="#C2185B" stroke-width="9" fill="none" stroke-linecap="round"/>'
    '<path d="M44,90 L156,90 L146,170 Q100,182 54,170 Z" fill="#FF8FC7"/><path d="M44,90 L156,90 L150,122 Q100,138 50,122 Z" fill="#FFB3D9"/>'
    '<path d="M100,138 l-12,-12 a8,8 0 0 1 12,-11 a8,8 0 0 1 12,11 Z" fill="#FFD54F" stroke="#F2A900" stroke-width="2"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#fff" opacity=".8"/>' for x, y in [(66, 150), (86, 160), (114, 160), (134, 150), (76, 140), (124, 140)]) + sparkle(160, 60, 8, '#FFD54F') + sparkle(40, 66, 6, '#B794F4'))
# dress on hanger
S['dress'] = svg('<path d="M100,30 Q100,16 110,18 Q118,22 112,30" stroke="#8B8FA8" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M100,32 L54,54 L146,54 Z" fill="none" stroke="#8B8FA8" stroke-width="5" stroke-linejoin="round"/>'
    '<path d="M78,50 Q100,64 122,50 L128,60 L118,104 L82,104 L72,60 Z" fill="#B794F4"/>'
    '<path d="M82,104 L118,104 Q156,150 160,180 Q100,192 40,180 Q44,150 82,104 Z" fill="#D7C4FF"/>'
    '<path d="M50,172 Q100,186 150,172" stroke="#fff" stroke-width="5" fill="none" stroke-dasharray="2 10" stroke-linecap="round"/>'
    + bow(100, 104, 1, '#FF5FA2') + sparkle(80, 140, 6) + sparkle(120, 150, 7) + sparkle(100, 76, 5) + sparkle(170, 90, 8, '#FFD54F'))
# pram with doll
S['pram'] = svg('<path d="M36,96 L164,96 Q164,152 100,152 Q36,152 36,96 Z" fill="#FF8FC7"/><path d="M36,96 Q40,40 96,36 L100,96 Z" fill="#C2185B"/>'
    '<path d="M48,92 Q52,52 92,46" stroke="#FFB3D9" stroke-width="4" fill="none"/>'
    '<path d="M164,96 L176,70 L190,70" stroke="#8B8FA8" stroke-width="6" fill="none" stroke-linecap="round"/>'
    + face(124, 84, 20) + '<path d="M104,80 Q106,60 124,58 Q142,60 144,80 Q134,68 124,70 Q114,68 104,80 Z" fill="#F7C948"/>'
    '<circle cx="62" cy="172" r="16" fill="#7C4DEB"/><circle cx="62" cy="172" r="6" fill="#E7D3FF"/><circle cx="138" cy="172" r="16" fill="#7C4DEB"/><circle cx="138" cy="172" r="6" fill="#E7D3FF"/>'
    '<path d="M60,152 L62,160 M140,152 L138,160" stroke="#8B8FA8" stroke-width="4"/>'
    '<path d="M70,120 l-6,-6 a4,4 0 0 1 6,-6 a4,4 0 0 1 6,6 Z" fill="#fff"/><path d="M96,124 l-6,-6 a4,4 0 0 1 6,-6 a4,4 0 0 1 6,6 Z" fill="#fff"/><path d="M122,120 l-6,-6 a4,4 0 0 1 6,-6 a4,4 0 0 1 6,6 Z" fill="#fff"/>')
# swan
S['swan'] = svg('<path d="M24,168 Q44,156 64,168 T104,168 T144,168 T184,168" stroke="#4FC3F7" stroke-width="8" fill="none" stroke-linecap="round"/>'
    f'<path d="M40,140 Q60,170 120,164 Q170,158 168,120 Q150,138 126,132 Q100,124 86,132 Q60,138 40,140 Z" fill="#fff" stroke="{WO}" stroke-width="3"/>'
    f'<path d="M150,122 Q176,100 150,92 Q136,110 128,126 Z" fill="#F4EEFF" stroke="{WO}" stroke-width="3"/>'
    f'<path d="M94,134 Q78,96 92,66 Q104,44 88,34" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M94,134 Q78,96 92,66 Q104,44 88,34" stroke="{WO}" stroke-width="2" fill="none" stroke-linecap="round" opacity=".6"/>'
    f'<circle cx="80" cy="38" r="16" fill="#fff" stroke="{WO}" stroke-width="3"/><path d="M64,38 L48,44 L64,48 Z" fill="#FF8A3D"/><circle cx="78" cy="35" r="3.5" fill="{INK}"/>'
    '<ellipse cx="86" cy="44" rx="5" ry="3" fill="#FF8FB1" opacity=".8"/>'
    '<path d="M70,22 L74,10 L80,18 L86,8 L90,20 Z" fill="#FFD54F" stroke="#F2A900" stroke-width="1.5" stroke-linejoin="round"/>' + sparkle(160, 50, 7, '#FFD54F') + sparkle(30, 110, 6, '#B794F4'))


def pony(body, dark, mane, mark):
    tail = ''.join(f'<path d="M150,{116 + i * 4} Q182,{120 + i * 8} {172 + i * 4},{164 + i * 6}" stroke="{c}" stroke-width="10" fill="none" stroke-linecap="round"/>' for i, c in enumerate(mane))
    manes = ''.join(f'<path d="M{80 + i * 5},{40 + i * 3} Q{104 + i * 4},{66 + i * 2} {96 + i * 3},{110}" stroke="{c}" stroke-width="10" fill="none" stroke-linecap="round"/>' for i, c in enumerate(mane))
    return svg(tail
        + ''.join(f'<rect x="{x}" y="138" width="17" height="42" rx="8" fill="{body}"/><rect x="{x}" y="170" width="17" height="12" rx="5" fill="{dark}"/>' for x in (72, 94, 122, 144))
        + f'<ellipse cx="114" cy="126" rx="52" ry="32" fill="{body}"/><path d="M66,124 L98,112 L92,66 L60,74 Z" fill="{body}"/>'
        + f'<path d="M66,46 L74,24 L88,46 Z" fill="{body}"/><path d="M72,42 L75,32 L82,42 Z" fill="{dark}"/>'
        + f'<circle cx="64" cy="68" r="30" fill="{body}"/><ellipse cx="42" cy="84" rx="20" ry="15" fill="{body}"/><ellipse cx="38" cy="84" rx="2.5" ry="3.5" fill="{dark}"/>'
        + manes + f'<path d="M58,44 Q72,30 90,40 Q76,44 72,56 Q66,46 58,44 Z" fill="{mane[0]}"/>'
        + f'<ellipse cx="62" cy="66" rx="8" ry="10" fill="{INK}"/><circle cx="65" cy="62" r="3" fill="#fff"/><path d="M53,56 L50,52 M58,54 L57,49" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
        + f'<ellipse cx="72" cy="84" rx="7" ry="4" fill="#FF8FB1" opacity=".75"/><path d="M38,92 Q46,98 54,92" stroke="{INK}" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
        + mark)


S['pony_pink'] = pony('#FFC2E0', '#E97FB5', ['#FF6B9A', '#FFD54F', '#7EC8FF'], star(126, 120, 11))
S['pony_blue'] = pony('#BDE3FF', '#6AAEE0', ['#B794F4', '#FF8FC7', '#7EE0C3'], '<path d="M126,132 l-10,-10 a7,7 0 0 1 10,-9 a7,7 0 0 1 10,9 Z" fill="#FF5FA2"/>')
S['pony_lilac'] = pony('#E2D3FF', '#A98BE0', ['#FF8A3D', '#FFD54F', '#FF5FA2'], sparkle(124, 122, 12, '#FFD54F') + sparkle(138, 132, 6, '#fff'))

for k, v in S.items():
    open(os.path.join(OUT, k + '.svg'), 'w').write(v)
print(len(S), 'stickers')
