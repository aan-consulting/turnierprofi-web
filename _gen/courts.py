"""Spielfeld-Illustrationen (Draufsicht) für die Sportarten-Seiten – reines SVG."""

W, H = 1200, 700


def wrap(body, bg1, bg2, glow, field=None):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">
<defs>
 <radialGradient id="bg" cx="70%" cy="20%" r="95%"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></radialGradient>
 <radialGradient id="gl" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{glow}" stop-opacity=".55"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient>
 <linearGradient id="sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></linearGradient>
 <filter id="blur" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="18"/></filter>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
{field or ''}
<g fill="none" stroke="#fff" stroke-opacity=".88" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{body}</g>
<rect width="{W}" height="{H}" fill="url(#sh)"/>
</svg>'''


def stripes(x, y, w, h, n, c1, c2, vertical=True):
    out = []
    for i in range(n):
        if vertical:
            out.append(f'<rect x="{x + i * w / n:.1f}" y="{y}" width="{w / n + .5:.1f}" height="{h}" fill="{c1 if i % 2 else c2}"/>')
        else:
            out.append(f'<rect x="{x}" y="{y + i * h / n:.1f}" width="{w}" height="{h / n + .5:.1f}" fill="{c1 if i % 2 else c2}"/>')
    return ''.join(out)


def ball_foot(cx, cy, r):
    return f'''<g transform="translate({cx} {cy})"><circle r="{r * 1.9}" fill="url(#gl)" filter="url(#blur)"/><circle r="{r}" fill="#f4f7f2"/>
<path d="M0 {-r * .42} {r * .4} {-r * .13} {r * .25} {r * .34} {-r * .25} {r * .34} {-r * .4} {-r * .13}Z" fill="#111"/>
<path d="M0 {-r * .42}V{-r * .95}M{r * .4} {-r * .13}L{r * .92} {-r * .3}M{r * .25} {r * .34}L{r * .55} {r * .78}M{-r * .25} {r * .34}L{-r * .55} {r * .78}M{-r * .4} {-r * .13}L{-r * .92} {-r * .3}" stroke="#111" stroke-width="{r * .08}" fill="none"/></g>'''


def ball_simple(cx, cy, r, fill, seam=None, sw=3):
    s = f'<g transform="translate({cx} {cy})"><circle r="{r * 2}" fill="url(#gl)" filter="url(#blur)"/><circle r="{r}" fill="{fill}"/>'
    if seam:
        s += f'<path d="{seam}" fill="none" stroke="#111" stroke-opacity=".6" stroke-width="{sw}"/>'
    return s + '</g>'


def court(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4"/>'


def football():
    x, y, w, h = 110, 80, 980, 540
    f = stripes(x, y, w, h, 12, '#1c6b33', '#1f7a3a')
    cy = y + h / 2
    b = court(x, y, w, h) + f'<path d="M{x + w / 2} {y}V{y + h}"/><circle cx="{x + w / 2}" cy="{cy}" r="80"/><circle cx="{x + w / 2}" cy="{cy}" r="5" fill="#fff"/>'
    for side in (0, 1):
        sx = x if side == 0 else x + w
        d = 1 if side == 0 else -1
        b += f'<path d="M{sx} {cy - 170}h{d * 150}v340h{-d * 150}M{sx} {cy - 75}h{d * 55}v150h{-d * 55}"/>'
        b += f'<path d="M{sx + d * 150} {cy - 60}a85 85 0 0 {1 if side == 0 else 0} 0 120"/>'
        b += f'<path d="M{sx} {cy - 32}h{-d * 22}v64h{d * 22}" stroke-width="4"/>'
    return wrap(b + ball_foot(x + w * .63, cy - 40, 30), '#0f3d24', '#061a10', '#c8ff3d', f)


def futsal():
    x, y, w, h = 150, 110, 900, 480
    f = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1d4f8f"/><rect x="{x + 60}" y="{y + 60}" width="{w - 120}" height="{h - 120}" fill="#2463ad" opacity=".55"/>'
    cy = y + h / 2
    b = court(x, y, w, h) + f'<path d="M{x + w / 2} {y}V{y + h}"/><circle cx="{x + w / 2}" cy="{cy}" r="60"/>'
    for side in (0, 1):
        sx = x if side == 0 else x + w
        d = 1 if side == 0 else -1
        b += f'<path d="M{sx} {cy - 150}a120 120 0 0 {1 if side == 0 else 0} {d * 120} 120v60a120 120 0 0 {1 if side == 0 else 0} {-d * 120} 120"/>'
        b += f'<circle cx="{sx + d * 120}" cy="{cy}" r="4" fill="#fff"/><path d="M{sx} {cy - 30}h{-d * 18}v60h{d * 18}" stroke-width="4"/>'
    return wrap(b + ball_foot(x + w * .38, cy + 60, 26), '#12305c', '#060f1f', '#7ec8ff', f)


def handball():
    x, y, w, h = 150, 110, 900, 480
    f = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1f5fae"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#sh)"/>'
    cy = y + h / 2
    zones = ''
    b = court(x, y, w, h) + f'<path d="M{x + w / 2} {y}V{y + h}"/>'
    for side in (0, 1):
        sx = x if side == 0 else x + w
        d = 1 if side == 0 else -1
        sw = 1 if side == 0 else 0
        zones += f'<path d="M{sx} {cy - 180}a130 130 0 0 {sw} {d * 130} 130v100a130 130 0 0 {sw} {-d * 130} 130Z" fill="#f2b33d" opacity=".9"/>'
        b += f'<path d="M{sx} {cy - 180}a130 130 0 0 {sw} {d * 130} 130v100a130 130 0 0 {sw} {-d * 130} 130"/>'
        b += f'<path d="M{sx} {cy - 235}a185 185 0 0 {sw} {d * 185} 185v100a185 185 0 0 {sw} {-d * 185} 185" stroke-dasharray="14 14"/>'
        b += f'<path d="M{sx + d * 150} {cy - 8}v16" /><path d="M{sx} {cy - 30}h{-d * 18}v60h{d * 18}" stroke-width="4"/>'
    seam = 'M-24 -8C-8 -4 8 -4 24 -8M-24 8C-8 4 8 4 24 8M0 -26V26'
    return wrap(b + ball_simple(x + w * .6, cy - 70, 28, '#f6f2e8', seam), '#123a6b', '#061226', '#ffd166', f + zones)


def hockey():
    x, y, w, h = 150, 110, 900, 480
    f = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1b7a6c"/>'
    cy = y + h / 2
    b = court(x, y, w, h) + f'<path d="M{x + w / 2} {y}V{y + h}"/><circle cx="{x + w / 2}" cy="{cy}" r="6" fill="#fff"/>'
    for side in (0, 1):
        sx = x if side == 0 else x + w
        d = 1 if side == 0 else -1
        sw = 1 if side == 0 else 0
        b += f'<path d="M{sx} {cy - 190}a170 170 0 0 {sw} {d * 170} 170v40a170 170 0 0 {sw} {-d * 170} 170"/><circle cx="{sx + d * 110}" cy="{cy}" r="5" fill="#fff"/>'
        b += f'<path d="M{sx} {cy - 30}h{-d * 18}v60h{d * 18}" stroke-width="4"/>'
    stick = f'<path d="M{x + w * .66} {y + 70}L{x + w * .55} {cy + 40}q-10 26 -40 18" stroke="#e9eef0" stroke-width="12" fill="none" stroke-linecap="round"/>'
    return wrap(b + stick + ball_simple(x + w * .47, cy + 70, 14, '#fff'), '#0f3f3a', '#04130f', '#7cf2d6', f)


def basketball():
    x, y, w, h = 130, 95, 940, 510
    f = stripes(x, y, w, h, 18, '#b9783f', '#c4844a', vertical=False)
    cy = y + h / 2
    b = court(x, y, w, h) + f'<path d="M{x + w / 2} {y}V{y + h}"/><circle cx="{x + w / 2}" cy="{cy}" r="70"/>'
    keys = ''
    for side in (0, 1):
        sx = x if side == 0 else x + w
        d = 1 if side == 0 else -1
        sw = 1 if side == 0 else 0
        keys += f'<rect x="{sx if side == 0 else sx - 190}" y="{cy - 70}" width="190" height="140" fill="#8f3f2a" opacity=".85"/>'
        b += f'<path d="M{sx} {cy - 70}h{d * 190}v140h{-d * 190}"/><path d="M{sx + d * 190} {cy - 70}a70 70 0 0 {sw} 0 140"/>'
        b += f'<path d="M{sx} {cy - 225}h{d * 60}a235 235 0 0 {sw} 0 450h{-d * 60}"/><circle cx="{sx + d * 52}" cy="{cy}" r="14"/>'
    seam = 'M-30 0H30M0 -30V30M-21 -21C-8 -8 -8 8 -21 21M21 -21C8 -8 8 8 21 21'
    return wrap(b + ball_simple(x + w * .36, cy - 40, 30, '#e86b2b', seam, 2.5), '#5a2d14', '#1a0b04', '#ffb36b', f + keys)


def volleyball(beach=False):
    x, y, w, h = 210, 130, 780, 440 if not beach else 440
    cy = y + h / 2
    if beach:
        f = f'<rect x="{x - 80}" y="{y - 60}" width="{w + 160}" height="{h + 120}" fill="#e2c48a" opacity=".95"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e9cf98"/>'
        bg = ('#a77b3d', '#3b2a12', '#fff1b8')
    else:
        f = f'<rect x="{x - 70}" y="{y - 55}" width="{w + 140}" height="{h + 110}" fill="#2a6dc0"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f0a040"/>'
        bg = ('#163b6e', '#071427', '#ffd27a')
    b = court(x, y, w, h)
    if not beach:
        b += f'<path d="M{x + w / 2 - 130} {y}V{y + h}M{x + w / 2 + 130} {y}V{y + h}"/>'
    net = f'<path d="M{x + w / 2} {y - 40}V{y + h + 40}" stroke="#fff" stroke-width="12" stroke-opacity=".95"/><path d="M{x + w / 2} {y - 40}V{y + h + 40}" stroke="#1b1b1b" stroke-width="4" stroke-dasharray="6 8"/>'
    seam = 'M-26 -10C-10 -22 12 -20 26 -6M-20 18C-6 2 2 -14 -2 -28M4 28C8 10 20 2 28 4'
    ball = ball_simple(x + w * .3, cy - 60, 30, '#f7f4ea', seam, 3) + f'<circle cx="{x + w * .3}" cy="{cy - 60}" r="30" fill="none" stroke="#2a6dc0" stroke-width="5" stroke-dasharray="20 40" opacity=".8"/>'
    return wrap(b + net + ball, bg[0], bg[1], bg[2], f)


def padel():
    x, y, w, h = 160, 120, 880, 460
    f = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#2a5cc4"/>'
    cy = y + h / 2
    glass = f'<rect x="{x - 22}" y="{y - 22}" width="{w + 44}" height="{h + 44}" rx="10" fill="none" stroke="#bfe3ff" stroke-opacity=".45" stroke-width="10"/>'
    b = court(x, y, w, h) + f'<path d="M{x + 160} {y}V{y + h}M{x + w - 160} {y}V{y + h}M{x + 160} {cy}H{x + w - 160}"/>'
    net = f'<path d="M{x + w / 2} {y - 10}V{y + h + 10}" stroke="#fff" stroke-width="10"/><path d="M{x + w / 2} {y - 10}V{y + h + 10}" stroke="#111" stroke-width="3" stroke-dasharray="5 7"/>'
    paddle = f'<g transform="translate({x + w * .72} {cy - 40}) rotate(28)"><rect x="-55" y="-85" width="110" height="140" rx="50" fill="#111a24" stroke="#c8ff3d" stroke-width="6"/>' + ''.join(f'<circle cx="{cx}" cy="{cy2}" r="5" fill="#c8ff3d" opacity=".75"/>' for cx in (-22, 0, 22) for cy2 in (-45, -20, 5)) + '<rect x="-14" y="55" width="28" height="70" rx="10" fill="#111a24" stroke="#c8ff3d" stroke-width="6"/></g>'
    seam = 'M-17 -10C-6 -4 -6 4 -17 10M17 -10C6 -4 6 4 17 10'
    return wrap(glass + b + net + paddle + ball_simple(x + w * .3, cy + 70, 20, '#e4ff3a', seam, 2.5), '#11306b', '#050d20', '#c8ff3d', f)


def tennis():
    x, y, w, h = 140, 110, 920, 480
    f = f'<rect x="{x - 60}" y="{y - 50}" width="{w + 120}" height="{h + 100}" fill="#b5532c"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#c4603a"/>'
    cy = y + h / 2
    b = court(x, y, w, h) + f'<path d="M{x} {y + 60}H{x + w}M{x} {y + h - 60}H{x + w}M{x + 215} {y + 60}V{y + h - 60}M{x + w - 215} {y + 60}V{y + h - 60}M{x + 215} {cy}H{x + w - 215}M{x} {cy}h18M{x + w} {cy}h-18"/>'
    net = f'<path d="M{x + w / 2} {y - 30}V{y + h + 30}" stroke="#fff" stroke-width="10"/><path d="M{x + w / 2} {y - 30}V{y + h + 30}" stroke="#111" stroke-width="3" stroke-dasharray="5 7"/>'
    seam = 'M-17 -10C-6 -4 -6 4 -17 10M17 -10C6 -4 6 4 17 10'
    return wrap(b + net + ball_simple(x + w * .68, cy - 80, 20, '#e4ff3a', seam, 2.5), '#6b2a14', '#1f0a04', '#ffd27a', f)


def badminton():
    x, y, w, h = 170, 120, 860, 460
    f = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1f8a57"/>'
    cy = y + h / 2
    b = court(x, y, w, h) + f'<path d="M{x} {y + 35}H{x + w}M{x} {y + h - 35}H{x + w}M{x + 55} {y}V{y + h}M{x + w - 55} {y}V{y + h}M{x + w / 2 - 140} {y}V{y + h}M{x + w / 2 + 140} {y}V{y + h}M{x} {cy}H{x + w / 2 - 140}M{x + w / 2 + 140} {cy}H{x + w}"/>'
    net = f'<path d="M{x + w / 2} {y - 30}V{y + h + 30}" stroke="#fff" stroke-width="10"/><path d="M{x + w / 2} {y - 30}V{y + h + 30}" stroke="#111" stroke-width="3" stroke-dasharray="5 7"/>'
    sh = f'<g transform="translate({x + w * .3} {cy - 60}) rotate(-35)"><circle r="56" fill="url(#gl)" filter="url(#blur)"/><path d="M-14 0 L-40 -70 L40 -70 L14 0Z" fill="#f7f7f2" stroke="#ddd" stroke-width="2"/><path d="M-26 -70 -9 0M0 -70V0M26 -70 9 0" stroke="#bbb" stroke-width="2"/><circle cy="12" r="18" fill="#f7f7f2"/><path d="M-18 6h36" stroke="#c8ff3d" stroke-width="5"/></g>'
    return wrap(b + net + sh, '#0e4a2e', '#04160d', '#c8ff3d', f)


def tischtennis():
    x, y, w, h = 230, 170, 740, 380
    f = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#1f4fa0"/>'
    cy = y + h / 2
    b = court(x, y, w, h) + f'<path d="M{x} {cy}H{x + w}" stroke-width="3"/>'
    net = f'<path d="M{x + w / 2} {y - 30}V{y + h + 30}" stroke="#fff" stroke-width="10"/><path d="M{x + w / 2} {y - 30}V{y + h + 30}" stroke="#111" stroke-width="3" stroke-dasharray="4 6"/>'
    pad = f'<g transform="translate({x + w * .78} {cy + 40}) rotate(-25)"><circle r="70" fill="#d23b3b" stroke="#111" stroke-width="6"/><rect x="-14" y="60" width="28" height="90" rx="10" fill="#c79a5d" stroke="#111" stroke-width="4"/></g>'
    return wrap(b + net + pad + ball_simple(x + w * .32, cy - 60, 16, '#ffffff'), '#0f2b5c', '#050c1d', '#9fd0ff', f)


COURTS = {
    'fussball': football, 'futsal': futsal, 'handball': handball, 'hockey': hockey, 'basketball': basketball,
    'volleyball': lambda: volleyball(False), 'beach': lambda: volleyball(True), 'padel': padel, 'tennis': tennis,
    'badminton': badminton, 'tischtennis': tischtennis,
}
