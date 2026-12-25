#!/usr/bin/env python3
"""Baut Kopf, Fuß, Sportarten-Seiten und Startseiten-Abschnitte von turnierprofi.de.
Aufruf: python3 _gen/build.py   (im Repo turnierprofi-web)"""
import os, re, sys, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from content import SPORTS, FORMATS
from courts import COURTS

# Sportarten-Symbole (wie in der App)
SICON = {
    'fussball': '<circle cx="12" cy="12" r="9.5"/><path d="m12 7.2 4.3 3.1-1.6 5H9.3l-1.6-5z"/><path d="M12 7.2V2.6M16.3 10.3l4.3-1.5M14.7 15.3l2.7 3.7M9.3 15.3l-2.7 3.7M7.7 10.3 3.4 8.8"/>',
    'handball': '<circle cx="15.5" cy="5" r="2.3"/><path d="M9 21l2-6-3-3 2-5 4 2 3 4M6 11l4-4"/>',
    'hockey': '<path d="M14 3 8.5 18.5a2 2 0 0 1-1.9 1.3H3.5"/><circle cx="17" cy="19" r="2"/>',
    'basketball': '<circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5v19M5.5 5.2c3 2.4 3 11.2 0 13.6M18.5 5.2c-3 2.4-3 11.2 0 13.6"/>',
    'volleyball': '<circle cx="12" cy="12" r="9.5"/><path d="M12 2.5c-1 4.5.5 7 3.5 9.5M21.2 9.5c-4 .3-6.8 2-8.2 5.3M5 18.6c2-3.7 4.8-5.6 9-5.2M12 12 3.4 8.2"/>',
    'padel': '<path d="M10 3.5h4a4.5 4.5 0 0 1 4.5 4.5v3.2a5 5 0 0 1-5 5h-3a5 5 0 0 1-5-5V8A4.5 4.5 0 0 1 10 3.5z"/><path d="M10.5 16.2v4.3h3v-4.3"/><circle cx="10" cy="8.5" r=".7"/><circle cx="14" cy="8.5" r=".7"/><circle cx="12" cy="11.5" r=".7"/>',
    'tennis': '<ellipse cx="9.5" cy="9.5" rx="6" ry="6.5" transform="rotate(-45 9.5 9.5)"/><path d="m13.8 13.8 6 6M7 7l5 5M10 6l-4 4"/><circle cx="19" cy="5" r="1.6"/>',
    'badminton': '<path d="M8 21a3 3 0 0 1-4.2-4.2l3-3 4.2 4.2zM9.5 14.5 17 4l3 3-10.5 7.5M14 6.5l3.5 3.5"/>',
    'tischtennis': '<path d="M14.5 4.2a6.3 6.3 0 0 1 0 8.9l-2.7 2.7-6.9-6.9 2.7-2.7a6.3 6.3 0 0 1 6.9-2z"/><path d="m7.4 12.3-3.6 3.6a1.6 1.6 0 0 0 0 2.3l2 2a1.6 1.6 0 0 0 2.3 0l3.6-3.6"/><circle cx="19" cy="18.5" r="2"/>',
}
SICON['futsal'] = SICON['fussball']; SICON['beach'] = SICON['volleyball']
sym = lambda k: f'<img class="sart" src="/img/sport/icon-{k}.svg" alt="" width="64" height="64">'

LOGO = '<img src="/img/icon-192.png" alt="" width="38" height="38" class="logo-i">'


def nav(active=''):
    items = ''.join(f'<a href="/sport/{s["slug"]}/" class="{"on" if s["slug"] == active else ""}">{sym(s["slug"])}<span><b>{s["n"]}</b><small>{html.escape(s["short"])}</small></span></a>' for s in SPORTS)
    pre = '' if active == 'home' else '/'
    return f'''<header class="nav" id="nav">
  <div class="wrap nav-in">
    <a class="logo" href="/" aria-label="Turnierprofi – Startseite">{LOGO}Turnierprofi</a>
    <nav class="nav-l" id="navl">
      <div class="dd"><button class="dd-b" aria-expanded="false" aria-haspopup="true">Sportarten<svg class="i" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg></button>
        <div class="dd-m"><div class="dd-g">{items}</div><a class="dd-all" href="{pre}#sportarten">Alle Sportarten im Überblick →</a></div></div>
      <a href="{pre}#funktionen">Funktionen</a>
      <a href="{pre}#live-modus">Live &amp; Schiri</a>
      <a href="{pre}#preise">Preise</a>
      <a href="{pre}#faq">FAQ</a>
      <a href="{pre}#apps">Download</a>
    </nav>
    <a class="btn btn-p btn-sm nav-cta" href="/app/">App öffnen<svg class="i"><use href="#i-arrow"/></svg></a>
    <button class="burger" id="burger" aria-label="Menü" aria-expanded="false"><svg class="i"><use href="#i-menu"/></svg></button>
  </div>
</header>'''


def footer():
    sp = ''.join(f'<a href="/sport/{s["slug"]}/">{s["n"]}</a>' for s in SPORTS[:6])
    sp2 = ''.join(f'<a href="/sport/{s["slug"]}/">{s["n"]}</a>' for s in SPORTS[6:])
    return f'''<footer>
  <div class="wrap">
    <div class="ft">
      <div><a class="logo" href="/" style="padding:0;margin-bottom:16px">{LOGO}Turnierprofi</a><p style="margin:0;max-width:320px">Der Turnierplaner für Fußball, Handball, Volleyball, Padel und mehr. Entwickelt in Hamburg.</p></div>
      <div><h4>Sportarten</h4>{sp}</div>
      <div><h4>&nbsp;</h4>{sp2}</div>
      <div><h4>Turnierprofi</h4><a href="/#preise">Preise</a><a href="/#faq">FAQ</a><a href="/app/">App öffnen</a><a href="mailto:support@majlisplay.de">Support</a><a href="/impressum.html">Impressum</a><a href="/datenschutz.html">Datenschutz</a></div>
    </div>
    <div class="copy"><span>© 2026 AAN Consulting GmbH</span><span>turnierprofi.de</span></div>
  </div>
</footer>'''


SCRIPT = '''<script>
(function () {
  var nav = document.getElementById('nav'), b = document.getElementById('burger');
  function sc() { nav.classList.toggle('s', scrollY > 10); }
  addEventListener('scroll', sc, { passive: true }); sc();
  b.addEventListener('click', function () { var o = nav.classList.toggle('open'); b.setAttribute('aria-expanded', o); });
  var dd = document.querySelector('.dd'), ddb = document.querySelector('.dd-b');
  ddb.addEventListener('click', function (e) { e.stopPropagation(); var o = dd.classList.toggle('open'); ddb.setAttribute('aria-expanded', o); });
  document.addEventListener('click', function (e) { if (!dd.contains(e.target)) { dd.classList.remove('open'); ddb.setAttribute('aria-expanded', false); } });
  // Sprungmarken: genau unter die Kopfzeile scrollen, auch wenn Bilder noch nachladen
  document.querySelectorAll('a[href*="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var u = new URL(a.href, location.href); if (u.pathname !== location.pathname || !u.hash) return;
      var t = document.getElementById(u.hash.slice(1)); if (!t) return;
      e.preventDefault(); nav.classList.remove('open'); dd.classList.remove('open');
      var go = function (sm) { var y = t.getBoundingClientRect().top + scrollY - 76; scrollTo({ top: y, behavior: sm ? 'smooth' : 'auto' }); };
      go(true); setTimeout(function () { go(false); }, 700); history.replaceState(null, '', u.hash);
    });
  });
  if (location.hash) { var t0 = document.getElementById(location.hash.slice(1)); if (t0) setTimeout(function () { scrollTo(0, t0.getBoundingClientRect().top + scrollY - 76); }, 300); }
  var els = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px', threshold: .05 });
    els.forEach(function (el, i) { el.style.transitionDelay = (i % 4) * 60 + 'ms'; io.observe(el); });
  } else els.forEach(function (el) { el.classList.add('in'); });
  document.querySelectorAll('.gtabs button').forEach(function (bt) {
    bt.addEventListener('click', function () {
      document.querySelectorAll('.gtabs button').forEach(function (x) { x.classList.toggle('on', x === bt); x.setAttribute('aria-selected', x === bt); });
      document.querySelectorAll('[data-gal]').forEach(function (g) { g.hidden = g.dataset.gal !== bt.dataset.g; });
    });
  });
})();
</script>'''


def head(title, desc, url, img='/img/og.png'):
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="https://turnierprofi.de{url}">
<meta name="theme-color" content="#06090a">
<meta property="og:type" content="website"><meta property="og:site_name" content="Turnierprofi"><meta property="og:locale" content="de_DE">
<meta property="og:url" content="https://turnierprofi.de{url}"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://turnierprofi.de{img}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/icon-192.png"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fonts/barlow-condensed-latin-800-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>'''


JOKER_SEC = """<section class="sec jks" id="joker-league">
  <div class="wrap jks-in">
    <div class="jks-t">
      <div class="eyebrow rv">Neu · nur bei Fußball</div>
      <h2 class="h2 rv">Joker <span class="acc">League.</span></h2>
      <p class="lead rv">Jeder Kapitän zieht vor dem Turnier verdeckt einen von 15 Jokern – mit Effekt, nur er sieht seine Karte. Einmal im Turnier darf das Team ihn einsetzen: Doppeltor, Freeze, Elfmeter, Spielstand-Wechsel und mehr.</p>
      <ul class="jks-l rv">
        <li><svg class="i"><use href="#i-check"/></svg><span><b>Geheim:</b> nur Schiri und Turnierleitung sehen, wer welchen Joker hat.</span></li>
        <li><svg class="i"><use href="#i-check"/></svg><span><b>Automatisch:</b> Doppeltor, Tor-Abzug, Bonuspunkt und Nachspielzeit rechnet die App selbst.</span></li>
        <li><svg class="i"><use href="#i-check"/></svg><span><b>Live aufgedeckt:</b> sobald ein Joker fällt, sehen ihn alle – Handy, Zuschauer-Link und Beamer.</span></li>
        <li><svg class="i"><use href="#i-check"/></svg><span><b>Fair:</b> 1 Joker pro Spiel, nur bei Unterbrechung – und standardmäßig nur in der Gruppenphase, die Finalrunde bleibt sportlich.</span></li>
      </ul>
      <div class="hero-cta rv"><a class="btn btn-p" href="/app/?sport=fussball">Joker-Turnier starten<svg class="i"><use href="#i-arrow"/></svg></a></div>
    </div>
    <div class="jks-fan rv" aria-hidden="true">
      <img src="/img/joker/back.webp" alt="" style="--r:-24deg;--x:-62%" loading="lazy">
      <img src="/img/joker/freeze.webp" alt="" style="--r:-12deg;--x:-31%" loading="lazy">
      <img src="/img/joker/double.webp" alt="" style="--r:0deg;--x:0%" loading="lazy">
      <img src="/img/joker/swap.webp" alt="" style="--r:12deg;--x:31%" loading="lazy">
      <img src="/img/joker/pen.webp" alt="" style="--r:24deg;--x:62%" loading="lazy">
    </div>
  </div>
</section>
"""

def sport_page(s, sprite):
    k = s['slug']; n = s['n']
    others = ''.join(f'<a class="oth" href="/sport/{o["slug"]}/"><img src="/img/sport/{o["slug"]}.svg" alt="" loading="lazy"><span>{sym(o["slug"])}{o["n"]}</span></a>' for o in SPORTS if o['slug'] != k)
    facts = ''.join(f'<div class="fact rv"><b>{html.escape(a)}</b><p>{html.escape(b)}</p></div>' for a, b in s['facts'])
    fmts = ''.join(f'<div class="fmt rv"><h3 class="h3">{FORMATS[f][0]}</h3><p>{FORMATS[f][1]}</p></div>' for f in s['formats'])
    faq = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in s['faq'])
    am = k == 'padel'
    shots = [('live', 'Turnierleitung: alle Courts im Blick' if am else 'Turnierleitung: alle Felder im Blick'), ('sheet', 'Ergebnis eintragen – ' + ('Punkte bis 24' if am else 'Satz für Satz' if k in ('volleyball', 'beach', 'tennis', 'badminton', 'tischtennis') else '+1 / +2 / +3' if k == 'basketball' else 'Tor für Tor')), ('table', 'Rangliste je Spieler' if am else 'Tabelle in Echtzeit')]
    phones = ''.join(f'<figure class="rv"><div class="phone"><img src="/img/app/{k}_{v}.webp" alt="{html.escape(c)}" width="540" height="960" loading="lazy"></div><figcaption>{html.escape(c)}</figcaption></figure>' for v, c in shots)
    title = f'{n}-Turnier planen – Turnierprofi'
    desc = f'Turnierplaner für {n}: {s["lead"][:140]}'
    return head(title, desc, f'/sport/{k}/') + f'''
<body class="sp-page">
{sprite}
{nav(k)}
<main>
<section class="sp-hero" style="--img:url(/img/sport/{k}.svg)">
  <div class="wrap">
    <div class="crumb rv"><a href="/">Turnierprofi</a> › <a href="/#sportarten">Sportarten</a> › {n}</div>
    <div class="sp-ic rv">{sym(k)}</div>
    <h1 class="h1 rv">{n}-Turnier<br><span class="acc">in 2 Minuten.</span></h1>
    <p class="lead rv">{html.escape(s['lead'])}</p>
    <div class="hero-cta rv"><a class="btn btn-p" href="/app/?sport={k}">{n}-Turnier starten<svg class="i"><use href="#i-arrow"/></svg></a><a class="btn btn-g" href="/#preise">Preise ansehen</a></div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-h"><div><div class="eyebrow rv">Regeln &amp; Wertung</div><h2 class="h2 rv">So zählt Turnierprofi<br><span class="acc">bei {n}.</span></h2></div>
      <p class="lead rv">Beim Anlegen wählst du „{n}“ – Wertung, Spielzeiten und Tabelle stellen sich passend ein. Alles lässt sich trotzdem frei anpassen.</p></div>
    <div class="facts">{facts}</div>
  </div>
</section>

<section class="sec sp-shots">
  <div class="wrap">
    <div class="sec-h"><div><div class="eyebrow rv">So sieht’s aus</div><h2 class="h2 rv">{n} in der App.</h2></div></div>
    <div class="trio3">{phones}</div>
  </div>
</section>

{JOKER_SEC if k == 'fussball' else ''}<section class="sec">
  <div class="wrap">
    <div class="sec-h"><div><div class="eyebrow rv">Turnierformen</div><h2 class="h2 rv">Passt zu<br><span class="acc">deinem Turnier.</span></h2></div></div>
    <div class="fmts">{fmts}</div>
    <div class="example rv"><svg class="i"><use href="#i-clock"/></svg><div><b>Beispiel</b><p>{html.escape(s['example'])}</p></div></div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-h"><div><div class="eyebrow rv">Am Turniertag</div><h2 class="h2 rv">Alles live –<br><span class="acc">für alle in der Halle.</span></h2></div></div>
    <div class="mini">
      <div class="rv"><svg class="i"><use href="#i-whistle"/></svg><b>Schiri-Links</b><p>Jeder Schiri wählt {('seinen Court' if k in ('padel', 'tennis', 'basketball', 'beach') else 'sein Feld')} und trägt live auf dem eigenen Handy ein.</p></div>
      <div class="rv"><svg class="i"><use href="#i-eye"/></svg><b>Zuschauer-Link</b><p>QR-Code aushängen – Spielplan, Live-Stand und Tabellen ohne App.</p></div>
      <div class="rv"><svg class="i"><use href="#i-tv"/></svg><b>Beamer-Ansicht</b><p>Laufende Spiele, Tabellen und Sponsoren groß an der Wand.</p></div>
      <div class="rv"><svg class="i"><use href="#i-camera"/></svg><b>Siegerfoto</b><p>Zum Schluss das Foto mit Pokal – für alle sichtbar.</p></div>
    </div>
  </div>
</section>

{f'<section class="sec" style="padding-top:20px"><div class="wrap faq"><div><div class="eyebrow rv">FAQ</div><h2 class="h2 rv">Fragen zu<br><span class="acc">{n}.</span></h2></div><div class="rv">{faq}</div></div></section>' if faq else ''}

<div class="wrap"><div class="cta rv">
  <h2 class="h2">Bereit für dein<br><span class="acc">{n}-Turnier?</span></h2>
  <p class="lead">Planen ist kostenlos, ein Testturnier mit bis zu 6 Teams auch. Ohne Anmeldung, direkt im Browser.</p>
  <div class="hero-cta"><a class="btn btn-p" href="/app/?sport={k}">Jetzt starten<svg class="i"><use href="#i-arrow"/></svg></a><a class="btn btn-g" href="/#preise">Preise</a></div>
</div></div>

<section class="sec" style="padding-top:20px"><div class="wrap"><h2 class="h3" style="margin-bottom:20px">Weitere Sportarten</h2><div class="oths">{others}</div></div></section>
</main>
{footer()}
{SCRIPT}
</body></html>'''


def main():
    idx_p = os.path.join(ROOT, 'index.html'); s = open(idx_p, encoding='utf-8').read()
    sprite = open(os.path.join(HERE, 'sprite.html'), encoding='utf-8').read()
    # Joker League auf der Startseite (vor dem Live-Abschnitt), idempotent
    s = re.sub(r'<section class="sec jks".*?</section>\n', '', s, flags=re.S)
    _m = re.search(r'<section[^>]*id="live-modus"', s)
    if _m: s = s[:_m.start()] + JOKER_SEC + s[_m.start():]
    # Startseite: Kopf, Fuß, Skript ersetzen
    s = re.sub(r'<header class="nav".*?</header>', lambda m: nav('home'), s, flags=re.S)
    s = re.sub(r'<footer>.*?</footer>', lambda m: footer(), s, flags=re.S)
    s = re.sub(r'<script>\n\(function \(\) \{.*?</script>', lambda m: SCRIPT.strip(), s, flags=re.S)
    s = s.replace('id="live"', 'id="live-modus"').replace('id="download"', 'id="apps"').replace('href="#live"', 'href="#live-modus"').replace('href="#download"', 'href="#apps"')
    # Sportarten-Leiste im Hero
    strip = '<div class="hstrip rv">' + ''.join(f'<a href="/sport/{x["slug"]}/">{sym(x["slug"])}{x["n"]}</a>' for x in SPORTS) + '</div>'
    s = re.sub(r'<div class="hstrip rv">.*?</div>\n', '', s, flags=re.S)
    s = s.replace('      <div class="trust rv">', strip + '\n      <div class="trust rv">', 1)
    # Sportarten-Abschnitt: Karten mit Bild, Link auf Unterseite
    cards = ''.join(f'<a class="scard rv" href="/sport/{x["slug"]}/"><img src="/img/sport/{x["slug"]}.svg" alt="{x["n"]}-Spielfeld" loading="lazy"><div><b>{sym(x["slug"])}{x["n"]}</b><small>{html.escape(x["short"])}</small><span class="more">Mehr erfahren →</span></div></a>' for x in SPORTS)
    s = re.sub(r'<div class="sgrid">.*?</div>\n    <div class="padel rv">', f'<div class="sgrid">{cards}</div>\n    <div class="padel rv">', s, flags=re.S)
    s = s.replace('<li><svg class="i"><use href="#i-check"/></svg>Mehrere Courts gleichzeitig</li></ul>', '<li><svg class="i"><use href="#i-check"/></svg>Mehrere Courts gleichzeitig</li><li><a class="btn btn-g btn-sm" href="/sport/padel/">Mehr zu Padel →</a></li></ul>')
    open(idx_p, 'w', encoding='utf-8').write(s)
    for x in SPORTS:
        d = os.path.join(ROOT, 'sport', x['slug']); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(sport_page(x, sprite))
        open(os.path.join(ROOT, 'img', 'sport', x['slug'] + '.svg'), 'w').write(COURTS[x['slug']]())
    # Sitemap
    urls = ['/', '/app/'] + [f'/sport/{x["slug"]}/' for x in SPORTS] + ['/impressum.html', '/datenschutz.html']
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>https://turnierprofi.de{u}</loc></url>\n' for u in urls) + '</urlset>\n')
    print('ok', len(SPORTS), 'Sportarten-Seiten')


main()
