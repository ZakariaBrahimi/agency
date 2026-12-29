"""Builds nawa-reveal/index.html: a fast-cut logo reveal reel (8.6s, 9:16).

The ن mark stays locked in the centre while the scenes behind it cut on a beat that
starts fast and slows down, then everything lands on the full lockup.

Usage: python3 tools/reveal.py tools/head.html nawa-reveal/index.html
"""
import sys

head_src, out = sys.argv[1], sys.argv[2]
fonts = open(head_src, encoding='utf-8').read().split(':root{')[0]
fonts = fonts.split('<style>', 1)[1]

DUR = 9.6
# Scene cuts (seconds). Also used by tools/reveal-sound.py: keep the two in step.
CUTS = [0.0, 0.95, 1.26, 1.61, 2.03, 2.27, 2.53, 2.82, 3.14, 3.49, 3.88, 4.31, 4.78, 5.30, 5.88, 6.55, DUR]
SPIN = [0.10, 0.24, 0.38, 0.52, 0.66, 0.80]  # ticks inside the opening rings scene

ARC = '<path d="M146 236 A110 110 0 0 0 366 236" fill="none" stroke="currentColor" stroke-width="62" stroke-linecap="round"/>'


def mark(cls='', dot='#C6F432', size=200):
    return (f'<svg class="m {cls}" viewBox="72 72 368 368" style="width:{size}px;height:{size}px">'
            f'{ARC}<circle cx="256" cy="148" r="40" fill="{dot}"/></svg>')


ICONS = {
    'cam': '<rect x="3" y="7" width="13" height="10" rx="2.5"/><path d="M16 11l5-3v8l-5-3z"/>',
    'play': '<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M10 9l5 3-5 3z"/>',
    'mega': '<path d="M3 10v4h3l7 4V6L6 10z"/><path d="M17 9a4 4 0 010 6"/>',
    'bulb': '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 00-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0012 3z"/>',
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
    'card': '<rect x="3" y="6" width="18" height="12" rx="2.5"/><path d="M3 10h18M7 15h4"/>',
    'pen': '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 7l3 3"/>',
    'grid': '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
}


def icon(name, size=64, color='currentColor', sw=1.8):
    return (f'<svg viewBox="0 0 24 24" style="width:{size}px;height:{size}px" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


scenes = []  # (id, html, css-style)


def scene(sid, i, body, style=''):
    start, end = CUTS[i], CUTS[i + 1]
    scenes.append(f'<section id="{sid}" class="scene clip" data-start="{start}" data-duration="{round(end - start, 3)}" '
                  f'data-track-index="1" style="{style}"><div class="cam">{body}</div></section>')


# ---- s1 rings ---------------------------------------------------------------
def rings(rid):
    els = []
    for k in range(60):
        c = '#C6F432' if k % 3 == 0 else ('#5B4BFF' if k % 3 == 1 else '#E9F7C2')
        els.append(f'<ellipse cx="540" cy="960" rx="470" ry="190" transform="rotate({k * 3} 540 960)" '
                   f'fill="none" stroke="{c}" stroke-opacity="{0.45 + (k % 5) * 0.12:.2f}" stroke-width="3"/>')
    return ('<div class="glow"></div>' + f'<svg id="{rid}" class="full" viewBox="0 0 1080 1920" data-layout-allow-overflow>{"".join(els)}</svg>'
            '<div class="hole"></div>' + mark('white'))


scene('s1', 0, rings('r1'))

# ---- s2 script --------------------------------------------------------------
SCRIPT = [
    ('', 'سكريبت: ريل 01'), ('', 'المدة: 8 ثواني'), ('00:00', 'المشهد 1 — المشكلة:'), ('', 'مشروع مليح'),
    ('', 'بلا هوية، بلا موقع'), ('', 'الزبون ما يعقلش عليه'), ('00:02', 'المشهد 2 — الحل:'), ('', 'شعار'), ('', 'ألوان'),
    ('', 'موقع + دفع'), ('00:04', 'الشعار:'), ('', 'حرف النون'), ('', 'والنقطة هي النواة'), ('', 'بسيط. ثابت. يتعقل.'),
    ('00:06', 'المونتاج:'), ('', 'القطع على الإيقاع'), ('', 'لون واحد: ليموني'), ('00:08', 'المراجعة:'),
    ('', 'لو شافو الشعار… يعرفوك؟'), ('', 'هنا تبدا نواة.'), ('', 'سلّم: @nawa.studio.ai'),
]


def script(shift=0):
    rows = ''.join(f'<div class="row"><span class="tc">{tc}</span><span>{t}</span></div>' for tc, t in SCRIPT)
    return f'<div class="script" style="top:{150 - shift}px">{rows}</div>' + mark('white')


scene('s2', 1, script())

# ---- s3 browser pill ----------------------------------------------------------
PILL = ('<div class="pill ghost" style="top:690px"></div>'
        '<div class="pill main"><span class="dots"><i style="background:#C6F432"></i><i style="background:#5B4BFF"></i>'
        '<i style="background:#0B1220"></i></span></div><div class="pilltxt">نواة</div>'
        '<div class="pill ghost" style="top:1090px"></div>' + mark('ink', size=150))
scene('s3', 2, PILL, 'background:var(--paper)')

# ---- s4 light cone ------------------------------------------------------------
scene('s4', 3, '<div class="cone" id="cone"></div>' + mark('white'), 'background:#06080F')

# ---- s1b rings again ----------------------------------------------------------
scene('s1b', 4, rings('r2'))

# ---- s5 construction of the ن ------------------------------------------------
CON = ('<svg class="full" viewBox="0 0 1080 1920" id="con">'
       '<path class="draw" d="M200 900 A340 340 0 0 0 880 900" fill="none" stroke="#2A3550" stroke-width="150" stroke-linecap="round"/>'
       '<path class="draw" d="M200 900 A340 340 0 0 0 880 900" fill="none" stroke="#C6F432" stroke-width="2"/>'
       '<circle cx="540" cy="560" r="120" fill="none" stroke="#C6F432" stroke-width="2"/>'
       '<line x1="200" y1="560" x2="880" y2="560" stroke="#3B4560" stroke-width="2" stroke-dasharray="8 10"/>'
       '<line x1="540" y1="300" x2="540" y2="1400" stroke="#3B4560" stroke-width="2" stroke-dasharray="8 10"/>'
       + ''.join(f'<rect x="{x - 9}" y="{y - 9}" width="18" height="18" fill="#0B1220" stroke="#fff" stroke-width="2"/>'
                 for x, y in [(200, 900), (880, 900), (540, 1240), (420, 560), (660, 560)])
       + '<line x1="200" y1="900" x2="200" y2="1130" stroke="#fff" stroke-width="2"/><circle cx="200" cy="1130" r="8" fill="#fff"/>'
       '<line x1="880" y1="900" x2="880" y2="1130" stroke="#fff" stroke-width="2"/><circle cx="880" cy="1130" r="8" fill="#fff"/>'
       '</svg>'
       '<div class="lab" style="right:120px;top:440px">النقطة = النواة</div>'
       '<div class="lab" style="left:110px;top:840px">رأس النون</div>'
       '<div class="lab" style="right:400px;top:1290px">القوس</div>' + mark('white'))
scene('s5', 5, CON)

# ---- s6 dock ----------------------------------------------------------------
DOCK = ('<div class="dock" id="dock">'
        f'<div class="tile">{icon("globe", 70, "#0B1220")}</div>'
        f'<div class="tile">{icon("cam", 70, "#0B1220")}</div>'
        f'<div class="tile dark">{mark("white", size=120)}</div>'
        f'<div class="tile lime">{icon("card", 70, "#0B1220")}</div>'
        f'<div class="tile">{icon("pen", 70, "#0B1220")}</div></div>')
scene('s6', 6, DOCK, 'background:linear-gradient(180deg,#0B1220 0%,#1A1850 55%,#5B4BFF 120%)')

# ---- s7 swatches --------------------------------------------------------------
SW = ('<div class="sw" id="swA" style="background:#5B4BFF;right:-60px;top:560px"></div>'
      '<div class="swl" style="right:280px;top:560px"><b>اللون الأساسي</b><br>نيلي<br><small>HEX #5B4BFF</small></div>'
      '<div class="sw" id="swB" style="background:#0B1220;left:-60px;top:1180px"></div>'
      '<div class="swl" style="left:280px;top:1200px;text-align:left"><b>لون الكتابة</b><br>حبري<br><small>HEX #0B1220</small></div>'
      '<div class="sw" id="swC" style="background:#C6F432;left:120px;top:300px;width:150px;height:150px"></div>'
      '<div class="toggle"><i></i>داكن</div>'
      '<div class="appicon">' + mark('ink', size=170) + '</div>')
scene('s7', 7, SW, 'background:var(--paper)')

# ---- s2b script again (scrolled) ----------------------------------------------
scene('s2b', 8, script(shift=420))

# ---- s8 type wall ---------------------------------------------------------------
WORDS = ['فكرة', 'شعار', 'ألوان', 'موقع', 'تصميم', 'الدفع', 'الذهبية', 'منشورات', 'إعلانات', 'هوية', 'نواة']
WALL = ('<div class="wall" id="wall">' + ''.join(
    f'<div style="filter:blur({b}px);opacity:{o}">{w}</div>'
    for w, b, o in zip(WORDS, [0, 0, 0, 0, 6, 12, 6, 0, 0, 0, 0], [1, 1, 1, 1, .6, .35, .6, 1, 1, 1, 1]))
        + '</div><div class="small" style="right:90px;top:90px;color:#0B1220">الخدمات<br>نواة ستوديو</div>'
        + mark('ink', dot='#0B1220'))
scene('s8', 9, WALL, 'background:var(--lime)')

# ---- s9 folds -----------------------------------------------------------------
FOLDS = ''.join(f'<div class="fold" style="left:{-200 + k * 190}px;animation-delay:0s"></div>' for k in range(7))
scene('s9', 10, f'<div id="folds" class="folds">{FOLDS}</div><div class="dotgrid"></div>' + mark('white'),
      'background:#2B1FB8')

# ---- s10 / s11 construction grid -------------------------------------------------
GRID = ('<svg class="full" viewBox="0 0 1080 1920">'
        '<line x1="-200" y1="300" x2="1280" y2="1620" stroke="#2E3852" stroke-width="2"/>'
        '<line x1="1280" y1="300" x2="-200" y2="1620" stroke="#2E3852" stroke-width="2"/>'
        '<line x1="-100" y1="560" x2="1180" y2="1360" stroke="#232B40" stroke-width="2"/>'
        '<line x1="1180" y1="560" x2="-100" y2="1360" stroke="#232B40" stroke-width="2"/>'
        + ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="1920" stroke="#1E2638" stroke-width="2"/>' for x in (440, 640))
        + ''.join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#1E2638" stroke-width="2"/>' for y in (860, 1060))
        + '<circle cx="540" cy="960" r="150" fill="none" stroke="#2E3852" stroke-width="2"/>'
        '<path d="M430 1200 A160 160 0 0 0 650 1200" fill="none" stroke="#C6F432" stroke-width="2"/>'
        '<line x1="440" y1="820" x2="640" y2="820" stroke="#C6F432" stroke-width="2"/>'
        '<line x1="400" y1="860" x2="400" y2="1060" stroke="#C6F432" stroke-width="2"/>'
        '</svg>'
        '<div class="num" style="left:510px;top:780px">200</div>'
        '<div class="num" style="left:330px;top:945px">200</div>'
        '<div class="num" style="left:680px;top:1010px">R 110</div>'
        '<div class="num" style="left:515px;top:1225px">90°</div>'
        '<svg class="m" viewBox="72 72 368 368" style="width:200px;height:200px;color:transparent">'
        '<path d="M146 236 A110 110 0 0 0 366 236" fill="none" stroke="#fff" stroke-width="62" stroke-linecap="round" opacity=".12"/>'
        '<path d="M146 236 A110 110 0 0 0 366 236" fill="none" stroke="#fff" stroke-width="3"/>'
        '<circle cx="256" cy="148" r="40" fill="none" stroke="#C6F432" stroke-width="3"/></svg>')
scene('s10', 11, GRID)
scene('s11', 12, f'<div class="zoom">{GRID}</div>')

# ---- s3b pill again -------------------------------------------------------------
scene('s3b', 13, PILL, 'background:var(--paper)')

# ---- s12 icon strip -------------------------------------------------------------
strip_icons = ['mega', 'play', 'grid', 'bulb', 'cam', 'globe', 'card', 'pen', 'mega', 'play', 'grid']
left = ''.join(f'<span>{icon(n, 66, "#8A90A0")}</span>' for n in strip_icons[:5])
right = ''.join(f'<span>{icon(n, 66, "#8A90A0")}</span>' for n in strip_icons[5:10])
STRIP = (f'<div class="strip" id="stripR">{right}</div><div class="strip l" id="stripL">{left}</div>'
         '<div class="words"><span id="w1">نبني</span><i>///</i><span id="w2">نصمّم</span><i>///</i><span id="w3">نطلق</span></div>'
         '<div class="handle" id="h1">@nawa.studio.ai</div>' + mark('white', size=190))
scene('s12', 14, STRIP, 'background:#000')

# ---- s13 lockup ----------------------------------------------------------------
LOCK = ('<div class="lock" id="lock"><div class="lmark" id="lmark"><svg viewBox="0 0 512 512"><rect width="512" height="512" rx="120" fill="#5B4BFF"/>'
        '<path d="M146 236 A110 110 0 0 0 366 236" fill="none" stroke="#fff" stroke-width="62" stroke-linecap="round"/>'
        '<circle cx="256" cy="148" r="40" fill="#C6F432"/></svg></div>'
        '<div class="ltxt" id="ltxt"><div class="lname">نواة</div><div class="lsub">ستوديو</div></div></div>'
        '<div class="tag" id="tag">نطلق المنتجات الرقمية. ونروي القصص.</div>'
        '<div class="handle dark" id="h2">@nawa.studio.ai</div>')
scene('s13', 15, LOCK, 'background:#fff')

CSS = """
:root{--ink:#0B1220;--indigo:#5B4BFF;--lime:#C6F432;--paper:#F6F5F2;--font:'Plex Ar',sans-serif}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
#root{position:relative;width:100%;height:100%;overflow:hidden;font-family:var(--font);color:#fff;background:var(--ink)}
.scene{position:absolute;inset:0;overflow:hidden;background:var(--ink)}
.cam{position:absolute;inset:0}
.full{position:absolute;left:0;top:0;width:1080px;height:1920px}
.m{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);z-index:5}
.m.white{color:#fff}.m.ink{color:var(--ink)}
.glow{position:absolute;left:40px;top:460px;width:1000px;height:1000px;border-radius:50%;background:radial-gradient(circle,rgba(198,244,50,.35) 0%,rgba(91,75,255,.18) 45%,rgba(11,18,32,0) 70%)}
.hole{position:absolute;left:340px;top:760px;width:400px;height:400px;border-radius:50%;background:#000;box-shadow:0 0 80px 30px #000}
.script{position:absolute;left:90px;right:90px;font-family:var(--font);font-weight:500;font-size:30px;line-height:52px;color:#C9CDD6;opacity:.75}
.row{display:flex;justify-content:space-between;direction:rtl}
.row .tc{order:2;direction:ltr;color:#5B6377;font-size:24px}
.pill{position:absolute;left:-40px;right:-200px;height:170px;border-radius:85px;border:3px solid #E2E0DA;background:#fff;top:875px}
.pill.ghost{background:transparent;border-color:#E9E7E1}
.pill.main{box-shadow:0 20px 50px rgba(11,18,32,.08)}
.dots{position:absolute;left:110px;top:62px;display:flex;gap:16px}
.dots i{display:block;width:44px;height:44px;border-radius:50%}
.pilltxt{position:absolute;right:640px;top:900px;font-size:96px;font-weight:700;color:var(--ink);line-height:120px}
.cone{position:absolute;left:-400px;top:-600px;width:1880px;height:2600px;
 background:radial-gradient(ellipse 38% 52% at 50% 0%,#F4FFD6 0%,#C6F432 30%,#5B4BFF 62%,rgba(11,18,32,0) 100%)}
.lab{position:absolute;font-size:28px;color:#C6F432;font-weight:500}
.dock{position:absolute;left:50%;top:960px;transform:translate(-50%,-50%);display:flex;gap:26px;padding:26px;border-radius:70px;
 background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.25);box-shadow:0 30px 80px rgba(0,0,0,.35)}
.tile{width:190px;height:190px;border-radius:52px;background:#F6F5F2;display:grid;place-items:center;flex:none}
.tile.dark{background:#0B1220}.tile.lime{background:var(--lime)}
.tile.dark .m{position:static;transform:none}
#s6 .cam > .m{display:none}
.sw{position:absolute;width:300px;height:300px;border-radius:60px;box-shadow:0 30px 60px rgba(11,18,32,.18)}
.swl{position:absolute;color:var(--ink);font-size:30px;line-height:42px;text-align:right}
.swl small{font-size:22px;color:#6B7180;direction:ltr;display:inline-block}
.toggle{position:absolute;left:250px;top:720px;display:flex;gap:12px;align-items:center;color:var(--ink);font-size:26px;background:#fff;
 border-radius:30px;padding:8px 18px;box-shadow:0 10px 30px rgba(0,0,0,.08)}
.toggle i{display:block;width:56px;height:30px;border-radius:15px;background:#D9D7D0;position:relative}
.toggle i:after{content:'';position:absolute;left:4px;top:4px;width:22px;height:22px;border-radius:50%;background:#fff}
.appicon{position:absolute;left:390px;top:810px;width:300px;height:300px;border-radius:72px;background:#fff;box-shadow:0 30px 70px rgba(11,18,32,.16)}
.wall{position:absolute;right:90px;top:-40px;font-size:170px;font-weight:700;line-height:190px;color:var(--ink);text-align:right}
.small{position:absolute;font-size:26px;line-height:34px;font-weight:700}
.folds{position:absolute;inset:-200px}
.fold{position:absolute;top:0;width:330px;height:2400px;border-radius:165px;
 background:linear-gradient(90deg,#2014A0 0%,#6C5DFF 38%,#8E83FF 50%,#4A3BEF 70%,#1A1090 100%);
 box-shadow:-30px 0 60px rgba(10,5,60,.55);transform:skewX(-14deg) rotate(8deg)}
.dotgrid{position:absolute;right:-60px;top:820px;width:420px;height:900px;
 background-image:radial-gradient(circle,#C6F432 3px,transparent 3.5px);background-size:30px 30px;opacity:.55;transform:skewY(-12deg)}
.num{position:absolute;font-size:24px;color:#8A93A8;font-family:var(--font);direction:ltr}
.zoom{position:absolute;inset:0;transform:scale(1.7);transform-origin:540px 960px}
.strip{position:absolute;top:925px;display:flex;gap:70px;direction:ltr;right:675px}
.strip.l{right:auto;left:675px}
.strip span{display:block;opacity:.8}
.words{position:absolute;left:0;right:0;top:770px;display:flex;justify-content:center;gap:22px;font-size:44px;font-weight:700}
.words i{font-style:normal;color:var(--lime)}
.handle{position:absolute;left:200px;right:200px;top:1150px;text-align:center;font-size:32px;color:#6B7180;direction:ltr}
.handle.dark{top:1260px;color:#8A8F9A}
.lock{position:absolute;left:50%;top:960px;transform:translate(-50%,-50%);display:flex;align-items:center;gap:36px;direction:rtl}
.lmark svg{width:230px;height:230px;display:block}
.ltxt{overflow:hidden}
.lname{font-size:190px;font-weight:700;color:var(--ink);line-height:200px}
.lsub{font-size:44px;font-weight:500;color:#5B4BFF;line-height:50px;margin-top:-10px}
.tag{position:absolute;left:120px;right:120px;top:1150px;text-align:center;font-size:44px;font-weight:500;color:var(--ink)}
"""

# ---- timeline -------------------------------------------------------------------
c = CUTS
js = []
add = js.append
# every scene: a slow push-in and a quick punch on the mark at the cut
for i, sid in enumerate(['s1', 's2', 's3', 's4', 's1b', 's5', 's6', 's7', 's2b', 's8', 's9', 's10', 's11', 's3b', 's12']):
    d = c[i + 1] - c[i]
    add(f'.fromTo("#{sid} .cam",{{scale:1.08}},{{scale:1,duration:{d:.3f},ease:"power2.out"}},{c[i]})')
    if sid in ('s6', 's11'):
        continue
    add(f'.fromTo("#{sid} .cam > .m",{{scale:.86}},{{scale:1,duration:.18,ease:"back.out(3)"}},{c[i]})')
# opening: rings spin, pulse on the ticks
add('.fromTo("#r1",{rotation:-40,scale:.7,opacity:0,transformOrigin:"540px 960px"},{rotation:20,scale:1,opacity:1,duration:.95,ease:"power2.out"},0)')
for t in SPIN:
    add(f'.to("#s1 .hole",{{scale:1.06,duration:.05,yoyo:true,repeat:1}},{t})')
add('.fromTo("#r2",{rotation:30,scale:1.15,transformOrigin:"540px 960px"},{rotation:-10,scale:1,duration:.24,ease:"power2.out"},2.03)')
# script scroll
add('.fromTo("#s2 .script",{y:60},{y:-20,duration:.31,ease:"none"},0.95)')
add('.fromTo("#s2b .script",{y:40},{y:-30,duration:.35,ease:"none"},3.14)')
# pill slide
add('.fromTo("#s3 .pill.main,#s3 .pilltxt",{x:-120},{x:0,duration:.35,ease:"power3.out"},1.26)')
add('.fromTo("#s3b .pill.main,#s3b .pilltxt",{x:120},{x:0,duration:.5,ease:"power3.out"},5.30)')
add('.fromTo("#s3b .pill.ghost",{opacity:0},{opacity:1,duration:.3},5.30)')
# light cone sweeps down
add('.fromTo("#cone",{y:-500,scaleX:.6},{y:0,scaleX:1,duration:.42,ease:"power2.out"},1.61)')
# construction lines draw
add('.fromTo("#con .draw",{strokeDasharray:1100,strokeDashoffset:1100},{strokeDashoffset:0,duration:.26,ease:"power2.out"},2.27)')
# dock slides
add('.fromTo("#dock",{xPercent:-35},{xPercent:-50,duration:.29,ease:"power3.out"},2.53)')
# swatches fly in
add('.fromTo("#swA",{x:200,rotation:15},{x:0,rotation:0,duration:.3,ease:"back.out(1.6)"},2.82)')
add('.fromTo("#swB",{x:-200,rotation:-15},{x:0,rotation:0,duration:.3,ease:"back.out(1.6)"},2.88)')
add('.fromTo("#swC",{scale:0},{scale:1,duration:.25,ease:"back.out(2)"},2.92)')
# type wall scrolls
add('.fromTo("#wall",{y:0},{y:-260,duration:.39,ease:"none"},3.49)')
# folds drift
add('.fromTo("#folds",{x:-120},{x:60,duration:.43,ease:"none"},3.88)')
# grid zoom keeps pushing
add('.fromTo("#s11 .zoom",{scale:1.4},{scale:1.9,duration:.52,ease:"power2.in"},4.78)')
# strip: icons slide toward the centre, words appear on the beat
add('.fromTo("#stripR",{x:-260,opacity:0},{x:0,opacity:1,duration:.5,ease:"power3.out"},5.88)')
add('.fromTo("#stripL",{x:260,opacity:0},{x:0,opacity:1,duration:.5,ease:"power3.out"},5.88)')
for k, t in enumerate([5.9, 6.1, 6.3]):
    add(f'.fromTo("#w{k + 1}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.15}},{t})')
add('.fromTo(".words i",{opacity:0},{opacity:1,duration:.15,stagger:.2},6.0)')
add('.fromTo("#h1",{opacity:0},{opacity:1,duration:.25},6.2)')
# lockup: mark lands in the centre, then slides over as the name wipes in
add('.fromTo("#lmark",{scale:.4,opacity:0},{scale:1,opacity:1,duration:.3,ease:"back.out(2.2)"},6.55)')
add('.fromTo("#ltxt",{width:0},{width:430,duration:.6,ease:"power3.inOut"},6.95)')
add('.fromTo(".lname,.lsub",{x:-80,opacity:0},{x:0,opacity:1,duration:.5,ease:"power3.out",stagger:.08},7.05)')
add('.fromTo("#tag",{opacity:0,y:30},{opacity:1,y:0,duration:.4},7.45)')
add('.fromTo("#h2",{opacity:0},{opacity:1,duration:.4},7.7)')
add('.fromTo("#lock",{scale:1.04},{scale:1,duration:2.0,ease:"power1.out"},6.55)')

html = f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>Nawa — Logo reveal</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{fonts}{CSS}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
  <audio id="sfx" src="assets/sfx.wav" data-start="0" data-duration="{DUR}" data-track-index="10" data-volume="1"></audio>
  {''.join(scenes)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
tl{''.join(js)};
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
open(out, 'w', encoding='utf-8').write(html)
print('wrote', out, len(scenes), 'scenes')
