"""Builds nawa-core/index.html and nawa-core/cues.json: the long (20s, 9:16) logo reel.

Story: the lime dot (the core, النواة) pulses alone, drops into place and the ن forms.
Then fast cuts through the four services (website, payment, social, brand) with the mark
locked in the centre, a breath on «كلشي من نواة واحدة», a faster recap wave, and the lockup
with the WhatsApp ending.

Between the service chapters it shows real work: NOVA Électroménager, Mizan, the launch posts and Nabd.

Usage: python3 tools/reveal2.py tools/head.html nawa-core
Then:  python3 tools/reel-music.py nawa-core/assets/music.wav nawa-core/cues.json
"""
import json
import sys

head_src, outdir = sys.argv[1], sys.argv[2]
fonts = open(head_src, encoding='utf-8').read().split(':root{')[0].split('<style>', 1)[1]

DUR = 24.0
FINAL = 18.0
BPM = 120  # every cut sits on the 8th-note grid of the music (0.25s)
ARC_D = 'M146 236 A110 110 0 0 0 366 236'


def mark(color='#fff', dot='#C6F432', size=200, cls='m'):
    return (f'<svg class="{cls}" viewBox="72 72 368 368" style="width:{size}px;height:{size}px">'
            f'<path d="{ARC_D}" fill="none" stroke="{color}" stroke-width="62" stroke-linecap="round"/>'
            f'<circle cx="256" cy="148" r="40" fill="{dot}"/></svg>')


ICONS = {
    'heart': '<path d="M12 20s-7-4.4-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.6-7 10-7 10z"/>',
    'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
    'send': '<path d="M21 3L3 11l7 3 3 7z"/>',
    'lock': '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>',
    'check': '<path d="M5 12l5 5 9-10"/>',
}


def icon(name, size=60, color='currentColor', sw=2):
    return (f'<svg viewBox="0 0 24 24" style="width:{size}px;height:{size}px" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


# ---------------------------------------------------------------- scene library
# each builder returns (html, background, mark colour, dot colour)
def sc_web_phone(u):
    blocks = ''.join(f'<div class="blk" style="height:{h}px;{st}"></div>' for h, st in
                     [(120, 'background:#5B4BFF'), (40, 'width:70%'), (40, 'width:45%'), (260, 'background:#ECEAE4'),
                      (40, 'width:60%'), (90, 'background:#C6F432;width:50%;border-radius:45px')])
    return (f'<div class="phone" id="ph{u}">{blocks}</div>', 'var(--paper)', 'var(--ink)', '#C6F432')


def sc_web_url(u):
    return ('<div class="urlbar"><span class="lk">' + icon('lock', 40, '#0B1220') + '</span>'
            f'<span class="url" id="url{u}">mon-projet.dz</span><span class="caret"></span></div>'
            '<div class="urlsub">موقعك. باسمك. يخدم 24/24</div>', '#fff', 'var(--ink)', '#5B4BFF')


CODE = ['&lt;header&gt;', '  &lt;logo src="nawa"/&gt;', '  &lt;nav&gt;المنتجات · الأسعار&lt;/nav&gt;', '&lt;/header&gt;',
        '&lt;section class="hero"&gt;', '  &lt;h1&gt;مرحبا بيك&lt;/h1&gt;', '  &lt;button&gt;اطلب الآن&lt;/button&gt;',
        '&lt;/section&gt;', '&lt;checkout pay="CIB · الذهبية"/&gt;', '&lt;footer&gt;© 2026&lt;/footer&gt;']


def sc_web_code(u):
    rows = ''.join(f'<div>{l}</div>' for l in CODE * 2)
    return (f'<div class="code" id="code{u}">{rows}</div>', 'var(--ink)', '#fff', '#C6F432')


def sc_web_blocks(u):
    cells = ''.join(f'<div class="cell" style="grid-column:span {s};background:{c}"></div>' for s, c in
                    [(2, '#7A6CFF'), (1, '#C6F432'), (1, '#3D2FE0'), (2, '#2A20B0'), (1, '#3D2FE0'), (2, '#7A6CFF'),
                     (1, '#C6F432'), (3, '#2A20B0')])
    return (f'<div class="cells" id="cells{u}">{cells}</div>', 'var(--indigo)', '#fff', '#C6F432')


def sc_pay_dahabia(u):
    return (f'<div class="bank lime" id="bank{u}"><b>الذهبية</b><i class="chip"></i><span>•••• •••• •••• 2026</span></div>',
            'var(--indigo)', 'var(--ink)', '#fff')


def sc_pay_cib(u):
    return (f'<div class="bank dark" id="bank{u}"><b>CIB</b><i class="chip"></i><span>•••• •••• •••• 1080</span></div>',
            'var(--ink)', '#fff', '#C6F432')


def sc_pay_ok(u):
    return (f'<div class="paid" id="paid{u}">{icon("check", 54, "#0B1220", 3)}<span>تم الدفع</span></div>'
            '<div class="amount">4,900 <small>دج</small></div>', 'var(--paper)', 'var(--ink)', '#5B4BFF')


def sc_pay_keys(u):
    keys = ''.join(f'<div class="key">{k}</div>' for k in '123456789')
    return (f'<div class="keys" id="keys{u}">{keys}</div>', 'var(--ink)', '#fff', '#C6F432')


def sc_soc_grid(u):
    cols = ['#5B4BFF', '#C6F432', '#0B1220', '#C6F432', None, '#5B4BFF', '#0B1220', '#5B4BFF', '#C6F432']
    tiles = ''.join(f'<div class="tile" style="background:{c or "#fff"}"></div>' for c in cols)
    return (f'<div class="feed" id="feed{u}">{tiles}</div>', 'var(--paper)', 'var(--ink)', '#5B4BFF')


def sc_soc_likes(u):
    pops = ''.join(f'<div class="pop" style="left:{x}px;top:{y}px">{icon(n, 46, "#fff")}<span>{t}</span></div>'
                   for x, y, n, t in [(110, 520, 'heart', '2.4K'), (690, 640, 'chat', '318'), (150, 1250, 'send', '96'),
                                      (700, 1300, 'heart', '5.1K')])
    return (f'<div id="pops{u}">{pops}</div>', 'var(--ink)', '#fff', '#C6F432')


def sc_soc_follow(u):
    return ('<div class="huge ink">+1.2K</div><div class="under ink">متابع جديد هذا الشهر</div>',
            'var(--lime)', 'var(--ink)', 'var(--ink)')


def sc_soc_stories(u):
    rings = ''.join(f'<div class="story" style="left:{x}px"></div>' for x in (-60, 250, 750, 1060))
    return (f'<div class="stories" id="st{u}">{rings}<div class="story main" style="left:440px"></div></div>',
            'var(--indigo)', '#fff', '#C6F432')


def sc_br_type(u):
    return ('<div class="spec">أ ب ت</div><div class="speclab">IBM Plex Sans Arabic<br>Bold · 700</div>',
            'var(--paper)', 'var(--ink)', '#5B4BFF')


def sc_br_dots(u):
    dots = []
    for gy in range(-12, 13):
        for gx in range(-8, 9):
            x, y = 540 + gx * 56, 960 + gy * 56
            dots.append(f'<circle cx="{x}" cy="{y}" r="{6 + ((gx * gx + gy * gy) % 5)}" fill="#9B90FF" opacity=".9"/>')
    return (f'<svg class="full" viewBox="0 0 1080 1920" id="dots{u}">{"".join(dots)}</svg>', 'var(--indigo)', '#fff', '#C6F432')


def sc_br_stripes(u):
    st = ''.join(f'<div style="background:{c}"><span>{h}</span></div>' for c, h in
                 [('#0B1220', '#0B1220'), ('#5B4BFF', '#5B4BFF'), ('#C6F432', '#C6F432'), ('#F6F5F2', '#F6F5F2')])
    return (f'<div class="stripes" id="stp{u}">{st}</div>', '#fff', '#fff', '#C6F432')


def sc_br_grid(u):
    g = ('<svg class="full" viewBox="0 0 1080 1920">'
         + ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="1920" stroke="#1E2638" stroke-width="2"/>' for x in range(60, 1080, 120))
         + ''.join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#1E2638" stroke-width="2"/>' for y in range(0, 1920, 120))
         + '<circle cx="540" cy="960" r="230" fill="none" stroke="#C6F432" stroke-width="2" stroke-dasharray="10 12"/>'
         '<line x1="-100" y1="420" x2="1180" y2="1500" stroke="#2E3852" stroke-width="2"/>'
         '<line x1="1180" y1="420" x2="-100" y2="1500" stroke="#2E3852" stroke-width="2"/></svg>'
         '<div class="num" style="left:500px;top:690px">R 230</div>')
    return (g, 'var(--ink)', '#fff', '#C6F432')


def sc_count(n, bg, fg):
    def f(u):
        return (f'<div class="count" style="color:{fg}">0{n}</div>', bg, 'var(--ink)' if bg in ('var(--lime)', 'var(--paper)') else '#fff',
                'var(--ink)' if bg == 'var(--lime)' else '#C6F432')
    return f


def sc_sonar(u):
    rings = ''.join(f'<div class="sonar" id="so{u}_{k}"></div>' for k in range(5))
    return (rings, '#000', '#fff', '#C6F432')


# ---------------------------------------------------------------- our work (no centre mark: the work is the hero)
def _work(chip, title, sub, inner, bg, fg='#fff', tdir='rtl'):
    lab = (f'<div class="wlab" style="color:{fg}"><div class="wchip">{chip}</div>'
           f'<div class="wtitle" dir="{tdir}">{title}</div>' + (f'<div class="wsub">{sub}</div>' if sub else '') + '</div>')
    return lab + inner


def sc_work_nova(u):
    inner = (f'<div class="browser" id="wb{u}"><div class="bar"><i></i><i></i><i></i><span>nova-electromenager.vercel.app</span></div>'
             '<img src="assets/nova.webp" alt=""></div>')
    return (_work('من أعمالنا', 'NOVA Électroménager', 'متجر إلكتروني كامل، بالدفع', inner, 'var(--paper)', '#0B1220', 'ltr'),
            'var(--paper)', None, None)


def sc_work_mizan(u):
    inner = (f'<div class="browser dark" id="wb{u}" style="top:700px"><div class="bar"><i></i><i></i><i></i><span>Mizan POS</span></div>'
             '<img src="assets/mizan.webp" alt=""></div>')
    return (_work('من منتجات نواة', 'ميزان', 'البيع والمخزون في لوحة وحدة', inner, 'var(--ink)'), 'var(--ink)', None, None)


def sc_work_posts(u):
    imgs = [('post-mizan', -310, -12), ('post-2', 310, 12), ('post-1', 0, 0)]
    inner = ''.join(f'<img class="post" id="wp{u}_{k}" src="assets/{n}.jpg" data-x="{x}" data-r="{r}" alt="">'
                    for k, (n, x, r) in enumerate(imgs))
    return (_work('سوشيال ميديا', 'منشورات من تصميمنا', '', inner, 'var(--indigo)'), 'var(--indigo)', None, None)


def sc_work_nabd(u):
    inner = f'<img class="nabd" id="wn{u}" src="assets/nabd.jpg" alt="">'
    return (_work('هوية + بودكاست', 'نبض', 'من الشعار حتى الغلاف', inner, '#000'), '#000', None, None)


for _f in (sc_work_nova, sc_work_mizan, sc_work_posts, sc_work_nabd):
    _f.nomark = True


# ---------------------------------------------------------------- the edit
# (start, builder) — the next start is this scene's end
E = 0.25  # one 8th note at 120 BPM
EDIT = [
    # wave 1: four 8th-note cuts per service, then one bar-half on real work
    (2.75, sc_web_phone), (3.00, sc_web_url), (3.25, sc_web_code), (3.50, sc_web_blocks), (3.75, sc_work_nova),
    (4.75, sc_pay_dahabia), (5.00, sc_pay_cib), (5.25, sc_pay_ok), (5.50, sc_pay_keys), (5.75, sc_work_mizan),
    (6.75, sc_soc_grid), (7.00, sc_soc_likes), (7.25, sc_soc_follow), (7.50, sc_soc_stories), (7.75, sc_work_posts),
    (8.75, sc_br_type), (9.00, sc_br_dots), (9.25, sc_br_stripes), (9.50, sc_br_grid), (9.75, sc_work_nabd),
    # 10.75 - 14.00: the breath (built separately below)
    # wave 2: countdown on beats, recap on 16ths, sonar, then the dive into the dot
    (14.00, sc_count(4, 'var(--lime)', '#0B1220')), (14.25, sc_count(3, 'var(--ink)', '#1C2540')),
    (14.50, sc_count(2, 'var(--indigo)', '#7A6CFF')), (14.75, sc_count(1, 'var(--paper)', '#E3E1DB')),
    (15.000, sc_web_phone), (15.125, sc_work_nova), (15.250, sc_pay_dahabia), (15.375, sc_work_mizan),
    (15.500, sc_soc_grid), (15.625, sc_work_posts), (15.750, sc_br_dots), (15.875, sc_work_nabd),
    (16.00, sc_sonar),
]
BREATH = (10.75, 14.00)
DIVE = (17.00, FINAL)
ENDS = {}
for k, (t, _) in enumerate(EDIT):
    nxt = EDIT[k + 1][0] if k + 1 < len(EDIT) else DIVE[0]
    ENDS[t] = BREATH[0] if t < BREATH[0] < nxt else nxt

sections, js = [], []
add = js.append


def section(sid, start, end, body, bg, style=''):
    sections.append(f'<section id="{sid}" class="scene clip" data-start="{start}" data-duration="{round(end - start, 3)}" '
                    f'data-track-index="1" style="background:{bg};{style}"><div class="cam">{body}</div></section>')


# Act 1: the core pulses alone, then drops and the ن forms
section('act1', 0, 2.75,
        ''.join(f'<div class="sonar" id="cs{k}"></div>' for k in range(4))
        + '<svg class="m" viewBox="72 72 368 368" style="width:260px;height:260px">'
          f'<path id="arc" d="{ARC_D}" fill="none" stroke="#fff" stroke-width="62" stroke-linecap="round"/>'
          '<circle id="core" cx="256" cy="148" r="40" fill="#C6F432"/></svg>'
          '<div class="corelab" id="corelab">كل شيء يبدا من نواة</div>', '#000')
SPIN = [0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 1.625, 1.75, 1.875]
add('.fromTo("#core",{scale:0,transformOrigin:"256px 148px"},{scale:1,duration:.3,ease:"back.out(3)"},0.05)')
add('.set("#core",{y:108},0)')
for k, t in enumerate(SPIN):
    add(f'.fromTo("#core",{{scale:1.35}},{{scale:1,duration:.12,ease:"power2.out"}},{t})')
for k in range(4):
    add(f'.fromTo("#cs{k}",{{scale:.2,opacity:.9}},{{scale:3.2,opacity:0,duration:1.1,ease:"power2.out"}},{0.25 + k * 0.5})')
add('.fromTo("#corelab",{opacity:0,y:20},{opacity:1,y:0,duration:.3},0.25)')
add('.to("#corelab",{opacity:0,duration:.2},1.75)')
add('.to("#core",{y:0,duration:.35,ease:"bounce.out"},2.0)')
add('.fromTo("#arc",{strokeDasharray:400,strokeDashoffset:400},{strokeDashoffset:0,duration:.4,ease:"power3.out"},2.25)')
add('.fromTo("#act1 svg.m",{scale:1},{scale:.77,duration:.4,ease:"power2.inOut"},2.35)')

# wave scenes
for k, (t, builder) in enumerate(EDIT):
    sid = f'e{k}'
    body, bg, mc, dc = builder(sid)
    end = ENDS[t]
    nomark = getattr(builder, 'nomark', False)
    section(sid, t, end, body + ('' if nomark else mark(mc, dc)), bg)
    d = end - t
    add(f'.fromTo("#{sid} .cam",{{scale:1.08}},{{scale:1,duration:{d:.3f},ease:"power2.out"}},{t})')
    if not nomark:
        add(f'.fromTo("#{sid} .cam > .m",{{scale:.86}},{{scale:1,duration:.18,ease:"back.out(3)"}},{t})')
    else:
        add(f'.fromTo("#{sid} .wlab > *",{{opacity:0,y:30}},{{opacity:1,y:0,duration:{min(.3, d * .6):.2f},stagger:{min(.08, d * .2):.3f}}},{t})')
    name = builder.__name__
    if name in ('sc_work_nova', 'sc_work_mizan'):
        add(f'.fromTo("#wb{sid}",{{rotationX:38,rotationY:-24,y:160,transformPerspective:1600}},{{rotationX:6,rotationY:-6,y:0,duration:{min(.7, d):.2f},ease:"power3.out"}},{t})')
        if d > .5:
            add(f'.to("#wb{sid}",{{rotationY:6,rotationX:3,scale:1.05,duration:{d - .7:.2f},ease:"sine.inOut"}},{t + .7})')
    elif name == 'sc_work_posts':
        for j, (x, r) in enumerate([(-310, -12), (310, 12), (0, 0)]):
            add(f'.fromTo("#wp{sid}_{j}",{{x:0,y:400,rotation:0,opacity:0}},{{x:{x},y:0,rotation:{r},opacity:1,duration:{min(.5, d):.2f},ease:"back.out(1.4)"}},{t + j * min(.08, d * .2):.3f})')
    elif name == 'sc_work_nabd':
        add(f'.fromTo("#wn{sid}",{{rotationY:-120,transformPerspective:1400}},{{rotationY:-8,duration:{min(.6, d):.2f},ease:"back.out(1.3)"}},{t})')
        if d > .5:
            add(f'.to("#wn{sid}",{{rotationY:8,scale:1.05,duration:{d - .6:.2f},ease:"sine.inOut"}},{t + .6})')
    elif name == 'sc_web_phone':
        add(f'.fromTo("#ph{sid} .blk",{{scaleX:0,transformOrigin:"right center"}},{{scaleX:1,duration:.25,stagger:.04}},{t})')
    elif name == 'sc_web_url':
        add(f'.fromTo("#url{sid}",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:{d * .8:.2f},ease:"steps(12)"}},{t})')
    elif name == 'sc_web_code':
        add(f'.fromTo("#code{sid}",{{y:0}},{{y:-200,duration:{d:.2f},ease:"none"}},{t})')
    elif name == 'sc_web_blocks':
        add(f'.fromTo("#cells{sid} .cell",{{scale:0}},{{scale:1,duration:.2,stagger:.02,ease:"back.out(2)"}},{t})')
    elif name in ('sc_pay_dahabia', 'sc_pay_cib'):
        add(f'.fromTo("#bank{sid}",{{rotationY:-60,rotationX:25,transformPerspective:1400}},{{rotationY:-12,rotationX:12,duration:{d:.2f},ease:"power3.out"}},{t})')
    elif name == 'sc_pay_ok':
        add(f'.fromTo("#paid{sid}",{{scale:.5,opacity:0}},{{scale:1,opacity:1,duration:.2,ease:"back.out(2.5)"}},{t})')
    elif name == 'sc_pay_keys':
        add(f'.to("#keys{sid} .key:nth-child(3)",{{backgroundColor:"#C6F432",color:"#0B1220",duration:.05}},{t + .08})')
    elif name == 'sc_soc_grid':
        add(f'.fromTo("#feed{sid} .tile",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.18,stagger:.015}},{t})')
    elif name == 'sc_soc_likes':
        add(f'.fromTo("#pops{sid} .pop",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.2,stagger:.05,ease:"back.out(2)"}},{t})')
    elif name == 'sc_soc_stories':
        add(f'.fromTo("#st{sid}",{{x:200}},{{x:0,duration:{d:.2f},ease:"power3.out"}},{t})')
    elif name == 'sc_br_dots':
        add(f'.fromTo("#dots{sid}",{{scale:1.4,rotation:-8,transformOrigin:"540px 960px"}},{{scale:1,rotation:0,duration:{d:.2f},ease:"power2.out"}},{t})')
    elif name == 'sc_br_stripes':
        add(f'.fromTo("#stp{sid} > div",{{scaleY:0,transformOrigin:"center bottom"}},{{scaleY:1,duration:.22,stagger:.04,ease:"power3.out"}},{t})')
    elif name == 'sc_sonar':
        for j in range(5):
            add(f'.fromTo("#so{sid}_{j}",{{scale:.2,opacity:.9}},{{scale:3.4,opacity:0,duration:.6,ease:"power2.out"}},{t + j * 0.1})')

# Act 3: the breath — the four services around the core
CHIPS = [('موقع', 'left:120px;top:560px'), ('دفع', 'right:120px;top:560px'),
         ('سوشيال', 'left:120px;top:1260px'), ('هوية', 'right:120px;top:1260px')]
chips = ''.join(f'<div class="svc" id="svc{k}" style="{pos}">{w}</div>' for k, (w, pos) in enumerate(CHIPS))
lines = ('<svg class="full" viewBox="0 0 1080 1920" id="links">'
         + ''.join(f'<line x1="540" y1="960" x2="{x}" y2="{y}" stroke="#C6F432" stroke-width="3" stroke-dasharray="6 10"/>'
                   for x, y in [(250, 610), (830, 610), (250, 1310), (830, 1310)]) + '</svg>')
section('breath', BREATH[0], BREATH[1], lines + '<div class="hole2"></div>' + chips + mark('#fff', '#C6F432', 220)
        + '<div class="bline" id="bline">كلشي من نواة واحدة</div>', 'var(--ink)')
WORD_T = [10.75, 11.125, 11.50, 11.875]
add(f'.fromTo("#links line",{{strokeDashoffset:300,opacity:0}},{{strokeDashoffset:0,opacity:1,duration:.3,stagger:.375}},{BREATH[0]})')
for k, t in enumerate(WORD_T):
    add(f'.fromTo("#svc{k}",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.3,ease:"back.out(2.2)"}},{t})')
add('.fromTo("#bline",{opacity:0,y:30},{opacity:1,y:0,duration:.35},12.25)')
add(f'.fromTo("#breath .cam",{{scale:1.06}},{{scale:1,duration:3.25,ease:"power1.out"}},{BREATH[0]})')

# dive: the mark grows until the lime dot fills the screen
section('dive', DIVE[0], DIVE[1], mark('#fff', '#C6F432', 200, 'm dv'), '#000')
add(f'.fromTo("#dive .dv",{{scale:1,transformOrigin:"50% 21%"}},{{scale:28,duration:.8,ease:"power3.in"}},{DIVE[0]})')

# Act 4: lockup + WhatsApp ending
END = ('<div class="lock" id="lock"><div class="lmark" id="lmark"><svg viewBox="0 0 512 512"><rect width="512" height="512" rx="120" fill="#5B4BFF"/>'
       f'<path d="{ARC_D}" fill="none" stroke="#fff" stroke-width="62" stroke-linecap="round"/>'
       '<circle cx="256" cy="148" r="40" fill="#C6F432"/></svg></div>'
       '<div class="ltxt" id="ltxt"><div class="lname">نواة</div><div class="lsub">ستوديو</div></div></div>'
       '<div class="tag" id="tag">نطلق المنتجات الرقمية. ونروي القصص.</div>'
       '<div class="svcline" id="svcline">مواقع · دفع إلكتروني · سوشيال ميديا · هوية بصرية</div>'
       '<div class="wa" id="wa">راسلنا على واتساب</div>'
       '<div class="handle" id="h2">@nawa.studio.ai</div>'
       '<div class="flash" id="flash"></div>')
section('end', FINAL, DUR, END, '#fff')
add(f'.fromTo("#flash",{{opacity:1}},{{opacity:0,duration:.35}},{FINAL})')
add(f'.fromTo("#lmark",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(2.2)"}},{FINAL + .05})')
add(f'.fromTo("#ltxt",{{width:0}},{{width:430,duration:.6,ease:"power3.inOut"}},{FINAL + .45})')
add(f'.fromTo(".lname,.lsub",{{x:-80,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"power3.out",stagger:.08}},{FINAL + .55})')
add(f'.fromTo("#tag",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4}},{FINAL + 1.0})')
add(f'.fromTo("#svcline",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4}},{FINAL + 1.5})')
add(f'.fromTo("#wa",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{FINAL + 2.1})')
add(f'.to("#wa",{{scale:1.06,duration:.4,yoyo:true,repeat:7,ease:"sine.inOut"}},{FINAL + 2.6})')
add(f'.fromTo("#h2",{{opacity:0}},{{opacity:1,duration:.4}},{FINAL + 2.3})')
add(f'.fromTo("#lock",{{scale:1.04}},{{scale:1,duration:3,ease:"power1.out"}},{FINAL})')

CSS = """
:root{--ink:#0B1220;--indigo:#5B4BFF;--lime:#C6F432;--paper:#F6F5F2;--font:'Plex Ar',sans-serif}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
#root{position:relative;width:100%;height:100%;overflow:hidden;font-family:var(--font);color:#fff;background:#000}
.scene{position:absolute;inset:0;overflow:hidden}
.cam{position:absolute;inset:0}
.full{position:absolute;left:0;top:0;width:1080px;height:1920px}
.m{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);z-index:5}
.sonar{position:absolute;left:390px;top:810px;width:300px;height:300px;border-radius:50%;border:3px solid #C6F432;opacity:0}
.corelab{position:absolute;left:150px;right:150px;top:1240px;text-align:center;font-size:46px;font-weight:700;color:#fff}
.phone{position:absolute;left:300px;top:420px;width:480px;height:1080px;border-radius:70px;border:12px solid #0B1220;background:#fff;
 padding:90px 40px;display:flex;flex-direction:column;gap:26px;align-items:flex-end;box-shadow:0 40px 90px rgba(11,18,32,.18)}
.blk{width:100%;border-radius:22px;background:#D9D7D0}
.urlbar{position:absolute;left:80px;right:80px;top:640px;height:130px;border-radius:65px;background:#F1F0EC;border:3px solid #E3E1DB;
 display:flex;align-items:center;gap:24px;padding:0 50px;direction:ltr}
.url{font-size:56px;font-weight:700;color:#0B1220;font-family:var(--font)}
.caret{width:5px;height:64px;background:#5B4BFF}
.urlsub{position:absolute;left:120px;right:120px;top:1230px;text-align:center;font-size:44px;font-weight:700;color:#0B1220}
.code{position:absolute;left:90px;right:90px;top:220px;font-size:40px;line-height:74px;color:#8FA0C8;direction:ltr;text-align:left;white-space:pre;font-family:monospace}
.code div:nth-child(3n){color:#C6F432}.code div:nth-child(4n){color:#9B90FF}
.cells{position:absolute;left:90px;right:90px;top:330px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px;grid-auto-rows:280px}
.cell{border-radius:36px}
.bank{position:absolute;left:150px;top:690px;width:780px;height:490px;border-radius:44px;padding:50px;display:flex;flex-direction:column;
 justify-content:space-between;box-shadow:0 50px 100px rgba(0,0,0,.35);direction:ltr}
.bank b{font-size:64px;text-align:right}.bank span{font-size:44px;letter-spacing:4px;font-family:monospace}
.bank.lime{background:linear-gradient(135deg,#D8FF5A,#A9D81F);color:#0B1220}
.bank.dark{background:linear-gradient(135deg,#1F2A44,#0B1220);border:2px solid #2E3852;color:#fff}
.chip{display:block;width:110px;height:80px;border-radius:16px;background:linear-gradient(135deg,#F3E2A0,#C9A64A)}
.paid{position:absolute;left:330px;top:560px;display:flex;align-items:center;gap:16px;background:var(--lime);color:#0B1220;
 border-radius:60px;padding:20px 40px;font-size:48px;font-weight:700}
.amount{position:absolute;left:0;right:0;top:1180px;text-align:center;font-size:130px;font-weight:700;color:#0B1220;direction:ltr}
.amount small{font-size:60px}
.keys{position:absolute;left:180px;top:480px;display:grid;grid-template-columns:repeat(3,200px);gap:30px}
.key{height:200px;border-radius:50px;background:#151D2E;border:2px solid #232D45;display:grid;place-items:center;font-size:80px;font-weight:700;color:#5B6377}
.key:nth-child(5){background:transparent;border-color:transparent;color:transparent}
.feed{position:absolute;left:90px;top:510px;display:grid;grid-template-columns:repeat(3,280px);gap:20px}
.feed .tile{height:280px;border-radius:30px;box-shadow:0 14px 34px rgba(11,18,32,.08)}
.pop{position:absolute;display:flex;align-items:center;gap:16px;background:#5B4BFF;border-radius:50px;padding:18px 30px;font-size:44px;font-weight:700;direction:ltr}
.huge{position:absolute;left:0;right:0;top:300px;text-align:center;font-size:240px;font-weight:700;direction:ltr}
.under{position:absolute;left:120px;right:120px;top:1300px;text-align:center;font-size:52px;font-weight:700}
.ink{color:#0B1220}
.stories{position:absolute;left:0;top:800px;width:1080px;height:320px}
.story{position:absolute;top:0;width:320px;height:320px;border-radius:50%;border:12px solid #C6F432;background:#4436E8}
.story.main{background:#0B1220;border-color:#fff}
.spec{position:absolute;left:0;right:0;top:250px;text-align:center;font-size:300px;font-weight:700;color:#0B1220;line-height:360px}
.speclab{position:absolute;left:0;right:0;top:1250px;text-align:center;font-size:38px;color:#5A6170;direction:ltr;line-height:54px}
.stripes{position:absolute;inset:0;display:flex}
.stripes > div{flex:1;position:relative}
.stripes span{position:absolute;bottom:260px;left:0;right:0;text-align:center;font-size:26px;color:#8A8F9A;transform:rotate(-90deg);direction:ltr}
.num{position:absolute;font-size:26px;color:#8A93A8;direction:ltr}
.count{position:absolute;left:0;right:0;top:420px;text-align:center;font-size:900px;font-weight:700;line-height:1000px;direction:ltr}
.svc{position:absolute;width:300px;height:110px;border-radius:55px;background:#fff;color:#0B1220;display:grid;place-items:center;font-size:48px;font-weight:700}
.hole2{position:absolute;left:390px;top:810px;width:300px;height:300px;border-radius:50%;background:#0B1220}
.bline{position:absolute;left:100px;right:100px;top:1560px;text-align:center;font-size:56px;font-weight:700;color:#C6F432}
.lock{position:absolute;left:50%;top:760px;transform:translate(-50%,-50%);display:flex;align-items:center;gap:36px;direction:rtl}
.lmark svg{width:230px;height:230px;display:block}
.ltxt{overflow:hidden}
.lname{font-size:190px;font-weight:700;color:var(--ink);line-height:200px}
.lsub{font-size:44px;font-weight:500;color:#5B4BFF;line-height:50px;margin-top:-10px}
.tag{position:absolute;left:120px;right:120px;top:960px;text-align:center;font-size:46px;font-weight:700;color:var(--ink)}
.svcline{position:absolute;left:100px;right:100px;top:1060px;text-align:center;font-size:36px;color:#5A6170}
.wa{position:absolute;left:250px;width:580px;top:1210px;height:120px;border-radius:60px;background:#25D366;color:#fff;
 display:grid;place-items:center;font-size:48px;font-weight:700;box-shadow:0 20px 50px rgba(37,211,102,.35)}
.handle{position:absolute;left:200px;right:200px;top:1380px;text-align:center;font-size:34px;color:#8A8F9A;direction:ltr}
.flash{position:absolute;inset:0;background:#C6F432}
.wlab{position:absolute;left:90px;right:90px;top:300px;text-align:center}
.wchip{display:inline-block;background:var(--lime);color:var(--ink);border-radius:40px;padding:10px 30px;font-size:34px;font-weight:700}
.wtitle{font-size:88px;font-weight:700;margin-top:20px;line-height:1.15}
.wsub{font-size:40px;opacity:.75;margin-top:8px}
.browser{position:absolute;left:60px;width:960px;top:780px;border-radius:28px;overflow:hidden;background:#fff;box-shadow:0 50px 100px rgba(11,18,32,.3)}
.browser .bar{height:58px;background:#ECEAE4;display:flex;align-items:center;gap:12px;padding:0 24px;direction:ltr}
.browser.dark{background:#0B1220;border:2px solid #232D45}.browser.dark .bar{background:#151D2E}
.bar i{display:block;width:16px;height:16px;border-radius:50%;background:#C9C6BE}
.bar span{margin-left:20px;font-size:22px;color:#6B7180;font-family:monospace}
.browser img{display:block;width:100%}
.post{position:absolute;left:310px;top:760px;width:460px;border-radius:26px;box-shadow:0 40px 80px rgba(0,0,0,.35)}
.nabd{position:absolute;left:220px;top:720px;width:640px;height:640px;border-radius:40px;box-shadow:0 50px 100px rgba(91,75,255,.35)}
"""

html = f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>Nawa — Core reel</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{fonts}{CSS}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
  <audio id="sfx" src="assets/music.wav" data-start="0" data-duration="{DUR}" data-track-index="10" data-volume="1"></audio>
  {''.join(sections)}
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
open(f'{outdir}/index.html', 'w', encoding='utf-8').write(html)

cues = {
    'dur': DUR, 'bpm': BPM, 'final': FINAL, 'drop': 2.0, 'intro': SPIN,
    'breath': list(BREATH), 'dive': list(DIVE), 'count': [14.0, 14.25, 14.5, 14.75], 'recap': [15.0, 16.0],
    'chips': WORD_T, 'line': 12.25,
    # every cut is a note: 'n' scene cut, 'w' a work reveal (chord stab), 'r' recap 16ths
    'hits': [[t, 'w' if getattr(b, 'nomark', False) else 'n'] for t, b in EDIT if t < BREATH[0]]
            + [[t, 'r'] for t, b in EDIT if 15.0 <= t < 16.0],
}
json.dump(cues, open(f'{outdir}/cues.json', 'w'), indent=1)
print('wrote', outdir, len(sections), 'scenes')
