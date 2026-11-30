BC=lambda cls,name,st:f'<div class="bcard {cls}" style="{st}"><div style="display:flex;justify-content:space-between"><span class="chipx"></span><span style="font-size:24px;opacity:.85">)))</span></div><div class="num">•••• •••• •••• 2026</div><div class="nm"><span></span>{name}</div></div>'
CFG={'name':'Payment','vo':15.2,'end':12.35,
'caps':[(3.5,8.7,'في نواة، نزيدولك الدفع بالذهبية وCIB في موقعك ولا متجرك'),(8.7,12.3,'يخلّص من التيليفون في دقيقة، والطلبات الملغاة تنقص'),(12.35,13.95,'الاستشارة الأولى بلاش'),(13.95,15.3,'راسلنا على واتساب')],
'scenes':['''<section id="s1" class="scene clip" data-start="0" data-duration="3.5" data-track-index="1" style="display:flex;flex-direction:column;justify-content:center">{BRAND}
<h1 style="font-size:92px;line-height:1.4;font-weight:700"><span style="display:block" id="s1a">الزبون حاب يشري…</span><span style="display:block" id="s1b">بصح يستنى التوصيل</span><span style="display:block" id="s1c"><span class="mark">باش يخلّص؟</span></span></h1></section>''',
'''<section id="s2" class="scene clip" data-start="3.5" data-duration="5.2" data-track-index="1" style="background:var(--indigo)">{BRAND}
<div class="card" id="s2card" style="position:absolute;right:90px;top:420px;width:560px;background:#fff;color:var(--ink);border-radius:30px;padding:30px;box-shadow:0 30px 60px rgba(0,0,0,.3)"><div style="font-size:32px;font-weight:700;display:flex;justify-content:space-between">الدفع<span style="direction:ltr">4 500 DA</span></div>
<div style="display:flex;gap:14px;margin-top:20px;font-size:28px;font-weight:700"><div style="flex:1;border:3px solid var(--indigo);background:#EEECFF;border-radius:18px;padding:18px">الذهبية</div><div style="flex:1;border:3px solid var(--line);border-radius:18px;padding:18px">CIB</div></div>
<div style="height:62px;border-radius:16px;border:2px solid var(--line);margin-top:14px;display:flex;align-items:center;padding:0 20px;font-size:26px;color:var(--muted);direction:ltr">•••• •••• •••• ••••</div>
<div style="margin-top:18px;height:74px;border-radius:99px;background:var(--indigo);color:#fff;display:grid;place-items:center;font-size:32px;font-weight:700">ادفع الآن</div></div>'''+BC('gold','EDAHABIA','left:60px;top:470px;width:330px;height:210px;transform:rotate(-8deg)').replace('class="bcard gold"','class="bcard gold" id="g1"')+BC('cib','CIB','left:80px;top:720px;width:330px;height:210px;transform:rotate(5deg)').replace('class="bcard cib"','class="bcard cib" id="c1"')+'''</section>''',
'''<section id="s3" class="scene clip" data-start="8.7" data-duration="3.65" data-track-index="1">{BRAND}
<div id="s3ph" style="position:absolute;left:390px;top:400px;width:300px;height:560px;border-radius:44px;border:12px solid #222B3D;background:#fff;color:var(--ink);display:flex;flex-direction:column;align-items:center;gap:20px;padding-top:110px"><div id="s3ok" style="width:130px;height:130px;border-radius:50%;background:var(--lime);display:grid;place-items:center;font-size:70px;font-weight:700">✓</div><div style="font-size:36px;font-weight:700">تم الدفع</div><div style="font-size:38px;font-weight:700;direction:ltr">4 500 DA</div></div>
<div class="chip" id="s3c" style="right:90px;top:980px"><span class="dot">↓</span>طلبات ملغاة أقل</div></section>'''],
'tl':'''tl.fromTo("#s1a",{opacity:0,y:60},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05)
  .fromTo("#s1b",{opacity:0,y:60},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.35)
  .fromTo("#s1c",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.4,ease:"back.out(2)"},2.1);
tl.fromTo("#s2card",{opacity:0,y:100},{opacity:1,y:0,duration:.5,ease:"power3.out"},3.5)
  .fromTo("#g1",{opacity:0,x:-120},{opacity:1,x:0,duration:.5,ease:"power3.out"},5.1)
  .fromTo("#c1",{opacity:0,x:-120},{opacity:1,x:0,duration:.5,ease:"power3.out"},6.3)
  .fromTo("#s2card",{rotationX:55,rotationY:-28,transformPerspective:1400},{rotationX:10,rotationY:-14,duration:.8,ease:"power3.out"},3.5)
  .to("#s2card",{rotationY:-4,rotationX:4,duration:4.2,ease:"sine.inOut"},4.4)
  .fromTo("#g1",{rotationY:-110,transformPerspective:1400},{rotationY:-20,duration:.7,ease:"power3.out"},5.1)
  .fromTo("#c1",{rotationY:-110,transformPerspective:1400},{rotationY:-20,duration:.7,ease:"power3.out"},6.3)
  .to("#g1,#c1",{rotationY:-6,duration:1.6,ease:"sine.inOut"},7.0)
  .to("#s2card",{scale:1.14,duration:.8,ease:"power2.inOut"},4.3)
  .to("#s2card",{scale:1,duration:.8,ease:"power2.inOut"},6.0)
  .fromTo("#s3ph",{scale:.85},{scale:1.12,duration:1.2,ease:"power2.out"},9.2)
  .to("#s3ph",{scale:1,duration:.9,ease:"power2.inOut"},11.0)
  .to("#s2card",{y:-20,duration:1.6,ease:"sine.inOut"},7.0);
tl.fromTo("#s3ph",{opacity:0,y:100},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.7)
  .fromTo("#s3ph",{rotationY:-95,transformPerspective:1400},{rotationY:-14,duration:.7,ease:"power3.out"},8.7)
  .to("#s3ph",{rotationY:10,duration:2.9,ease:"sine.inOut"},9.4)
  .fromTo("#s3ok",{scale:0},{scale:1,duration:.45,ease:"back.out(2.5)"},9.3)
  .fromTo("#s3c",{opacity:0,x:60},{opacity:1,x:0,duration:.35},10.4);'''}
