LOGO='<svg viewBox="0 0 512 512" style="width:230px;height:230px"><rect width="512" height="512" rx="120" fill="#5B4BFF"/><path d="M146 236 A110 110 0 0 0 366 236" fill="none" stroke="#fff" stroke-width="62" stroke-linecap="round"/><circle cx="256" cy="148" r="40" fill="#C6F432"/></svg>'
CFG={'name':'Brand','vo':16.0,'end':12.8,
'caps':[(4.0,6.1,'الزبون يحكم على مشروعك في ثواني'),(6.15,9.3,'في نواة، نصمّمولك هوية كاملة'),(9.3,12.8,'شعار، ألوان، خطوط، وحسابات جاهزة'),(12.84,14.7,'الاستشارة الأولى بلاش'),(14.76,16.1,'راسلنا على واتساب')],
'scenes':['''<section id="s1" class="scene clip" data-start="0" data-duration="3.95" data-track-index="1" style="display:flex;flex-direction:column;justify-content:center">{BRAND}
<h1 style="font-size:100px;line-height:1.4;font-weight:700"><span style="display:block" id="s1a">لوغو من الإنترنت…</span><span style="display:block" id="s1b">وألوان تتبدّل</span><span style="display:block" id="s1c"><span class="mark">في كل منشور؟</span></span></h1></section>''',
'''<section id="s2" class="scene clip" data-start="3.95" data-duration="2.2" data-track-index="1">{BRAND}
<div class="vs2"><div id="v1" style="background:#2A3142;color:#C3C8D4"><h3>بدون هوية</h3><div>لوغو من الإنترنت</div><div>ألوان عشوائية</div><div>حسابات بلا غلاف</div></div><div id="v2" style="background:var(--lime);color:var(--ink)"><h3>مع نواة</h3><div>شعار يحكي قصتك</div><div>ألوان ثابتة</div><div>حسابات جاهزة</div></div></div></section>''',
'''<section id="s3" class="scene clip" data-start="6.15" data-duration="3.15" data-track-index="1" style="background:var(--paper);color:var(--ink)">{BRAND}
<div id="s3board" style="position:absolute;left:90px;right:90px;top:400px;height:420px;background:#fff;border-radius:30px;box-shadow:0 30px 60px rgba(0,0,0,.15);display:grid;grid-template-columns:1fr 1.15fr;align-items:center;padding:30px;gap:20px"><div style="display:grid;place-items:center" id="s3logo">'''+LOGO+'''</div><div><div style="font-size:64px;font-weight:700" id="s3type">Aa أب</div><div class="sw" id="s3sw1" data-layout-ignore><span style="background:#5B4BFF;color:#fff">#5B4BFF</span><span style="background:#0B1220;color:#fff">#0B1220</span></div><div class="sw" id="s3sw2" data-layout-ignore><span style="background:#C6F432">#C6F432</span><span style="background:#F6F5F2;border:2px solid #E3E1DB">#F6F5F2</span></div></div></div>
<div class="proof" id="s3proof" style="left:90px;right:auto;top:300px">✓ هوية نواة: من تصميمنا</div></section>''',
'''<section id="s3b" class="scene clip" data-start="9.3" data-duration="3.5" data-track-index="1" style="background:var(--paper);color:var(--ink)">{BRAND}
<div class="proof" style="left:90px;right:auto;top:300px">✓ هوية نواة: من تصميمنا</div>
<div id="wall" data-layout-allow-overflow style="position:absolute;left:90px;top:400px;width:900px;height:520px;transform-style:preserve-3d">
<div id="wcov" style="position:absolute;left:0;top:0;width:900px;height:300px;border-radius:24px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.25)"><img src="assets/fb-cover.jpg" alt="" style="width:100%;height:100%;object-fit:cover"></div>
<div id="wp0" style="position:absolute;left:40px;top:200px;width:250px;height:333px;border-radius:20px;overflow:hidden;border:6px solid #fff;box-shadow:0 30px 60px rgba(0,0,0,.3)"><img src="assets/post-1.jpg" alt="" style="width:100%;height:100%;object-fit:cover"></div><div id="wp1" style="position:absolute;left:325px;top:200px;width:250px;height:333px;border-radius:20px;overflow:hidden;border:6px solid #fff;box-shadow:0 30px 60px rgba(0,0,0,.3)"><img src="assets/post-2.jpg" alt="" style="width:100%;height:100%;object-fit:cover"></div><div id="wp2" style="position:absolute;left:610px;top:200px;width:250px;height:333px;border-radius:20px;overflow:hidden;border:6px solid #fff;box-shadow:0 30px 60px rgba(0,0,0,.3)"><img src="assets/post-3.jpg" alt="" style="width:100%;height:100%;object-fit:cover"></div>
</div>
<div style="position:absolute;left:90px;right:90px;top:960px;display:flex;gap:14px;justify-content:flex-start;flex-wrap:wrap"><div class="chip" id="t0" style="position:static;font-size:32px">شعار</div><div class="chip" id="t1" style="position:static;font-size:32px">ألوان</div><div class="chip" id="t2" style="position:static;font-size:32px">خطوط</div><div class="chip" id="t3" style="position:static;font-size:32px">حسابات جاهزة</div></div></section>'''],
'tl':'''tl.fromTo("#s1a",{opacity:0,y:60},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05)
  .fromTo("#s1b",{opacity:0,y:60},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.6)
  .fromTo("#s1c",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.4,ease:"back.out(2)"},2.5);
tl.fromTo("#v1",{opacity:0,x:60},{opacity:1,x:0,duration:.4},3.95)
  .fromTo("#v2",{opacity:0,x:-60},{opacity:1,x:0,duration:.4},4.7);
tl.fromTo("#s3board",{opacity:0,y:80},{opacity:1,y:0,duration:.5,ease:"power3.out"},6.15)
  .fromTo("#s3logo",{scale:.5,opacity:0},{scale:1,opacity:1,duration:.5,ease:"back.out(2)"},6.5)
  .fromTo("#s3proof",{opacity:0,y:-30},{opacity:1,y:0,duration:.35},7.2)
  .fromTo("#s3board",{rotationX:50,rotationY:20,transformPerspective:1400},{rotationX:8,rotationY:-8,duration:.8,ease:"power3.out"},6.15)
  .to("#s3board",{rotationY:8,rotationX:4,duration:2.2,ease:"sine.inOut"},7.0)
  .fromTo("#wall",{opacity:0,rotationX:62,rotationY:-32,z:-500,transformPerspective:1600},{opacity:1,rotationX:20,rotationY:-14,z:0,duration:.8,ease:"power3.out"},9.3)
  .to("#wall",{rotationY:10,rotationX:14,duration:2.6,ease:"sine.inOut"},10.1)
  .fromTo("#wp0",{opacity:0,y:80,z:0},{opacity:1,y:0,z:70,duration:.45,ease:"back.out(1.6)"},9.6)
  .fromTo("#wp1",{opacity:0,y:80,z:0},{opacity:1,y:0,z:110,duration:.45,ease:"back.out(1.6)"},9.75)
  .fromTo("#wp2",{opacity:0,y:80,z:0},{opacity:1,y:0,z:70,duration:.45,ease:"back.out(1.6)"},9.9)
  .fromTo("#wall",{scale:.85},{scale:1.15,duration:1.6,ease:"power2.inOut"},9.6)
  .to("#wall",{scale:.95,duration:1.2,ease:"power2.inOut"},11.4)
  .fromTo("#s3logo svg",{rotationY:-180,transformPerspective:1000},{rotationY:0,duration:.8,ease:"back.out(1.4)"},6.5)
  .fromTo("#s3logo circle",{y:-140,opacity:0},{y:0,opacity:1,duration:.6,ease:"bounce.out"},7.1)
  .fromTo("#s3logo path",{strokeDasharray:400,strokeDashoffset:400},{strokeDashoffset:0,duration:.7,ease:"power2.out"},6.6)
  .fromTo("#s3type",{opacity:0,scale:.4,rotationX:-80,transformPerspective:1000},{opacity:1,scale:1,rotationX:0,duration:.5,ease:"back.out(2)"},7.0)
  .fromTo("#s3sw1 span,#s3sw2 span",{opacity:0,scale:0,rotation:-20},{opacity:1,scale:1,rotation:0,duration:.35,ease:"back.out(2.4)",stagger:.18},7.4)
  .to("#s3sw1 span,#s3sw2 span",{y:-8,duration:.25,yoyo:true,repeat:1,stagger:.1,ease:"sine.inOut"},8.4)
  .to("#s3logo svg",{scale:1.08,duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"},8.6)
  .fromTo("#t0",{opacity:0,y:30},{opacity:1,y:0,duration:.3},9.3)
  .fromTo("#t1",{opacity:0,y:30},{opacity:1,y:0,duration:.3},10.1)
  .fromTo("#t2",{opacity:0,y:30},{opacity:1,y:0,duration:.3},10.7)
  .fromTo("#t3",{opacity:0,y:30},{opacity:1,y:0,duration:.3},11.2);'''}
