import json, re, os, sys
from configs import SITES
ROOT = sys.argv[1]
hotel = open(os.path.join(ROOT, 'hotel/index.html'), encoding='utf-8').read()
CSS = re.search(r'<style>(.*?)</style>', hotel, re.S).group(1)
U = lambda i, w=800: f"https://images.unsplash.com/photo-{i}?auto=format&fit=crop&w={w}&q=70"

BODY = r'''
<div class="demobar" data-i="demobar"></div>
<nav id="nav"><div class="wrap nav">
 <a href="#top" class="logo"><span class="mk">%LOGO%</span><span><span data-i="brand"></span><small>%SUB%</small></span></a>
 <div class="links"><a href="#cards" data-i="n1"></a><a href="#amenities" data-i="n2"></a><a href="#gallery" data-i="n3"></a><a href="#reviews" data-i="n4"></a><a href="#location" data-i="n5"></a></div>
 <div class="nr"><button class="lang tap" id="lang">English</button><a href="#book" class="btn sm tap" data-i="booknow"></a></div>
</div></nav>
<header class="hero" id="top">
 <div class="bg"><img src="%HERO%" alt="" onerror="this.remove()"></div>
 <div class="wrap in">
  <div class="stars" data-i="kicker"></div>
  <h1 class="serif" data-i="h1"></h1>
  <p data-i="hp"></p>
  <div class="cta"><a href="#book" class="btn gold tap" data-i="cta1"></a><button class="btn ghost tap" data-wa data-i="wa"></button></div>
 </div>
</header>
<div class="wrap book" id="book"><form class="bk" id="bk"></form></div>
<section id="cards"><div class="wrap">
 <div class="eyebrow" data-i="e1"></div><h2 class="serif" data-i="h2c"></h2><p class="lead" data-i="lc"></p>
 <div class="grid rooms" id="cardsGrid"></div>
</div></section>
<section class="dark" id="amenities"><div class="wrap">
 <div class="eyebrow" data-i="e2"></div><h2 class="serif" data-i="h2a"></h2><p class="lead" data-i="la"></p>
 <div class="grid am" id="am"></div>
</div></section>
<section id="gallery"><div class="wrap">
 <div class="eyebrow" data-i="e3"></div><h2 class="serif" data-i="h2g"></h2>
 <div class="grid gal">%GAL%</div>
</div></section>
<section id="reviews" style="padding-top:0"><div class="wrap">
 <div class="eyebrow" data-i="e4"></div><h2 class="serif" data-i="h2v"></h2>
 <div class="score"><span class="big">%SCORE%</span><div><div class="stars" style="color:var(--gold)">★★★★★</div><span class="lead" style="font-size:14px" data-i="sc"></span></div></div>
 <div class="grid rv" id="rv"></div>
</div></section>
<section id="location" style="padding-top:0"><div class="wrap">
 <div class="eyebrow" data-i="e5"></div><h2 class="serif" data-i="h2l"></h2>
 <div class="loc">
  <div class="map"><svg viewBox="0 0 400 260" preserveAspectRatio="xMidYMid slice"><rect width="400" height="260" fill="#e7ebe8"/><path d="M0 200 C80 180 140 225 230 200 S360 170 400 185 V260 H0Z" fill="#cfe3d2"/><g stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"><path d="M-10 70 H410"/><path d="M120 -10 V200"/><path d="M290 -10 L250 200"/><path d="M-10 140 C100 120 300 130 410 110"/></g><g fill="#d6ddd8"><rect x="20" y="20" width="80" height="38" rx="6"/><rect x="140" y="85" width="90" height="40" rx="6"/><rect x="310" y="15" width="70" height="44" rx="6"/><rect x="30" y="85" width="70" height="40" rx="6"/></g></svg><div class="pin" data-i="pin"></div></div>
  <div class="info"><div id="inf"></div><button class="btn tap" data-demo="map" data-i="dir"></button></div>
 </div>
</div></section>
<section style="padding-top:0"><div class="wrap">
 <div class="eyebrow" data-i="e6"></div><h2 class="serif" data-i="h2f"></h2><div id="faq"></div>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="final">
 <h2 class="serif" data-i="fh"></h2><p data-i="fp"></p>
 <div class="cta"><a href="#book" class="btn gold tap" data-i="booknow"></a><button class="btn ghost tap" data-wa data-i="wa"></button></div>
</div></div></section>
<footer><div class="wrap"><div>© %EN% · <span data-i="fic"></span></div><div class="made" data-i="made"></div></div></footer>
<div class="stick" id="stick"><div><span data-i="stk1"></span><b data-i="stk2"></b></div><a href="#book" class="btn sm tap" data-i="booknow"></a></div>
<button class="fab tap" data-wa aria-label="WhatsApp"><svg viewBox="0 0 32 32"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7c-2 0-4-.5-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-1-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6 0-.9.4s-1.2 1.2-1.2 2.9 1.2 3.3 1.4 3.6 2.4 3.7 5.8 5.2c2.2.9 3 1 4.1.8.7-.1 1.9-.8 2.2-1.6s.3-1.4.2-1.6-.3-.2-.6-.4z"/></svg></button>
<div class="mod" id="mod"><div class="sheet"><h4 id="mt"></h4><div class="sub" id="ms"></div><div class="bubble" id="mb"></div><div class="note" id="mn"></div><button class="btn tap" id="mc"></button></div></div>
'''

JS = r'''
const IC={pool:'<path d="M2 18c2 0 2-1.5 4-1.5s2 1.5 4 1.5 2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 4-1.5"/><path d="M8 15V5a2 2 0 0 1 4 0M16 15V5a2 2 0 0 0-4 0M8 9h8"/>',cup:'<path d="M4 9h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M17 11h1.5a2.5 2.5 0 0 1 0 5H17M8 3v3M12 3v3"/>',leaf:'<path d="M5 19c0-8 6-14 15-14 0 9-6 15-14 15"/><path d="M5 19 14 10"/>',wifi:'<path d="M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0"/><circle cx="12" cy="19.5" r="1"/>',car:'<path d="M5 16V11l2-5h10l2 5v5M3 16h18v3H3z"/><circle cx="7.5" cy="13" r="1"/><circle cx="16.5" cy="13" r="1"/>',clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',shield:'<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',star:'<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',heart:'<path d="M12 20s-8-4.6-8-10a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.4-8 10-8 10z"/>',bike:'<circle cx="6" cy="17" r="3"/><circle cx="18" cy="17" r="3"/><path d="M6 17l4-7h5l3 7M10 10 8 6H6"/>',user:'<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',tooth:'<path d="M7 3c-2 0-4 2-4 5 0 4 2 5 2.5 9 .3 2.5 1.2 4 2.2 4s1.3-2 1.8-4 1-3 2.5-3 2 1 2.5 3 .8 4 1.8 4 1.9-1.5 2.2-4c.5-4 2.5-5 2.5-9 0-3-2-5-4-5-2.5 0-3 1-5 1S9.5 3 7 3z"/>',scissors:'<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.5 8 20 18M8.5 16 20 6"/>',home:'<path d="M3 11 12 4l9 7v9H3z"/><path d="M9 20v-6h6v6"/>',key:'<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3"/>',map:'<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',card:'<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>',wrench:'<path d="M14 6a4 4 0 0 0 5 5l-8.5 8.5a2.1 2.1 0 0 1-3-3L16 8"/>',chat:'<path d="M4 5h16v11H8l-4 4z"/>',cal:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',spark:'<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',arrow:'<path d="M5 12h14M12 5l7 7-7 7"/>'};
const svg=k=>`<svg viewBox="0 0 24 24">${IC[k]||IC.star}</svg>`;
let L=(()=>{try{const q=new URLSearchParams(location.search).get('l');if(q==='en'||q==='ar')return q;return localStorage.getItem(C.key)||'ar'}catch(e){return 'ar'}})();
const $=s=>document.querySelector(s);
function render(){
 const t=C[L];document.documentElement.lang=L;document.documentElement.dir=L==='ar'?'rtl':'ltr';document.title=t.title;
 document.querySelectorAll('[data-i]').forEach(e=>{const k=e.dataset.i;if(t[k]!=null)e.innerHTML=t[k]});
 $('#lang').textContent=L==='ar'?'English':'عربي';
 $('#bk').innerHTML=t.form.map((f,i)=>`<div class="f"><label>${f[0]}</label>${f[1]==='select'?`<select data-l="${f[0]}" id="f${i}">${f[2].map(o=>`<option>${o}</option>`).join('')}</select>`:`<input data-l="${f[0]}" id="f${i}" type="${f[1]}" ${f[2]?`placeholder="${f[2]}"`:''} ${f[1]==='text'?'':'required'}>`}</div>`).join('')+`<button class="btn tap">${t.send}</button>`;
 document.querySelectorAll('#bk input[type=date]').forEach((x,i)=>{const d=new Date();d.setDate(d.getDate()+3+i*3);x.value=d.toISOString().slice(0,10);x.min=new Date().toISOString().slice(0,10)});
 document.querySelectorAll('#bk input[type=time]').forEach(x=>x.value='19:30');
 $('#cardsGrid').innerHTML=t.cards.map(r=>`<article class="room rv-in"><div class="ph"><img loading="lazy" src="${r[4]}" alt="${r[0]}" onerror="this.remove()">${r[1]?`<span class="tag">${r[1]}</span>`:''}</div><div class="b"><h3>${r[0]}</h3><div class="meta">${r[2]}</div><div class="price"><div><b>${r[3]}</b> <span>${t.unit||''}</span></div><button class="btn sm tap" data-pick="${r[0]}">${t.choose}</button></div></div></article>`).join('');
 $('#am').innerHTML=t.am.map(a=>`<div class="a rv-in"><div class="i">${svg(a[2])}</div><b>${a[0]}</b><span>${a[1]}</span></div>`).join('');
 $('#rv').innerHTML=t.rv.map(r=>`<div class="r rv-in"><div class="stars" style="color:var(--gold)">★★★★★</div><p>“${r[0]}”</p><div class="who"><span class="av">${r[1][0]}</span><span><b style="color:var(--ink)">${r[1]}</b> · ${r[2]}</span></div></div>`).join('');
 $('#inf').innerHTML=t.info.map(r=>`<div class="row">${svg(r[2])}<div><b>${r[0]}</b><div class="lead" style="font-size:14px">${r[1]}</div></div></div>`).join('');
 $('#inf').style.cssText='display:flex;flex-direction:column;gap:14px';
 $('#faq').innerHTML=t.faq.map(f=>`<details><summary>${f[0]}</summary><p>${f[1]}</p></details>`).join('');
 document.querySelectorAll('[data-pick]').forEach(b=>b.onclick=()=>{const s=document.querySelector('#bk select[data-pick-target]')||document.querySelector('#f'+t.pickField);if(s){[...s.options].forEach(o=>{if(o.text===b.dataset.pick)s.value=o.text})}$('#book').scrollIntoView({behavior:'smooth',block:'center'})});
 $('#bk').onsubmit=e=>{e.preventDefault();const lines=[...document.querySelectorAll('#bk [data-l]')].map(x=>`${x.dataset.l}: ${x.value||'-'}`);show(t.mt,t.ms,t.msgHead+'\n'+lines.join('\n'))};
 observe();
}
function show(title,sub,bubble){const t=C[L];$('#mt').textContent=title;$('#ms').textContent=sub;$('#mb').textContent=bubble;$('#mb').style.display=bubble?'block':'none';$('#mn').textContent=t.mn;$('#mc').textContent=t.mc;$('#mod').classList.add('on')}
$('#mc').onclick=()=>$('#mod').classList.remove('on');
$('#mod').onclick=e=>{if(e.target.id==='mod')$('#mod').classList.remove('on')};
$('#lang').onclick=()=>{L=L==='ar'?'en':'ar';try{localStorage.setItem(C.key,L)}catch(e){}render()};
document.addEventListener('click',e=>{const t=C[L];if(e.target.closest('[data-wa]'))show(t.watitle,t.ms,t.wamsg);if(e.target.closest('[data-demo=map]'))show(t.mapt,t.mapb,'')});
let io;function observe(){if(!('IntersectionObserver'in window)){document.querySelectorAll('.rv-in').forEach(e=>e.classList.add('vis'));return}io=io||new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('vis');io.unobserve(x.target)}}),{threshold:.12});document.querySelectorAll('.rv-in:not(.vis)').forEach(e=>io.observe(e))}
addEventListener('scroll',()=>{const y=scrollY;$('#nav').classList.toggle('sc',y>10);$('#stick').classList.toggle('on',y>innerHeight*.9)},{passive:true});
render();
'''

CLARITY = r'''<script>(function(){var r='';try{r=(new URLSearchParams(location.search).get('r')||localStorage.getItem('tw_r')||'').replace(/[^\w-]/g,'').slice(0,24)}catch(e){}(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y)})(window,document,"clarity","script","zkmbjrep3u");try{clarity("set","page","demo_"+location.pathname.split("/")[1]);if(r)clarity("set","rep",r)}catch(e){}})();</script>
'''

COMMON = {
 'ar': dict(n2='المميزات', n3='الصور', n4='آراء العملاء', n5='الموقع', wa='تواصل واتساب', e3='الصور', e4='آراء العملاء', e5='الموقع', e6='أسئلة شائعة', h2f='عندك سؤال؟', dir='افتح الموقع على الخريطة', made='صُمّم بواسطة تمام · Tamam', choose='اختر',
   ms='هذي الرسالة توصل لواتساب المكان مباشرة:', mn='هذا نموذج للعرض من تمام. بموقعك الحقيقي، الزر يفتح واتساب حقك والرسالة مكتوبة جاهزة، وتوصلك الطلبات بدون أي تطبيق.', mc='تمام، فهمت', watitle='محادثة واتساب', mapt='الخريطة', mapb='بموقعك الحقيقي، هذا الزر يفتح موقعك على خرائط جوجل مباشرة.', sc='ممتاز · مثال لتقييمات العملاء'),
 'en': dict(n2='Why us', n3='Gallery', n4='Reviews', n5='Location', wa='Chat on WhatsApp', e3='Gallery', e4='Reviews', e5='Location', e6='FAQ', h2f='Got a question?', dir='Open on the map', made='Designed by Tamam · تمام', choose='Choose',
   ms="This message goes straight to the business's WhatsApp:", mn='This is a Tamam demo. On your real site, this button opens YOUR WhatsApp with the message already written, so requests reach you with no app needed.', mc='Got it', watitle='WhatsApp chat', mapt='Map', mapb='On your real site, this button opens your location in Google Maps.', sc='Excellent · sample customer ratings'),
}

for slug, s in SITES.items():
    css = CSS
    for k, v in s['vars'].items():
        css = re.sub(r'--%s:[^;]+;' % k, f'--{k}:{v};', css, count=1)
    css = css.replace('linear-gradient(135deg,#1d4a50,#0f2a2e)','linear-gradient(135deg,var(--deep),#000)').replace('linear-gradient(135deg,#d9c7ab,#b99a6d)','linear-gradient(135deg,var(--line),var(--gold))').replace('linear-gradient(135deg,#d9c7ab,#9fb7b3)','linear-gradient(135deg,var(--line),var(--gold2))').replace('linear-gradient(135deg,#0f2a2e,#1e4b51)','linear-gradient(135deg,var(--deep),#000)')
    cfg = {'key': slug + 'l'}
    for lang in ('ar', 'en'):
        d = dict(COMMON[lang]); d.update(s[lang]); cfg[lang] = d
    gal = ''.join(f'<div{" class=\"t\"" if i in (0, 3) else ""}><img loading="lazy" src="{U(g, 700)}" alt="" onerror="this.remove()"></div>' for i, g in enumerate(s['gal']))
    body = (BODY.replace('%LOGO%', s['logo']).replace('%SUB%', s['sub']).replace('%HERO%', U(s['hero'], 1600))
            .replace('%GAL%', gal).replace('%SCORE%', s['score']).replace('%EN%', s['en_name']))
    html = f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{s['ar']['title']}</title>
<meta name="description" content="Sample website made by Tamam. نموذج موقع من تمام.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="{s['vars'].get('deep', '#111')}">
{CLARITY}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Tajawal:wght@400;500;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{css}{s.get('css', '')}</style>
</head>
<body>{body}
<script>const C={json.dumps(cfg, ensure_ascii=False)};
{JS}</script>
</body>
</html>
'''
    os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
    open(os.path.join(ROOT, slug, 'index.html'), 'w', encoding='utf-8').write(html)
    print('wrote', slug)
