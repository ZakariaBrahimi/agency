"""Build a Nawa service video composition (index.html) from a scene config."""
import json,sys
HEAD=open(sys.argv[1]).read()
LOGO='<svg viewBox="0 0 512 512"><rect width="512" height="512" rx="120" fill="#5B4BFF"/><path d="M146 236 A110 110 0 0 0 366 236" fill="none" stroke="#fff" stroke-width="62" stroke-linecap="round"/><circle cx="256" cy="148" r="40" fill="#C6F432"/></svg>'
WA='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-12.3 7.4L3 21l2.1-5.6A8.5 8.5 0 1 1 21 11.5z"/></svg>'
def brand(): return f'<div class="brand">{LOGO}نواة</div>'
def endcard(sid,start,dur):
    return (sid,start,dur,'',f'''<section id="{sid}" class="scene clip" data-start="{start}" data-duration="{dur}" data-track-index="1" style="background:var(--indigo);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px;padding:290px 90px 840px;text-align:center">
<div class="big" id="{sid}logo">{LOGO.replace('fill="#5B4BFF"','fill="#0B1220"').replace('<svg','<svg style="width:140px;height:140px"')}</div>
<h2 id="{sid}h" style="font-size:74px;line-height:1.2;font-weight:700"><span style="display:block">الاستشارة الأولى</span><span style="display:block"><span class="mark">مجانية</span></span></h2>
<div class="wa" id="{sid}cta">{WA}راسلنا على واتساب</div>
<div class="handle" id="{sid}handle">@nawa.studio.ai</div></section>''')
def endtl(sid,t):
    return f'''tl.fromTo("#{sid}logo",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2)"}},{t})
  .fromTo("#{sid}h",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.4}},{t+0.25})
  .fromTo("#{sid}cta",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{t+1.4})
  .to("#{sid}cta",{{scale:1.06,duration:.4,yoyo:true,repeat:5,ease:"sine.inOut"}},{t+1.9})
  .fromTo("#{sid}handle",{{opacity:0}},{{opacity:1,duration:.4}},{t+1.7});'''
def build(cfg,out):
    caps=''.join(f'<div class="clip cap" id="cap{i}" data-start="{a}" data-duration="{round(b-a,2)}" data-track-index="9"><span>{t}</span></div>' for i,(a,b,t) in enumerate(cfg['caps']))
    end=cfg['end']
    scenes=cfg['scenes']+[endcard('send',end,round(17-end,2))[4]]
    tl=cfg['tl']+'\n'+endtl('send',end)
    music=f'''<audio id="music" src="assets/music.mp3" data-start="0" data-duration="17" data-track-index="11" data-volume="1" data-automation='{json.dumps({"version":1,"lanes":[{"target":"volume","points":[{"t":0,"v":0},{"t":0.6,"v":0.13},{"t":cfg["vo"],"v":0.13}]+([{"t":cfg["vo"]+0.5,"v":0.28},{"t":16.2,"v":0.28}] if cfg["vo"]+0.5<16.2 else [])+[{"t":17,"v":0}]}]})}'></audio>'''
    html=HEAD.replace('<title>Nawa — Website ad</title>',f'<title>Nawa — {cfg["name"]} ad</title>')+f'''<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="17" data-width="1080" data-height="1920">
  <audio id="vo" src="assets/vo.mp3" data-start="0" data-duration="{cfg['vo']}" data-track-index="10"></audio>
  {music}
  {''.join(x.replace('{BRAND}',brand()) for x in scenes)}
  {caps}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{tl}
window.__timelines["main"] = tl;
</script>
</body>
</html>'''
    open(out,'w').write(html)
if __name__=='__main__':
    import importlib.util
    spec=importlib.util.spec_from_file_location('c',sys.argv[2]);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    build(m.CFG,sys.argv[3])
