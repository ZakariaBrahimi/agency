CFG={'name':'Social','vo':14.8,'end':12.0,
'caps':[(3.15,6.0,'في نواة، نخطّطولك محتوى الشهر كامل'),(6.0,9.8,'نصمّموه بهوية مشروعك، وينتشر وحدو في وقتو'),(9.8,11.95,'وانت توافق من التيليفون برك'),(12.0,13.5,'الاستشارة الأولى بلاش'),(13.5,15.0,'راسلنا على واتساب')],
'scenes':['''<section id="s1" class="scene clip" data-start="0" data-duration="3.15" data-track-index="1" style="display:flex;flex-direction:column;justify-content:center">{BRAND}
<h1 style="font-size:118px;line-height:1.2;font-weight:700"><span style="display:block" id="s1a">واش ننشرو</span><span style="display:block" id="s1b"><span class="mark">اليوم؟</span></span><span style="display:block;font-size:54px;font-weight:500;margin-top:30px;opacity:.85" id="s1c">نفس السؤال كل صباح…</span></h1></section>''',
'''<section id="s2" class="scene clip" data-start="3.15" data-duration="6.65" data-track-index="1" style="background:var(--indigo)">{BRAND}
<div class="ph" id="p1" style="left:90px;top:440px;transform:rotate(-5deg)"><img src="assets/process-2.jpg" alt=""></div>
<div class="ph" id="p2" style="left:400px;top:400px;z-index:2"><img src="assets/mizan-1.jpg" alt=""></div>
<div class="ph" id="p3" style="left:710px;top:440px;transform:rotate(5deg)"><img src="assets/services-1.jpg" alt=""></div>
<div class="proof" id="s2proof" style="right:90px;top:385px;z-index:3">✓ منشورات حقيقية من حساب نواة</div></section>''',
'''<section id="s3" class="scene clip" data-start="9.8" data-duration="2.2" data-track-index="1">{BRAND}
<div class="note" id="s3note"><div class="ic">'''+'<svg viewBox="0 0 512 512" style="width:64px;height:64px"><path d="M146 236 A110 110 0 0 0 366 236" fill="none" stroke="#fff" stroke-width="62" stroke-linecap="round"/><circle cx="256" cy="148" r="40" fill="#C6F432"/></svg>'+'''</div><div><b>منشور جديد جاهز</b><i>الخميس 18:00 · إنستغرام</i></div><div class="okbtn" id="s3ok">موافق ✓</div></div></section>'''],
'tl':'''tl.fromTo("#s1a",{opacity:0,y:60},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05)
  .fromTo("#s1b",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.4,ease:"back.out(2)"},0.6)
  .fromTo("#s1c",{opacity:0},{opacity:1,duration:.4},1.4);
tl.fromTo("#p2",{opacity:0,y:120},{opacity:1,y:0,duration:.5,ease:"power3.out"},3.15)
  .fromTo("#p1",{opacity:0,x:-80},{opacity:1,x:0,duration:.5,ease:"power3.out"},3.5)
  .fromTo("#p3",{opacity:0,x:80},{opacity:1,x:0,duration:.5,ease:"power3.out"},3.8)
  .fromTo("#s2proof",{opacity:0,y:-30},{opacity:1,y:0,duration:.35},4.4)
  .fromTo("#p2",{rotationX:45,z:-300,transformPerspective:1400},{rotationX:0,z:0,duration:.7,ease:"power3.out"},3.15)
  .fromTo("#p1",{rotationY:75,transformPerspective:1400},{rotationY:30,duration:.7,ease:"power3.out"},3.5)
  .fromTo("#p3",{rotationY:-75,transformPerspective:1400},{rotationY:-30,duration:.7,ease:"power3.out"},3.8)
  .to("#p2",{rotationY:-12,duration:3.7,ease:"sine.inOut"},6.0)
  .to("#p1",{rotationY:14,duration:3.7,ease:"sine.inOut"},6.0)
  .to("#p3",{rotationY:-14,duration:3.7,ease:"sine.inOut"},6.0)
  .to("#p2",{scale:1.2,duration:.9,ease:"power2.inOut"},5.0)
  .to("#p2",{scale:1,duration:.9,ease:"power2.inOut"},7.2)
  .to("#p1,#p3",{scale:.92,duration:.9,ease:"power2.inOut"},5.0)
  .to("#p1,#p3",{scale:1,duration:.9,ease:"power2.inOut"},7.2)
  .to("#p2",{y:-40,duration:3.7,ease:"sine.inOut"},6.0)
  .to("#p1",{y:30,duration:3.7,ease:"sine.inOut"},6.0)
  .to("#p3",{y:30,duration:3.7,ease:"sine.inOut"},6.0);
tl.fromTo("#s3note",{opacity:0,y:80,rotationX:-70,transformPerspective:1400},{opacity:1,y:0,rotationX:0,duration:.5,ease:"back.out(1.6)"},9.8)
  .fromTo("#s3ok",{scale:1},{scale:1.12,duration:.25,yoyo:true,repeat:1},10.8);'''}
