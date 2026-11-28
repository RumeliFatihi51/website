from http .server import BaseHTTPRequestHandler ,ThreadingHTTPServer 
from html import escape 
from urllib .parse import urlsplit 
import json 
import sys 
from pathlib import Path 

NAME ='Eymen Güler'
EMAIL =''
GITHUB =''
LINKEDIN =''
PROJECTS =[
dict (id ='agromax',name ='AgroMax',category ='AgriTech / Remote sensing',color ='#b8d69c',
en ='Intelligent field monitoring through satellite drones and data analysis.',
tr ='Uydu görüntüleri, drone ve veri analiziyle akıllı tarla takibi.',
status ='In development',status_tr ='Geliştirme aşamasında',
problem ='Agricultural decisions require timely, spatially detailed information about crop health and water conditions.',
problem_tr ='Tarımsal kararlar bitki sağlığı ve su durumuna ilişkin güncel, konumsal bilgi gerektirir.',
approach ='AgroMax aims to combine vegetation indices, satellite imagery and UAV observations. TerraOS is a planned module for 3D inspection, historical comparison and mission planning.',
approach_tr ='AgroMax bitki indekslerini, uydu görüntülerini ve İHA gözlemlerini birleştirmeyi hedefler. TerraOS, üç boyutlu inceleme, geçmiş karşılaştırması ve görev planlama için planlanan modüldür.',
tech ='Satellite imagery · NDVI · UAV · AI · Geospatial analytics',image =''),
dict (id ='yakamoz',name ='Yakamoz ROV',category ='Robotics / Underwater systems',color ='#8dbbc9',
en ='Exploring underwater robotics, mechanical design and remote control.',tr ='Su altı robotiği, mekanik tasarım ve uzaktan kontrol üzerine çalışmalar.',
status ='Project profile',status_tr ='Proje profili',
problem ='Underwater exploration requires adaptable mechanical and control systems.',problem_tr ='Su altı keşfi uyarlanabilir mekanik ve kontrol sistemleri gerektirir.',
approach ='The project explores remotely operated platforms, stability, modularity and practical prototyping.',approach_tr ='Proje uzaktan kumandalı platformlar, denge, modülerlik ve prototipleme üzerine odaklanır.',
tech ='Mechanical design · Electronics · Control',image =''),
dict (id ='roboserpentis',name ='RoboSerpentis',category ='Robotics / Modular systems',color ='#d1b597',
en ='A modular robotics concept exploring movement and search-and-rescue applications.',tr ='Hareket ve arama kurtarma uygulamalarına odaklanan modüler robotik konsepti.',
status ='Concept',status_tr ='Konsept',problem ='Constrained environments can limit conventional robotic mobility.',problem_tr ='Dar alanlar geleneksel robotların hareket kabiliyetini kısıtlayabilir.',
approach ='Explore modular movement mechanisms and embedded control as a research direction.',approach_tr ='Modüler hareket mekanizmaları ve gömülü kontrolü araştırma yönü olarak incelemek.',tech ='Modular design · Embedded systems',image =''),
dict (id ='binarylab',name ='BinaryLab',category ='Science / Simulation',color ='#b1a8d6',
en ='A scientific simulation concept for exploring binary star systems.',tr ='Çift yıldız sistemlerini incelemek için bilimsel simülasyon konsepti.',
status ='Concept',status_tr ='Konsept',problem ='Complex orbital dynamics can be difficult to understand intuitively.',problem_tr ='Karmaşık yörünge dinamiklerini sezgisel olarak anlamak zor olabilir.',
approach ='Explore computational models and visual representations of binary star systems.',approach_tr ='Çift yıldız sistemlerinin hesaplamalı modellerini ve görsel temsillerini incelemek.',tech ='Physics · Python · Computational modeling',image =''),
]
NOTES =[
('01','Remote sensing and crop health','Uzaktan algılama ve bitki sağlığı','Exploring','NDVI, imagery and field-level interpretation.','NDVI, görüntüler ve tarla düzeyinde yorumlama.'),
('02','Modular robotic mobility','Modüler robot hareketi','Idea','Movement mechanisms for constrained environments.','Dar ortamlar için hareket mekanizmaları.'),
('03','Visualizing orbital dynamics','Yörünge dinamiklerini görselleştirmek','Idea','Computational approaches to binary star systems.','Çift yıldız sistemlerine hesaplamalı yaklaşımlar.'),
]
ACHIEVEMENTS =[('2026','NASA Space Apps Challenge','AgroMax · Global nominee (as reported; final result not listed)','AgroMax · Küresel aday (bildirilen durum; nihai sonuç belirtilmedi)')]
GALLERY =[]
def e (s ):return escape (str (s ),quote =True )
def bi (en ,tr ):return f'<span data-en="{e (en )}" data-tr="{e (tr )}">{e (en )}</span>'
def label (en ,tr ):return f'<div class="eyebrow">{bi (en ,tr )}</div>'
def art (p ,i ):
    if p ['image']:return f'<img loading="lazy" src="{e (p ["image"])}" alt="{e (p ["name"])}">'
    shapes =[
    '<g transform="translate(300 180) rotate(-24)">'+''.join (f'<rect x="{-190 +j *39 }" y="-115" width="31" height="230" rx="3" fill="currentColor" opacity="{.18 +j *.055 }"/>'for j in range (10 ))+'</g><path d="M70 280 L530 80 M90 80 L510 280" stroke="currentColor" opacity=".3"/>',
    '<g fill="none" stroke="currentColor" stroke-width="2"><rect x="150" y="100" width="300" height="160" rx="12"/><rect x="180" y="125" width="240" height="110"/><circle cx="300" cy="180" r="47"/><circle cx="300" cy="180" r="25"/><circle cx="150" cy="180" r="32"/><circle cx="450" cy="180" r="32"/><path d="M150 100L220 55H480V215L450 260 M450 100L480 55 M220 55V100" opacity=".6"/></g>',
    '<g fill="none" stroke="currentColor" stroke-width="2">'+''.join (f'<rect x="{65 +j *65 }" y="{130 +int (45 *__import__ ("math").sin (j *.8 ))}" width="58" height="75" rx="8"/><circle cx="{94 +j *65 }" cy="{167 +int (45 *__import__ ("math").sin (j *.8 ))}" r="12"/>'for j in range (7 ))+'</g>',
    '<g fill="none" stroke="currentColor"><ellipse cx="300" cy="180" rx="225" ry="90" transform="rotate(-20 300 180)"/><ellipse cx="300" cy="180" rx="125" ry="55" transform="rotate(-20 300 180)" stroke-dasharray="5 5"/><circle cx="185" cy="220" r="28" fill="currentColor"/><circle cx="490" cy="112" r="13" fill="currentColor"/><circle cx="300" cy="180" r="4"/></g>'
    ]
    return f'<svg viewBox="0 0 600 360" role="img" aria-label="Concept illustration" style="color:{e (p ["color"])}"><defs><pattern id="grid{i }" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="currentColor" opacity=".1"/></pattern></defs><rect width="600" height="360" fill="#161c1b"/><rect width="600" height="360" fill="url(#grid{i })"/>{shapes [i %4 ]}<text x="22" y="334" fill="currentColor" font-size="10" font-family="monospace">CONCEPT STUDY / {i +1 :02}</text></svg>'
CSS ='''
*{
  box-sizing:border-box
}
 :root{
  --bg:#111312;
  --fg:#efeee8;
  --muted:#a4aaa3;
  --line:#343a34;
  --accent:#c7ff70;
  --panel:#191d19
}
 html[data-theme=light]{
  --bg:#f3f2eb;
  --fg:#20241f;
  --muted:#535c50;
  --line:#d2d6ca;
  --accent:#365e16;
  --panel:#e8e9df
}
 html{
  scroll-behavior:smooth
}
 body{
  margin:0;
  background:var(--bg);
  color:var(--fg);
  font:16px/1.65 system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif
}
 a{
  color:inherit;
  text-decoration:none
}
 button,input{
  font:inherit
}
 button{
  cursor:pointer;
  color:inherit;
  background:none;
  border:1px solid var(--line);
  padding:9px 13px
}
 button:hover,a:hover{
  color:var(--accent)
}
 a:focus-visible,button:focus-visible,input:focus-visible{
  outline:2px solid var(--accent);
  outline-offset:4px
}
 .wrap{
  width:min(1320px,90%);
  margin:auto
}
 header{
  position:sticky;
  top:0;
  z-index:10;
  background:var(--bg);
  border-bottom:1px solid var(--line)
}
 .nav{
  min-height:76px;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:24px
}
.brand{
  font-weight:800;
  letter-spacing:-.06em;
  font-size:24px
}
.brand small{
  color:var(--accent)
}
 nav{
  display:flex;
  gap:24px;
  font-size:13px
}
.controls{
  display:flex;
  gap:6px
}
.menu{
  display:none
}
.eyebrow,.meta,.index{
  font:11px/1.6 ui-monospace,monospace;
  letter-spacing:.12em;
  text-transform:uppercase;
  color:var(--muted)
}
 .eyebrow:before{
  content:'— ';
  color:var(--accent)
}
 .hero{
  padding:100px 0 64px;
  min-height:72vh;
  display:flex;
  flex-direction:column;
  justify-content:center
}
 h1,h2,h3,p{
  margin:0
}
 h1{
  font-size:clamp(64px,11vw,160px);
  font-weight:650;
  letter-spacing:-.085em;
  line-height:.87;
  margin:32px 0
}
 h1 span{
  display:block
}
 .outline{
  color:var(--muted)
}
 .hero-bottom{
  display:grid;
  grid-template-columns:1fr 1fr;
  gap:36px;
  align-items:end;
  margin-top:35px
}
.lead{
  font-size:clamp(20px,3vw,36px);
  line-height:1.3;
  letter-spacing:-.035em;
  max-width:680px
}
.links{
  display:flex;
  gap:22px;
  flex-wrap:wrap;
  justify-content:flex-end
}
.link{
  border-bottom:1px solid var(--accent);
  padding-bottom:6px;
  font-size:14px
}
.strip{
  display:flex;
  justify-content:space-between;
  gap:20px;
  border-block:1px solid var(--line);
  padding:16px 0
}
.dot{
  display:inline-block;
  width:8px;
  height:8px;
  background:var(--accent);
  border-radius:50%;
  margin-right:9px
}
 section{
  padding:86px 0;
  border-bottom:1px solid var(--line);
  scroll-margin-top:80px
}
.section-head{
  display:flex;
  justify-content:space-between;
  align-items:end;
  gap:20px;
  margin-bottom:36px
}
 h2{
  font-size:clamp(38px,6vw,80px);
  letter-spacing:-.065em;
  line-height:1.02;
  font-weight:600
}
 h3{
  font-size:clamp(23px,3vw,38px);
  letter-spacing:-.045em;
  line-height:1.1
}
 .projects{
  display:grid;
  grid-template-columns:1fr 1fr;
  gap:42px 28px
}
.project:first-child{
  grid-column:1/-1;
  display:grid;
  grid-template-columns:1.5fr 1fr;
  gap:36px;
  align-items:center
}
.visual{
  overflow:hidden;
  background:var(--panel);
  aspect-ratio:5/3
}
.visual svg,.visual img{
  display:block;
  width:100%;
  height:100%;
  object-fit:cover;
  transition:transform .5s
}
.project:hover .visual svg,.project:hover .visual img{
  transform:scale(1.035)
}
 .project-info{
  padding:18px 0
}
.project-info h3{
  margin:10px 0
}
.project-info p{
  color:var(--muted);
  max-width:480px
}
.project-info .link{
  display:inline-block;
  margin-top:18px
}
.split{
  display:grid;
  grid-template-columns:1fr 1.1fr;
  gap:60px
}
.copy p{
  margin-bottom:20px;
  font-size:19px;
  color:var(--muted)
}
 .rows{
  border-top:1px solid var(--line)
}
 .item{
  display:grid;
  grid-template-columns:65px 1fr auto;
  gap:20px;
  padding:23px 0;
  border-bottom:1px solid var(--line);
  align-items:start
}
.item p{
  color:var(--muted);
  font-size:14px
}
.item strong{
  font-size:20px;
  font-weight:550
}
.skills{
  display:grid;
  grid-template-columns:repeat(3,1fr);
  gap:30px;
  margin-top:30px
}
.skills div{
  border-top:1px solid var(--line);
  padding-top:20px
}
.skills p{
  color:var(--muted);
  margin-top:12px
}
.search{
  background:var(--panel);
  color:var(--fg);
  border:1px solid var(--line);
  padding:12px;
  width:min(100%,300px)
}
 .contact h2{
  max-width:900px;
  margin:20px 0 35px
}
.contact .links{
  justify-content:flex-start
}
 footer{
  padding:32px 0;
  color:var(--muted);
  display:flex;
  justify-content:space-between;
  gap:20px;
  font-size:12px
}
.detail{
  padding:70px 0
}
.detail h1{
  font-size:clamp(55px,10vw,130px)
}
 .detail .visual{
  max-height:650px;
  margin:40px 0
}
.detail .lead{
  max-width:900px
}
.gallery{
  display:grid;
  grid-template-columns:repeat(3,1fr);
  gap:16px
}
.gallery img{
  width:100%;
  aspect-ratio:4/3;
  object-fit:cover
}
.empty{
  color:var(--muted);
  padding:28px 0
}
.js .reveal{
  opacity:0;
  transform:translateY(12px);
  transition:opacity .55s,transform .55s
}
.js .reveal.visible{
  opacity:1;
  transform:none
}
 [hidden]{
  display:none!important
}
 @media(max-width:800px){
  nav{
  display:none;
  position:absolute;
  top:76px;
  left:0;
  right:0;
  padding:24px 5%;
  background:var(--bg);
  flex-direction:column;
  border-bottom:1px solid var(--line)
}
nav.open{
  display:flex
}
.menu{
  display:block
}
.hero{
  padding:70px 0 40px;
  min-height:60vh
}
.hero-bottom,.split,.projects,.project:first-child{
  grid-template-columns:1fr;
  gap:24px
}
.links{
  justify-content:flex-start
}
.section-head{
  align-items:start;
  flex-direction:column
}
.skills,.gallery{
  grid-template-columns:1fr
}
.item{
  grid-template-columns:35px 1fr
}
.item> :last-child{
  grid-column:2
}
.strip{
  flex-wrap:wrap
}
section{
  padding:55px 0
}
.nav{
  gap:8px
}
.brand{
  font-size:20px
}
.controls button{
  padding:7px
}
.hero h1{
  font-size:clamp(54px,13vw,100px)
}

}
 @media(prefers-reduced-motion:reduce){
  *,*:before,*:after{
  scroll-behavior:auto!important;
  transition:none!important
}
.js .reveal{
  opacity:1;
  transform:none
}

}

'''
JS ='''
let lang=localStorage.getItem('portfolio-lang')||'en';
function language(){document.documentElement.lang=lang;document.querySelectorAll('[data-en]').forEach(x=>x.textContent=x.dataset[lang]);document.querySelector('#language').textContent=lang==='en'?'TR':'EN';let q=document.querySelector('#search');if(q)q.placeholder=lang==='en'?'Search projects…':'Proje ara…'}
function theme(t){document.documentElement.dataset.theme=t;localStorage.setItem('portfolio-theme',t);document.querySelector('#theme').textContent=t==='dark'?'☀':'☾'}
language();theme(localStorage.getItem('portfolio-theme')||'dark');
document.querySelector('#language').onclick=()=>{lang=lang==='en'?'tr':'en';localStorage.setItem('portfolio-lang',lang);language()};
document.querySelector('#theme').onclick=()=>theme(document.documentElement.dataset.theme==='dark'?'light':'dark');
let menu=document.querySelector('#menu'), nav=document.querySelector('nav');menu.onclick=()=>{let open=nav.classList.toggle('open');menu.setAttribute('aria-expanded',open)};nav.querySelectorAll('a').forEach(a=>a.onclick=()=>{nav.classList.remove('open');menu.setAttribute('aria-expanded','false')});
let q=document.querySelector('#search');if(q)q.oninput=()=>{let n=0;document.querySelectorAll('.project').forEach(x=>{x.hidden=!x.dataset.search.toLowerCase().includes(q.value.trim().toLowerCase());if(!x.hidden)n++});document.querySelector('#no-results').hidden=n!==0};
if('IntersectionObserver' in window){document.documentElement.classList.add('js');let observer=new IntersectionObserver(entries=>entries.forEach(x=>{if(x.isIntersecting){x.target.classList.add('visible');observer.unobserve(x.target)}}),{threshold:.08});document.querySelectorAll('.reveal').forEach(x=>observer.observe(x))}
'''
def shell (title ,body ,description ='Engineering, robotics, software and scientific exploration.'):
    nav =''.join (f'<a href="/#'+id +'">'+bi (en ,tr )+'</a>'for id ,en ,tr in [('projects','Projects','Projeler'),('about','About','Hakkımda'),('lab','Lab','Laboratuvar'),('achievements','Experience','Deneyim'),('contact','Contact','İletişim')])
    return f'''<!doctype html><html lang="en" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{e (description )}"><meta property="og:title" content="{e (title )}"><meta property="og:description" content="{e (description )}"><meta property="og:type" content="website"><title>{e (title )}</title><style>{CSS }</style></head><body><header><div class="wrap nav"><a class="brand" href="/">{e (NAME )}<small>.</small></a><nav aria-label="Main navigation">{nav }</nav><div class="controls"><button id="language" aria-label="Change language">TR</button><button id="theme" aria-label="Toggle theme">☀</button><button class="menu" id="menu" aria-label="Menu" aria-expanded="false">☰</button></div></div></header><main class="wrap">{body }</main><footer class="wrap"><span>© {e (NAME )} · 2026</span><a href="#">{bi ('Back to top ↑','Başa dön ↑')}</a></footer><script>{JS }</script></body></html>'''
def home ():
    cards =''
    for i ,p in enumerate (PROJECTS ):
        url ='/projects/'+p ['id']
        cards +=f'''<article class="project reveal" data-search="{e (' '.join ([p ['name'],p ['category'],p ['en'],p ['tr']]))}"><a class="visual" style="display:block" href="{url }" aria-label="{e (p ['name'])}">{art (p ,i )}</a><div class="project-info"><div class="meta">0{i +1 } / {e (p ['category'])} · {bi (p ['status'],p ['status_tr'])}</div><h3><a href="{url }">{e (p ['name'])}</a></h3><p>{bi (p ['en'],p ['tr'])}</p><a class="link" href="{url }">{bi ('View project ↗','Projeyi incele ↗')}</a></div></article>'''
    notes =''.join (f'<div class="item"><span class="index">{n }</span><div><strong>{bi (en ,tr )}</strong><p>{bi (desc ,dt )}</p></div><span class="meta">{e (status )}</span></div>'for n ,en ,tr ,status ,desc ,dt in NOTES )
    achievements =''.join (f'<div class="item"><span class="index">{e (year )}</span><div><strong>{e (event )}</strong><p>{bi (en ,tr )}</p></div></div>'for year ,event ,en ,tr in ACHIEVEMENTS )
    contacts =''.join (f'<a class="link" href="{e (url )}">{name } ↗</a>'for name ,url in [('Email','mailto:'+EMAIL if EMAIL else ''),('GitHub',GITHUB ),('LinkedIn',LINKEDIN )]if url )
    gallery =''.join (f'<figure><img loading="lazy" src="{e (url )}" alt="{e (name )}"><figcaption>{e (name )}</figcaption></figure>'for name ,url in GALLERY )
    return shell (NAME +' — Engineering & Exploration',f'''
<div class="hero">{label ('Independent builder / Student / Türkiye','Bağımsız geliştirici / Öğrenci / Türkiye')}<h1>{bi ('Ideas into','Fikirden')}<span class="outline">{bi ('systems.','sisteme.')}</span></h1><div class="hero-bottom"><p class="lead">{bi ('Exploring robotics, software and science through engineering and experimentation.','Robotik, yazılım ve bilimi mühendislik ve deneyler yoluyla keşfediyorum.')}</p><div class="links"><a class="link" href="#projects">{bi ('Explore my work ↘','Çalışmalarım ↘')}</a><a class="link" href="#about">{bi ('About me ↗','Hakkımda ↗')}</a></div></div></div>
<div class="strip meta"><span><i class="dot"></i>{bi ('Currently building / AgroMax','Güncel çalışma / AgroMax')}</span><span>Robotics · Software · Science</span><span>Portfolio / 2026</span></div>
<section id="projects"><div class="section-head"><div>{label ('01 / Selected work','01 / Seçili çalışmalar')}<h2>{bi ('Projects.','Projeler.')}</h2></div><input class="search" id="search" type="search" aria-label="Search projects"></div><div class="projects">{cards }</div><p id="no-results" hidden>{bi ('No matching projects.','Eşleşen proje yok.')}</p></section>
<section id="about" class="split reveal"><div>{label ('02 / About','02 / Hakkımda')}<h2>{bi ('Curiosity comes first.','Önce merak.')}</h2></div><div class="copy"><p>{bi ('I am a student interested in engineering, technology and turning ideas into real systems. My interests span robotics, software, scientific exploration and entrepreneurship.','Mühendislik, teknoloji ve fikirleri gerçek sistemlere dönüştürmekle ilgilenen bir öğrenciyim. Robotik, yazılım, bilimsel keşif ve girişimcilik ilgi alanlarım arasında.')}</p><p>{bi ('I enjoy learning by designing, testing and rebuilding. I want to connect different disciplines and work on technologies that address real problems.','Tasarlayarak, test ederek ve yeniden geliştirerek öğrenmeyi seviyorum. Farklı disiplinleri bir araya getirerek gerçek sorunlara çözüm üreten teknolojiler üzerinde çalışmak istiyorum.')}</p></div></section>
<section id="skills" class="reveal">{label ('03 / Technical interests','03 / Teknik ilgi alanları')}<h2>{bi ('Tools & disciplines.','Araçlar ve disiplinler.')}</h2><div class="skills"><div><h3>Software</h3><p>Python · Data analysis · Simulation</p></div><div><h3>Engineering</h3><p>Robotics · CAD · UAV · Electronics</p></div><div><h3>Research</h3><p>Remote sensing · Physics · Astronomy</p></div></div></section>
<section id="lab" class="reveal"><div class="section-head"><div>{label ('04 / Research & ideas','04 / Araştırma ve fikirler')}<h2>Lab notes.</h2></div><span class="meta">{bi ('Exploration / not published research','Keşif / yayımlanmış araştırma değil')}</span></div><div class="rows">{notes }</div></section>
<section id="achievements" class="reveal">{label ('05 / Experience & competitions','05 / Deneyim ve yarışmalar')}<h2>{bi ('The journey.','Yolculuk.')}</h2><div class="rows" style="margin-top:32px">{achievements }</div></section>
<section id="focus" class="split reveal"><div>{label ('06 / Current focus','06 / Güncel odak')}<h2>{bi ('In progress.','Geliştirme sürecinde.')}</h2></div><div class="copy"><p>{bi ('AgroMax: exploring how satellite data and UAV observations can support field monitoring and agricultural decision-making.','AgroMax: uydu verileri ve İHA gözlemlerinin tarla takibini ve tarımsal kararları nasıl destekleyebileceğini araştırıyorum.')}</p><p>{bi ('Next direction: TerraOS, automated inspection missions and field visualization.','Sonraki hedef: TerraOS, otomatik inceleme görevleri ve tarla görselleştirme.')}</p></div></section>
{f'<section id="gallery">{label ("07 / Archive","07 / Arşiv")}<h2>Gallery.</h2><div class="gallery">{gallery }</div></section>'if gallery else ''}
<section id="contact" class="contact reveal">{label ('07 / Contact','07 / İletişim')}<h2>{bi ('Have an interesting idea? Let’s talk.','İlginç bir fikrin mi var? Konuşalım.')}</h2><p class="lead">{bi ('Open to meaningful projects, research and collaboration.','Anlamlı projelere, araştırmalara ve iş birliklerine açığım.')}</p><div class="links" style="margin-top:28px">{contacts or bi ('Public contact links will be added here.','Herkese açık iletişim bağlantıları buraya eklenecek.')}</div></section>''')
def detail (p ,i ):
    return shell (p ['name']+' — '+NAME ,f'''<article class="detail"><a class="link" href="/#projects">{bi ('← All projects','← Tüm projeler')}</a><div style="margin-top:45px">{label (p ['category'],p ['category'])}<h1>{e (p ['name'])}</h1><p class="lead">{bi (p ['en'],p ['tr'])}</p><div class="meta" style="margin-top:20px">{bi (p ['status'],p ['status_tr'])}</div></div><div class="visual">{art (p ,i )}</div><section class="split"><h2>{bi ('The problem.','Problem.')}</h2><div class="copy"><p>{bi (p ['problem'],p ['problem_tr'])}</p></div></section><section class="split"><h2>{bi ('The approach.','Yaklaşım.')}</h2><div class="copy"><p>{bi (p ['approach'],p ['approach_tr'])}</p></div></section><section class="split"><h2>{bi ('Technical focus.','Teknik odak.')}</h2><p class="lead">{e (p ['tech'])}</p></section><section><h2>{bi ('Next steps.','Sonraki adımlar.')}</h2><p style="margin-top:18px;color:var(--muted)">{bi ('Development logs, real prototype images and verified results can be added as work progresses.','Çalışmalar ilerledikçe geliştirme kayıtları, gerçek prototip görselleri ve doğrulanmış sonuçlar eklenebilir.')}</p></section></article>''',p ['en'])
def pages ():
    return {'/':home (),**{'/projects/'+p ['id']:detail (p ,i )for i ,p in enumerate (PROJECTS )}}
def export (base_url =''):
    root =Path (__file__).resolve ().parent /'portfolio_export';root .mkdir (exist_ok =True )
    base_prefix =base_url .rstrip ('/')
    for route ,html in pages ().items ():
        if base_prefix :
            html =html .replace ('href="/',f'href="{base_prefix}/')
        target =root /route .lstrip ('/')/'index.html';target .parent .mkdir (parents =True ,exist_ok =True );target .write_text (html ,encoding ='utf-8')
    if base_prefix :
        not_found =shell ('Not found',f'<section><h2>404</h2><a href="{base_prefix}/">Return home</a></section>')
        (root /'404.html').write_text (not_found ,encoding ='utf-8')
    print ('Exported:',root .resolve ())
class Handler (BaseHTTPRequestHandler ):
    def do_GET (self ):
        path =urlsplit (self .path ).path .rstrip ('/')or '/';page =pages ().get (path )
        status =200 if page else 404 
        if page is None :page =shell ('Not found','<section><h2>404</h2><a href="/">Return home</a></section>')
        data =page .encode ('utf-8');self .send_response (status );self .send_header ('Content-Type','text/html; charset=utf-8');self .send_header ('Content-Length',str (len (data )));self .send_header ('X-Content-Type-Options','nosniff');self .end_headers ();self .wfile .write (data )

RESEARCH =[
{
"project":"agromax",
"slug":"ndvi",
"title":"NDVI",
"title_tr":"NDVI",
"subject":"red and near-infrared reflectance",
"subject_tr":"kırmızı ve yakın kızılötesi yansıma",
"method":"Compare vegetation signals against a field-specific baseline.",
"method_tr":"Bitki sinyallerini tarlaya özgü bir referansla karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from red and near-infrared reflectance.",
"description_tr":"Şu konudan ne öğrenilebilir: kırmızı ve yakın kızılötesi yansıma.",
"check":"Compare vegetation signals against a field-specific baseline.",
"check_tr":"Bitki sinyallerini tarlaya özgü bir referansla karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of red and near-infrared reflectance.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: kırmızı ve yakın kızılötesi yansıma.",
"check":"Compare vegetation signals against a field-specific baseline.",
"check_tr":"Bitki sinyallerini tarlaya özgü bir referansla karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for red and near-infrared reflectance.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: kırmızı ve yakın kızılötesi yansıma.",
"check":"Compare vegetation signals against a field-specific baseline.",
"check_tr":"Bitki sinyallerini tarlaya özgü bir referansla karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for red and near-infrared reflectance.",
"description_tr":"Kontrollü bir yöntem tanımlayın: kırmızı ve yakın kızılötesi yansıma.",
"check":"Compare vegetation signals against a field-specific baseline.",
"check_tr":"Bitki sinyallerini tarlaya özgü bir referansla karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for red and near-infrared reflectance.",
"description_tr":"Bağımsız kontroller kullanın: kırmızı ve yakın kızılötesi yansıma.",
"check":"Compare vegetation signals against a field-specific baseline.",
"check_tr":"Bitki sinyallerini tarlaya özgü bir referansla karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting red and near-infrared reflectance.",
"description_tr":"Etkileyen varsayımları kaydedin: kırmızı ve yakın kızılötesi yansıma.",
"check":"Compare vegetation signals against a field-specific baseline.",
"check_tr":"Bitki sinyallerini tarlaya özgü bir referansla karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for red and near-infrared reflectance.",
"description_tr":"Özgün gözlemleri saklayın: kırmızı ve yakın kızılötesi yansıma.",
"check":"Compare vegetation signals against a field-specific baseline.",
"check_tr":"Bitki sinyallerini tarlaya özgü bir referansla karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying red and near-infrared reflectance.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: kırmızı ve yakın kızılötesi yansıma.",
"check":"Compare vegetation signals against a field-specific baseline.",
"check_tr":"Bitki sinyallerini tarlaya özgü bir referansla karşılaştır.",
"completed":False 
}
]
},
{
"project":"agromax",
"slug":"ndre",
"title":"Red-edge index",
"title_tr":"Kırmızı kenar indeksi",
"subject":"red-edge reflectance",
"subject_tr":"kırmızı kenar yansıması",
"method":"Explore canopy variation without assuming a single universal threshold.",
"method_tr":"Tek bir evrensel eşik varsaymadan bitki örtüsü değişimini incele.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from red-edge reflectance.",
"description_tr":"Şu konudan ne öğrenilebilir: kırmızı kenar yansıması.",
"check":"Explore canopy variation without assuming a single universal threshold.",
"check_tr":"Tek bir evrensel eşik varsaymadan bitki örtüsü değişimini incele.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of red-edge reflectance.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: kırmızı kenar yansıması.",
"check":"Explore canopy variation without assuming a single universal threshold.",
"check_tr":"Tek bir evrensel eşik varsaymadan bitki örtüsü değişimini incele.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for red-edge reflectance.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: kırmızı kenar yansıması.",
"check":"Explore canopy variation without assuming a single universal threshold.",
"check_tr":"Tek bir evrensel eşik varsaymadan bitki örtüsü değişimini incele.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for red-edge reflectance.",
"description_tr":"Kontrollü bir yöntem tanımlayın: kırmızı kenar yansıması.",
"check":"Explore canopy variation without assuming a single universal threshold.",
"check_tr":"Tek bir evrensel eşik varsaymadan bitki örtüsü değişimini incele.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for red-edge reflectance.",
"description_tr":"Bağımsız kontroller kullanın: kırmızı kenar yansıması.",
"check":"Explore canopy variation without assuming a single universal threshold.",
"check_tr":"Tek bir evrensel eşik varsaymadan bitki örtüsü değişimini incele.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting red-edge reflectance.",
"description_tr":"Etkileyen varsayımları kaydedin: kırmızı kenar yansıması.",
"check":"Explore canopy variation without assuming a single universal threshold.",
"check_tr":"Tek bir evrensel eşik varsaymadan bitki örtüsü değişimini incele.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for red-edge reflectance.",
"description_tr":"Özgün gözlemleri saklayın: kırmızı kenar yansıması.",
"check":"Explore canopy variation without assuming a single universal threshold.",
"check_tr":"Tek bir evrensel eşik varsaymadan bitki örtüsü değişimini incele.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying red-edge reflectance.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: kırmızı kenar yansıması.",
"check":"Explore canopy variation without assuming a single universal threshold.",
"check_tr":"Tek bir evrensel eşik varsaymadan bitki örtüsü değişimini incele.",
"completed":False 
}
]
},
{
"project":"agromax",
"slug":"water",
"title":"Water monitoring",
"title_tr":"Su takibi",
"subject":"water-sensitive spectral observations",
"subject_tr":"suya duyarlı spektral gözlemler",
"method":"Compare moisture-sensitive signals with weather and field observations.",
"method_tr":"Neme duyarlı sinyalleri hava ve saha gözlemleriyle karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from water-sensitive spectral observations.",
"description_tr":"Şu konudan ne öğrenilebilir: suya duyarlı spektral gözlemler.",
"check":"Compare moisture-sensitive signals with weather and field observations.",
"check_tr":"Neme duyarlı sinyalleri hava ve saha gözlemleriyle karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of water-sensitive spectral observations.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: suya duyarlı spektral gözlemler.",
"check":"Compare moisture-sensitive signals with weather and field observations.",
"check_tr":"Neme duyarlı sinyalleri hava ve saha gözlemleriyle karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for water-sensitive spectral observations.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: suya duyarlı spektral gözlemler.",
"check":"Compare moisture-sensitive signals with weather and field observations.",
"check_tr":"Neme duyarlı sinyalleri hava ve saha gözlemleriyle karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for water-sensitive spectral observations.",
"description_tr":"Kontrollü bir yöntem tanımlayın: suya duyarlı spektral gözlemler.",
"check":"Compare moisture-sensitive signals with weather and field observations.",
"check_tr":"Neme duyarlı sinyalleri hava ve saha gözlemleriyle karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for water-sensitive spectral observations.",
"description_tr":"Bağımsız kontroller kullanın: suya duyarlı spektral gözlemler.",
"check":"Compare moisture-sensitive signals with weather and field observations.",
"check_tr":"Neme duyarlı sinyalleri hava ve saha gözlemleriyle karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting water-sensitive spectral observations.",
"description_tr":"Etkileyen varsayımları kaydedin: suya duyarlı spektral gözlemler.",
"check":"Compare moisture-sensitive signals with weather and field observations.",
"check_tr":"Neme duyarlı sinyalleri hava ve saha gözlemleriyle karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for water-sensitive spectral observations.",
"description_tr":"Özgün gözlemleri saklayın: suya duyarlı spektral gözlemler.",
"check":"Compare moisture-sensitive signals with weather and field observations.",
"check_tr":"Neme duyarlı sinyalleri hava ve saha gözlemleriyle karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying water-sensitive spectral observations.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: suya duyarlı spektral gözlemler.",
"check":"Compare moisture-sensitive signals with weather and field observations.",
"check_tr":"Neme duyarlı sinyalleri hava ve saha gözlemleriyle karşılaştır.",
"completed":False 
}
]
},
{
"project":"agromax",
"slug":"clouds",
"title":"Cloud masking",
"title_tr":"Bulut maskeleme",
"subject":"cloud and shadow contamination",
"subject_tr":"bulut ve gölge etkisi",
"method":"Exclude invalid pixels before computing field statistics.",
"method_tr":"Tarla istatistiklerini hesaplamadan geçersiz pikselleri çıkar.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from cloud and shadow contamination.",
"description_tr":"Şu konudan ne öğrenilebilir: bulut ve gölge etkisi.",
"check":"Exclude invalid pixels before computing field statistics.",
"check_tr":"Tarla istatistiklerini hesaplamadan geçersiz pikselleri çıkar.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of cloud and shadow contamination.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: bulut ve gölge etkisi.",
"check":"Exclude invalid pixels before computing field statistics.",
"check_tr":"Tarla istatistiklerini hesaplamadan geçersiz pikselleri çıkar.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for cloud and shadow contamination.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: bulut ve gölge etkisi.",
"check":"Exclude invalid pixels before computing field statistics.",
"check_tr":"Tarla istatistiklerini hesaplamadan geçersiz pikselleri çıkar.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for cloud and shadow contamination.",
"description_tr":"Kontrollü bir yöntem tanımlayın: bulut ve gölge etkisi.",
"check":"Exclude invalid pixels before computing field statistics.",
"check_tr":"Tarla istatistiklerini hesaplamadan geçersiz pikselleri çıkar.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for cloud and shadow contamination.",
"description_tr":"Bağımsız kontroller kullanın: bulut ve gölge etkisi.",
"check":"Exclude invalid pixels before computing field statistics.",
"check_tr":"Tarla istatistiklerini hesaplamadan geçersiz pikselleri çıkar.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting cloud and shadow contamination.",
"description_tr":"Etkileyen varsayımları kaydedin: bulut ve gölge etkisi.",
"check":"Exclude invalid pixels before computing field statistics.",
"check_tr":"Tarla istatistiklerini hesaplamadan geçersiz pikselleri çıkar.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for cloud and shadow contamination.",
"description_tr":"Özgün gözlemleri saklayın: bulut ve gölge etkisi.",
"check":"Exclude invalid pixels before computing field statistics.",
"check_tr":"Tarla istatistiklerini hesaplamadan geçersiz pikselleri çıkar.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying cloud and shadow contamination.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: bulut ve gölge etkisi.",
"check":"Exclude invalid pixels before computing field statistics.",
"check_tr":"Tarla istatistiklerini hesaplamadan geçersiz pikselleri çıkar.",
"completed":False 
}
]
},
{
"project":"agromax",
"slug":"timeseries",
"title":"Time series",
"title_tr":"Zaman serisi",
"subject":"repeated field observations",
"subject_tr":"tekrarlanan tarla gözlemleri",
"method":"Compare observations at consistent growth stages.",
"method_tr":"Gözlemleri benzer büyüme evrelerinde karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from repeated field observations.",
"description_tr":"Şu konudan ne öğrenilebilir: tekrarlanan tarla gözlemleri.",
"check":"Compare observations at consistent growth stages.",
"check_tr":"Gözlemleri benzer büyüme evrelerinde karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of repeated field observations.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: tekrarlanan tarla gözlemleri.",
"check":"Compare observations at consistent growth stages.",
"check_tr":"Gözlemleri benzer büyüme evrelerinde karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for repeated field observations.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: tekrarlanan tarla gözlemleri.",
"check":"Compare observations at consistent growth stages.",
"check_tr":"Gözlemleri benzer büyüme evrelerinde karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for repeated field observations.",
"description_tr":"Kontrollü bir yöntem tanımlayın: tekrarlanan tarla gözlemleri.",
"check":"Compare observations at consistent growth stages.",
"check_tr":"Gözlemleri benzer büyüme evrelerinde karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for repeated field observations.",
"description_tr":"Bağımsız kontroller kullanın: tekrarlanan tarla gözlemleri.",
"check":"Compare observations at consistent growth stages.",
"check_tr":"Gözlemleri benzer büyüme evrelerinde karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting repeated field observations.",
"description_tr":"Etkileyen varsayımları kaydedin: tekrarlanan tarla gözlemleri.",
"check":"Compare observations at consistent growth stages.",
"check_tr":"Gözlemleri benzer büyüme evrelerinde karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for repeated field observations.",
"description_tr":"Özgün gözlemleri saklayın: tekrarlanan tarla gözlemleri.",
"check":"Compare observations at consistent growth stages.",
"check_tr":"Gözlemleri benzer büyüme evrelerinde karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying repeated field observations.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: tekrarlanan tarla gözlemleri.",
"check":"Compare observations at consistent growth stages.",
"check_tr":"Gözlemleri benzer büyüme evrelerinde karşılaştır.",
"completed":False 
}
]
},
{
"project":"agromax",
"slug":"missions",
"title":"Inspection missions",
"title_tr":"İnceleme görevleri",
"subject":"georeferenced observation points",
"subject_tr":"coğrafi referanslı gözlem noktaları",
"method":"Validate waypoint geometry in simulation before field use.",
"method_tr":"Saha kullanımından önce görev noktalarını simülasyonda doğrula.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from georeferenced observation points.",
"description_tr":"Şu konudan ne öğrenilebilir: coğrafi referanslı gözlem noktaları.",
"check":"Validate waypoint geometry in simulation before field use.",
"check_tr":"Saha kullanımından önce görev noktalarını simülasyonda doğrula.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of georeferenced observation points.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: coğrafi referanslı gözlem noktaları.",
"check":"Validate waypoint geometry in simulation before field use.",
"check_tr":"Saha kullanımından önce görev noktalarını simülasyonda doğrula.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for georeferenced observation points.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: coğrafi referanslı gözlem noktaları.",
"check":"Validate waypoint geometry in simulation before field use.",
"check_tr":"Saha kullanımından önce görev noktalarını simülasyonda doğrula.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for georeferenced observation points.",
"description_tr":"Kontrollü bir yöntem tanımlayın: coğrafi referanslı gözlem noktaları.",
"check":"Validate waypoint geometry in simulation before field use.",
"check_tr":"Saha kullanımından önce görev noktalarını simülasyonda doğrula.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for georeferenced observation points.",
"description_tr":"Bağımsız kontroller kullanın: coğrafi referanslı gözlem noktaları.",
"check":"Validate waypoint geometry in simulation before field use.",
"check_tr":"Saha kullanımından önce görev noktalarını simülasyonda doğrula.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting georeferenced observation points.",
"description_tr":"Etkileyen varsayımları kaydedin: coğrafi referanslı gözlem noktaları.",
"check":"Validate waypoint geometry in simulation before field use.",
"check_tr":"Saha kullanımından önce görev noktalarını simülasyonda doğrula.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for georeferenced observation points.",
"description_tr":"Özgün gözlemleri saklayın: coğrafi referanslı gözlem noktaları.",
"check":"Validate waypoint geometry in simulation before field use.",
"check_tr":"Saha kullanımından önce görev noktalarını simülasyonda doğrula.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying georeferenced observation points.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: coğrafi referanslı gözlem noktaları.",
"check":"Validate waypoint geometry in simulation before field use.",
"check_tr":"Saha kullanımından önce görev noktalarını simülasyonda doğrula.",
"completed":False 
}
]
},
{
"project":"agromax",
"slug":"sampling",
"title":"Field sampling",
"title_tr":"Tarla örneklemesi",
"subject":"ground reference samples",
"subject_tr":"yer referans örnekleri",
"method":"Use independent field observations to check remote measurements.",
"method_tr":"Uzaktan ölçümleri bağımsız saha gözlemleriyle kontrol et.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from ground reference samples.",
"description_tr":"Şu konudan ne öğrenilebilir: yer referans örnekleri.",
"check":"Use independent field observations to check remote measurements.",
"check_tr":"Uzaktan ölçümleri bağımsız saha gözlemleriyle kontrol et.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of ground reference samples.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: yer referans örnekleri.",
"check":"Use independent field observations to check remote measurements.",
"check_tr":"Uzaktan ölçümleri bağımsız saha gözlemleriyle kontrol et.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for ground reference samples.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: yer referans örnekleri.",
"check":"Use independent field observations to check remote measurements.",
"check_tr":"Uzaktan ölçümleri bağımsız saha gözlemleriyle kontrol et.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for ground reference samples.",
"description_tr":"Kontrollü bir yöntem tanımlayın: yer referans örnekleri.",
"check":"Use independent field observations to check remote measurements.",
"check_tr":"Uzaktan ölçümleri bağımsız saha gözlemleriyle kontrol et.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for ground reference samples.",
"description_tr":"Bağımsız kontroller kullanın: yer referans örnekleri.",
"check":"Use independent field observations to check remote measurements.",
"check_tr":"Uzaktan ölçümleri bağımsız saha gözlemleriyle kontrol et.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting ground reference samples.",
"description_tr":"Etkileyen varsayımları kaydedin: yer referans örnekleri.",
"check":"Use independent field observations to check remote measurements.",
"check_tr":"Uzaktan ölçümleri bağımsız saha gözlemleriyle kontrol et.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for ground reference samples.",
"description_tr":"Özgün gözlemleri saklayın: yer referans örnekleri.",
"check":"Use independent field observations to check remote measurements.",
"check_tr":"Uzaktan ölçümleri bağımsız saha gözlemleriyle kontrol et.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying ground reference samples.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: yer referans örnekleri.",
"check":"Use independent field observations to check remote measurements.",
"check_tr":"Uzaktan ölçümleri bağımsız saha gözlemleriyle kontrol et.",
"completed":False 
}
]
},
{
"project":"agromax",
"slug":"uncertainty",
"title":"Uncertainty",
"title_tr":"Belirsizlik",
"subject":"measurement and model uncertainty",
"subject_tr":"ölçüm ve model belirsizliği",
"method":"Report missing observations instead of filling them with invented values.",
"method_tr":"Eksik gözlemleri uydurma değerlerle doldurmak yerine bildir.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from measurement and model uncertainty.",
"description_tr":"Şu konudan ne öğrenilebilir: ölçüm ve model belirsizliği.",
"check":"Report missing observations instead of filling them with invented values.",
"check_tr":"Eksik gözlemleri uydurma değerlerle doldurmak yerine bildir.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of measurement and model uncertainty.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: ölçüm ve model belirsizliği.",
"check":"Report missing observations instead of filling them with invented values.",
"check_tr":"Eksik gözlemleri uydurma değerlerle doldurmak yerine bildir.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for measurement and model uncertainty.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: ölçüm ve model belirsizliği.",
"check":"Report missing observations instead of filling them with invented values.",
"check_tr":"Eksik gözlemleri uydurma değerlerle doldurmak yerine bildir.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for measurement and model uncertainty.",
"description_tr":"Kontrollü bir yöntem tanımlayın: ölçüm ve model belirsizliği.",
"check":"Report missing observations instead of filling them with invented values.",
"check_tr":"Eksik gözlemleri uydurma değerlerle doldurmak yerine bildir.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for measurement and model uncertainty.",
"description_tr":"Bağımsız kontroller kullanın: ölçüm ve model belirsizliği.",
"check":"Report missing observations instead of filling them with invented values.",
"check_tr":"Eksik gözlemleri uydurma değerlerle doldurmak yerine bildir.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting measurement and model uncertainty.",
"description_tr":"Etkileyen varsayımları kaydedin: ölçüm ve model belirsizliği.",
"check":"Report missing observations instead of filling them with invented values.",
"check_tr":"Eksik gözlemleri uydurma değerlerle doldurmak yerine bildir.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for measurement and model uncertainty.",
"description_tr":"Özgün gözlemleri saklayın: ölçüm ve model belirsizliği.",
"check":"Report missing observations instead of filling them with invented values.",
"check_tr":"Eksik gözlemleri uydurma değerlerle doldurmak yerine bildir.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying measurement and model uncertainty.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: ölçüm ve model belirsizliği.",
"check":"Report missing observations instead of filling them with invented values.",
"check_tr":"Eksik gözlemleri uydurma değerlerle doldurmak yerine bildir.",
"completed":False 
}
]
},
{
"project":"yakamoz",
"slug":"buoyancy",
"title":"Buoyancy",
"title_tr":"Yüzdürme",
"subject":"displaced fluid volume",
"subject_tr":"yer değiştiren sıvı hacmi",
"method":"Compare estimated buoyancy and total mass before a controlled test.",
"method_tr":"Kontrollü testten önce tahmini kaldırma kuvveti ve toplam kütleyi karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from displaced fluid volume.",
"description_tr":"Şu konudan ne öğrenilebilir: yer değiştiren sıvı hacmi.",
"check":"Compare estimated buoyancy and total mass before a controlled test.",
"check_tr":"Kontrollü testten önce tahmini kaldırma kuvveti ve toplam kütleyi karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of displaced fluid volume.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: yer değiştiren sıvı hacmi.",
"check":"Compare estimated buoyancy and total mass before a controlled test.",
"check_tr":"Kontrollü testten önce tahmini kaldırma kuvveti ve toplam kütleyi karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for displaced fluid volume.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: yer değiştiren sıvı hacmi.",
"check":"Compare estimated buoyancy and total mass before a controlled test.",
"check_tr":"Kontrollü testten önce tahmini kaldırma kuvveti ve toplam kütleyi karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for displaced fluid volume.",
"description_tr":"Kontrollü bir yöntem tanımlayın: yer değiştiren sıvı hacmi.",
"check":"Compare estimated buoyancy and total mass before a controlled test.",
"check_tr":"Kontrollü testten önce tahmini kaldırma kuvveti ve toplam kütleyi karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for displaced fluid volume.",
"description_tr":"Bağımsız kontroller kullanın: yer değiştiren sıvı hacmi.",
"check":"Compare estimated buoyancy and total mass before a controlled test.",
"check_tr":"Kontrollü testten önce tahmini kaldırma kuvveti ve toplam kütleyi karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting displaced fluid volume.",
"description_tr":"Etkileyen varsayımları kaydedin: yer değiştiren sıvı hacmi.",
"check":"Compare estimated buoyancy and total mass before a controlled test.",
"check_tr":"Kontrollü testten önce tahmini kaldırma kuvveti ve toplam kütleyi karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for displaced fluid volume.",
"description_tr":"Özgün gözlemleri saklayın: yer değiştiren sıvı hacmi.",
"check":"Compare estimated buoyancy and total mass before a controlled test.",
"check_tr":"Kontrollü testten önce tahmini kaldırma kuvveti ve toplam kütleyi karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying displaced fluid volume.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: yer değiştiren sıvı hacmi.",
"check":"Compare estimated buoyancy and total mass before a controlled test.",
"check_tr":"Kontrollü testten önce tahmini kaldırma kuvveti ve toplam kütleyi karşılaştır.",
"completed":False 
}
]
},
{
"project":"yakamoz",
"slug":"trim",
"title":"Trim and balance",
"title_tr":"Trim ve denge",
"subject":"mass distribution",
"subject_tr":"kütle dağılımı",
"method":"Inspect center-of-mass and buoyancy alignment.",
"method_tr":"Kütle ve kaldırma merkezlerinin hizasını incele.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from mass distribution.",
"description_tr":"Şu konudan ne öğrenilebilir: kütle dağılımı.",
"check":"Inspect center-of-mass and buoyancy alignment.",
"check_tr":"Kütle ve kaldırma merkezlerinin hizasını incele.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of mass distribution.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: kütle dağılımı.",
"check":"Inspect center-of-mass and buoyancy alignment.",
"check_tr":"Kütle ve kaldırma merkezlerinin hizasını incele.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for mass distribution.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: kütle dağılımı.",
"check":"Inspect center-of-mass and buoyancy alignment.",
"check_tr":"Kütle ve kaldırma merkezlerinin hizasını incele.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for mass distribution.",
"description_tr":"Kontrollü bir yöntem tanımlayın: kütle dağılımı.",
"check":"Inspect center-of-mass and buoyancy alignment.",
"check_tr":"Kütle ve kaldırma merkezlerinin hizasını incele.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for mass distribution.",
"description_tr":"Bağımsız kontroller kullanın: kütle dağılımı.",
"check":"Inspect center-of-mass and buoyancy alignment.",
"check_tr":"Kütle ve kaldırma merkezlerinin hizasını incele.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting mass distribution.",
"description_tr":"Etkileyen varsayımları kaydedin: kütle dağılımı.",
"check":"Inspect center-of-mass and buoyancy alignment.",
"check_tr":"Kütle ve kaldırma merkezlerinin hizasını incele.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for mass distribution.",
"description_tr":"Özgün gözlemleri saklayın: kütle dağılımı.",
"check":"Inspect center-of-mass and buoyancy alignment.",
"check_tr":"Kütle ve kaldırma merkezlerinin hizasını incele.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying mass distribution.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: kütle dağılımı.",
"check":"Inspect center-of-mass and buoyancy alignment.",
"check_tr":"Kütle ve kaldırma merkezlerinin hizasını incele.",
"completed":False 
}
]
},
{
"project":"yakamoz",
"slug":"sealing",
"title":"Enclosure integrity",
"title_tr":"Muhafaza bütünlüğü",
"subject":"seal condition",
"subject_tr":"conta durumu",
"method":"Inspect enclosure interfaces before controlled immersion.",
"method_tr":"Kontrollü suya daldırmadan önce muhafaza bağlantılarını incele.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from seal condition.",
"description_tr":"Şu konudan ne öğrenilebilir: conta durumu.",
"check":"Inspect enclosure interfaces before controlled immersion.",
"check_tr":"Kontrollü suya daldırmadan önce muhafaza bağlantılarını incele.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of seal condition.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: conta durumu.",
"check":"Inspect enclosure interfaces before controlled immersion.",
"check_tr":"Kontrollü suya daldırmadan önce muhafaza bağlantılarını incele.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for seal condition.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: conta durumu.",
"check":"Inspect enclosure interfaces before controlled immersion.",
"check_tr":"Kontrollü suya daldırmadan önce muhafaza bağlantılarını incele.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for seal condition.",
"description_tr":"Kontrollü bir yöntem tanımlayın: conta durumu.",
"check":"Inspect enclosure interfaces before controlled immersion.",
"check_tr":"Kontrollü suya daldırmadan önce muhafaza bağlantılarını incele.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for seal condition.",
"description_tr":"Bağımsız kontroller kullanın: conta durumu.",
"check":"Inspect enclosure interfaces before controlled immersion.",
"check_tr":"Kontrollü suya daldırmadan önce muhafaza bağlantılarını incele.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting seal condition.",
"description_tr":"Etkileyen varsayımları kaydedin: conta durumu.",
"check":"Inspect enclosure interfaces before controlled immersion.",
"check_tr":"Kontrollü suya daldırmadan önce muhafaza bağlantılarını incele.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for seal condition.",
"description_tr":"Özgün gözlemleri saklayın: conta durumu.",
"check":"Inspect enclosure interfaces before controlled immersion.",
"check_tr":"Kontrollü suya daldırmadan önce muhafaza bağlantılarını incele.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying seal condition.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: conta durumu.",
"check":"Inspect enclosure interfaces before controlled immersion.",
"check_tr":"Kontrollü suya daldırmadan önce muhafaza bağlantılarını incele.",
"completed":False 
}
]
},
{
"project":"yakamoz",
"slug":"control",
"title":"Feedback control",
"title_tr":"Geri besleme kontrolü",
"subject":"measured response",
"subject_tr":"ölçülen tepki",
"method":"Compare commanded and observed response in simulation.",
"method_tr":"Komut ve gözlenen tepkiyi simülasyonda karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from measured response.",
"description_tr":"Şu konudan ne öğrenilebilir: ölçülen tepki.",
"check":"Compare commanded and observed response in simulation.",
"check_tr":"Komut ve gözlenen tepkiyi simülasyonda karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of measured response.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: ölçülen tepki.",
"check":"Compare commanded and observed response in simulation.",
"check_tr":"Komut ve gözlenen tepkiyi simülasyonda karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for measured response.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: ölçülen tepki.",
"check":"Compare commanded and observed response in simulation.",
"check_tr":"Komut ve gözlenen tepkiyi simülasyonda karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for measured response.",
"description_tr":"Kontrollü bir yöntem tanımlayın: ölçülen tepki.",
"check":"Compare commanded and observed response in simulation.",
"check_tr":"Komut ve gözlenen tepkiyi simülasyonda karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for measured response.",
"description_tr":"Bağımsız kontroller kullanın: ölçülen tepki.",
"check":"Compare commanded and observed response in simulation.",
"check_tr":"Komut ve gözlenen tepkiyi simülasyonda karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting measured response.",
"description_tr":"Etkileyen varsayımları kaydedin: ölçülen tepki.",
"check":"Compare commanded and observed response in simulation.",
"check_tr":"Komut ve gözlenen tepkiyi simülasyonda karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for measured response.",
"description_tr":"Özgün gözlemleri saklayın: ölçülen tepki.",
"check":"Compare commanded and observed response in simulation.",
"check_tr":"Komut ve gözlenen tepkiyi simülasyonda karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying measured response.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: ölçülen tepki.",
"check":"Compare commanded and observed response in simulation.",
"check_tr":"Komut ve gözlenen tepkiyi simülasyonda karşılaştır.",
"completed":False 
}
]
},
{
"project":"yakamoz",
"slug":"tether",
"title":"Tether management",
"title_tr":"Kablo yönetimi",
"subject":"cable drag and routing",
"subject_tr":"kablo sürüklenmesi ve yönlendirme",
"method":"Evaluate cable routing and strain relief.",
"method_tr":"Kablo yönlendirmesi ve gerilim azaltmayı değerlendir.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from cable drag and routing.",
"description_tr":"Şu konudan ne öğrenilebilir: kablo sürüklenmesi ve yönlendirme.",
"check":"Evaluate cable routing and strain relief.",
"check_tr":"Kablo yönlendirmesi ve gerilim azaltmayı değerlendir.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of cable drag and routing.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: kablo sürüklenmesi ve yönlendirme.",
"check":"Evaluate cable routing and strain relief.",
"check_tr":"Kablo yönlendirmesi ve gerilim azaltmayı değerlendir.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for cable drag and routing.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: kablo sürüklenmesi ve yönlendirme.",
"check":"Evaluate cable routing and strain relief.",
"check_tr":"Kablo yönlendirmesi ve gerilim azaltmayı değerlendir.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for cable drag and routing.",
"description_tr":"Kontrollü bir yöntem tanımlayın: kablo sürüklenmesi ve yönlendirme.",
"check":"Evaluate cable routing and strain relief.",
"check_tr":"Kablo yönlendirmesi ve gerilim azaltmayı değerlendir.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for cable drag and routing.",
"description_tr":"Bağımsız kontroller kullanın: kablo sürüklenmesi ve yönlendirme.",
"check":"Evaluate cable routing and strain relief.",
"check_tr":"Kablo yönlendirmesi ve gerilim azaltmayı değerlendir.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting cable drag and routing.",
"description_tr":"Etkileyen varsayımları kaydedin: kablo sürüklenmesi ve yönlendirme.",
"check":"Evaluate cable routing and strain relief.",
"check_tr":"Kablo yönlendirmesi ve gerilim azaltmayı değerlendir.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for cable drag and routing.",
"description_tr":"Özgün gözlemleri saklayın: kablo sürüklenmesi ve yönlendirme.",
"check":"Evaluate cable routing and strain relief.",
"check_tr":"Kablo yönlendirmesi ve gerilim azaltmayı değerlendir.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying cable drag and routing.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: kablo sürüklenmesi ve yönlendirme.",
"check":"Evaluate cable routing and strain relief.",
"check_tr":"Kablo yönlendirmesi ve gerilim azaltmayı değerlendir.",
"completed":False 
}
]
},
{
"project":"yakamoz",
"slug":"camera",
"title":"Underwater imaging",
"title_tr":"Su altı görüntüleme",
"subject":"visibility and lighting",
"subject_tr":"görünürlük ve aydınlatma",
"method":"Compare images under repeatable lighting conditions.",
"method_tr":"Görüntüleri tekrarlanabilir aydınlatma koşullarında karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from visibility and lighting.",
"description_tr":"Şu konudan ne öğrenilebilir: görünürlük ve aydınlatma.",
"check":"Compare images under repeatable lighting conditions.",
"check_tr":"Görüntüleri tekrarlanabilir aydınlatma koşullarında karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of visibility and lighting.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: görünürlük ve aydınlatma.",
"check":"Compare images under repeatable lighting conditions.",
"check_tr":"Görüntüleri tekrarlanabilir aydınlatma koşullarında karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for visibility and lighting.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: görünürlük ve aydınlatma.",
"check":"Compare images under repeatable lighting conditions.",
"check_tr":"Görüntüleri tekrarlanabilir aydınlatma koşullarında karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for visibility and lighting.",
"description_tr":"Kontrollü bir yöntem tanımlayın: görünürlük ve aydınlatma.",
"check":"Compare images under repeatable lighting conditions.",
"check_tr":"Görüntüleri tekrarlanabilir aydınlatma koşullarında karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for visibility and lighting.",
"description_tr":"Bağımsız kontroller kullanın: görünürlük ve aydınlatma.",
"check":"Compare images under repeatable lighting conditions.",
"check_tr":"Görüntüleri tekrarlanabilir aydınlatma koşullarında karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting visibility and lighting.",
"description_tr":"Etkileyen varsayımları kaydedin: görünürlük ve aydınlatma.",
"check":"Compare images under repeatable lighting conditions.",
"check_tr":"Görüntüleri tekrarlanabilir aydınlatma koşullarında karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for visibility and lighting.",
"description_tr":"Özgün gözlemleri saklayın: görünürlük ve aydınlatma.",
"check":"Compare images under repeatable lighting conditions.",
"check_tr":"Görüntüleri tekrarlanabilir aydınlatma koşullarında karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying visibility and lighting.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: görünürlük ve aydınlatma.",
"check":"Compare images under repeatable lighting conditions.",
"check_tr":"Görüntüleri tekrarlanabilir aydınlatma koşullarında karşılaştır.",
"completed":False 
}
]
},
{
"project":"roboserpentis",
"slug":"joints",
"title":"Joint geometry",
"title_tr":"Eklem geometrisi",
"subject":"joint range of motion",
"subject_tr":"eklem hareket aralığı",
"method":"Check mechanical clearance throughout the intended motion.",
"method_tr":"Hedeflenen hareket boyunca mekanik boşluğu kontrol et.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from joint range of motion.",
"description_tr":"Şu konudan ne öğrenilebilir: eklem hareket aralığı.",
"check":"Check mechanical clearance throughout the intended motion.",
"check_tr":"Hedeflenen hareket boyunca mekanik boşluğu kontrol et.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of joint range of motion.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: eklem hareket aralığı.",
"check":"Check mechanical clearance throughout the intended motion.",
"check_tr":"Hedeflenen hareket boyunca mekanik boşluğu kontrol et.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for joint range of motion.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: eklem hareket aralığı.",
"check":"Check mechanical clearance throughout the intended motion.",
"check_tr":"Hedeflenen hareket boyunca mekanik boşluğu kontrol et.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for joint range of motion.",
"description_tr":"Kontrollü bir yöntem tanımlayın: eklem hareket aralığı.",
"check":"Check mechanical clearance throughout the intended motion.",
"check_tr":"Hedeflenen hareket boyunca mekanik boşluğu kontrol et.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for joint range of motion.",
"description_tr":"Bağımsız kontroller kullanın: eklem hareket aralığı.",
"check":"Check mechanical clearance throughout the intended motion.",
"check_tr":"Hedeflenen hareket boyunca mekanik boşluğu kontrol et.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting joint range of motion.",
"description_tr":"Etkileyen varsayımları kaydedin: eklem hareket aralığı.",
"check":"Check mechanical clearance throughout the intended motion.",
"check_tr":"Hedeflenen hareket boyunca mekanik boşluğu kontrol et.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for joint range of motion.",
"description_tr":"Özgün gözlemleri saklayın: eklem hareket aralığı.",
"check":"Check mechanical clearance throughout the intended motion.",
"check_tr":"Hedeflenen hareket boyunca mekanik boşluğu kontrol et.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying joint range of motion.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: eklem hareket aralığı.",
"check":"Check mechanical clearance throughout the intended motion.",
"check_tr":"Hedeflenen hareket boyunca mekanik boşluğu kontrol et.",
"completed":False 
}
]
},
{
"project":"roboserpentis",
"slug":"gait",
"title":"Locomotion patterns",
"title_tr":"Hareket örüntüleri",
"subject":"phase offsets between joints",
"subject_tr":"eklemler arası faz farkları",
"method":"Compare simulated gait patterns on defined terrain.",
"method_tr":"Simüle edilen hareket örüntülerini tanımlı zeminde karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from phase offsets between joints.",
"description_tr":"Şu konudan ne öğrenilebilir: eklemler arası faz farkları.",
"check":"Compare simulated gait patterns on defined terrain.",
"check_tr":"Simüle edilen hareket örüntülerini tanımlı zeminde karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of phase offsets between joints.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: eklemler arası faz farkları.",
"check":"Compare simulated gait patterns on defined terrain.",
"check_tr":"Simüle edilen hareket örüntülerini tanımlı zeminde karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for phase offsets between joints.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: eklemler arası faz farkları.",
"check":"Compare simulated gait patterns on defined terrain.",
"check_tr":"Simüle edilen hareket örüntülerini tanımlı zeminde karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for phase offsets between joints.",
"description_tr":"Kontrollü bir yöntem tanımlayın: eklemler arası faz farkları.",
"check":"Compare simulated gait patterns on defined terrain.",
"check_tr":"Simüle edilen hareket örüntülerini tanımlı zeminde karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for phase offsets between joints.",
"description_tr":"Bağımsız kontroller kullanın: eklemler arası faz farkları.",
"check":"Compare simulated gait patterns on defined terrain.",
"check_tr":"Simüle edilen hareket örüntülerini tanımlı zeminde karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting phase offsets between joints.",
"description_tr":"Etkileyen varsayımları kaydedin: eklemler arası faz farkları.",
"check":"Compare simulated gait patterns on defined terrain.",
"check_tr":"Simüle edilen hareket örüntülerini tanımlı zeminde karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for phase offsets between joints.",
"description_tr":"Özgün gözlemleri saklayın: eklemler arası faz farkları.",
"check":"Compare simulated gait patterns on defined terrain.",
"check_tr":"Simüle edilen hareket örüntülerini tanımlı zeminde karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying phase offsets between joints.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: eklemler arası faz farkları.",
"check":"Compare simulated gait patterns on defined terrain.",
"check_tr":"Simüle edilen hareket örüntülerini tanımlı zeminde karşılaştır.",
"completed":False 
}
]
},
{
"project":"roboserpentis",
"slug":"modularity",
"title":"Module interfaces",
"title_tr":"Modül arayüzleri",
"subject":"mechanical and electrical interfaces",
"subject_tr":"mekanik ve elektriksel arayüzler",
"method":"Define repeatable interfaces before building multiple modules.",
"method_tr":"Birden çok modül üretmeden önce tekrarlanabilir arayüzleri tanımla.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from mechanical and electrical interfaces.",
"description_tr":"Şu konudan ne öğrenilebilir: mekanik ve elektriksel arayüzler.",
"check":"Define repeatable interfaces before building multiple modules.",
"check_tr":"Birden çok modül üretmeden önce tekrarlanabilir arayüzleri tanımla.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of mechanical and electrical interfaces.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: mekanik ve elektriksel arayüzler.",
"check":"Define repeatable interfaces before building multiple modules.",
"check_tr":"Birden çok modül üretmeden önce tekrarlanabilir arayüzleri tanımla.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for mechanical and electrical interfaces.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: mekanik ve elektriksel arayüzler.",
"check":"Define repeatable interfaces before building multiple modules.",
"check_tr":"Birden çok modül üretmeden önce tekrarlanabilir arayüzleri tanımla.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for mechanical and electrical interfaces.",
"description_tr":"Kontrollü bir yöntem tanımlayın: mekanik ve elektriksel arayüzler.",
"check":"Define repeatable interfaces before building multiple modules.",
"check_tr":"Birden çok modül üretmeden önce tekrarlanabilir arayüzleri tanımla.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for mechanical and electrical interfaces.",
"description_tr":"Bağımsız kontroller kullanın: mekanik ve elektriksel arayüzler.",
"check":"Define repeatable interfaces before building multiple modules.",
"check_tr":"Birden çok modül üretmeden önce tekrarlanabilir arayüzleri tanımla.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting mechanical and electrical interfaces.",
"description_tr":"Etkileyen varsayımları kaydedin: mekanik ve elektriksel arayüzler.",
"check":"Define repeatable interfaces before building multiple modules.",
"check_tr":"Birden çok modül üretmeden önce tekrarlanabilir arayüzleri tanımla.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for mechanical and electrical interfaces.",
"description_tr":"Özgün gözlemleri saklayın: mekanik ve elektriksel arayüzler.",
"check":"Define repeatable interfaces before building multiple modules.",
"check_tr":"Birden çok modül üretmeden önce tekrarlanabilir arayüzleri tanımla.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying mechanical and electrical interfaces.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: mekanik ve elektriksel arayüzler.",
"check":"Define repeatable interfaces before building multiple modules.",
"check_tr":"Birden çok modül üretmeden önce tekrarlanabilir arayüzleri tanımla.",
"completed":False 
}
]
},
{
"project":"roboserpentis",
"slug":"power",
"title":"Power budget",
"title_tr":"Güç bütçesi",
"subject":"current demand",
"subject_tr":"akım ihtiyacı",
"method":"Compare estimated load with component ratings.",
"method_tr":"Tahmini yükü bileşen değerleriyle karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from current demand.",
"description_tr":"Şu konudan ne öğrenilebilir: akım ihtiyacı.",
"check":"Compare estimated load with component ratings.",
"check_tr":"Tahmini yükü bileşen değerleriyle karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of current demand.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: akım ihtiyacı.",
"check":"Compare estimated load with component ratings.",
"check_tr":"Tahmini yükü bileşen değerleriyle karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for current demand.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: akım ihtiyacı.",
"check":"Compare estimated load with component ratings.",
"check_tr":"Tahmini yükü bileşen değerleriyle karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for current demand.",
"description_tr":"Kontrollü bir yöntem tanımlayın: akım ihtiyacı.",
"check":"Compare estimated load with component ratings.",
"check_tr":"Tahmini yükü bileşen değerleriyle karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for current demand.",
"description_tr":"Bağımsız kontroller kullanın: akım ihtiyacı.",
"check":"Compare estimated load with component ratings.",
"check_tr":"Tahmini yükü bileşen değerleriyle karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting current demand.",
"description_tr":"Etkileyen varsayımları kaydedin: akım ihtiyacı.",
"check":"Compare estimated load with component ratings.",
"check_tr":"Tahmini yükü bileşen değerleriyle karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for current demand.",
"description_tr":"Özgün gözlemleri saklayın: akım ihtiyacı.",
"check":"Compare estimated load with component ratings.",
"check_tr":"Tahmini yükü bileşen değerleriyle karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying current demand.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: akım ihtiyacı.",
"check":"Compare estimated load with component ratings.",
"check_tr":"Tahmini yükü bileşen değerleriyle karşılaştır.",
"completed":False 
}
]
},
{
"project":"roboserpentis",
"slug":"sensing",
"title":"Environmental sensing",
"title_tr":"Çevresel algılama",
"subject":"sensor coverage",
"subject_tr":"sensör kapsaması",
"method":"Identify blind spots in a controlled environment.",
"method_tr":"Kontrollü ortamda kör noktaları belirle.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from sensor coverage.",
"description_tr":"Şu konudan ne öğrenilebilir: sensör kapsaması.",
"check":"Identify blind spots in a controlled environment.",
"check_tr":"Kontrollü ortamda kör noktaları belirle.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of sensor coverage.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: sensör kapsaması.",
"check":"Identify blind spots in a controlled environment.",
"check_tr":"Kontrollü ortamda kör noktaları belirle.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for sensor coverage.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: sensör kapsaması.",
"check":"Identify blind spots in a controlled environment.",
"check_tr":"Kontrollü ortamda kör noktaları belirle.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for sensor coverage.",
"description_tr":"Kontrollü bir yöntem tanımlayın: sensör kapsaması.",
"check":"Identify blind spots in a controlled environment.",
"check_tr":"Kontrollü ortamda kör noktaları belirle.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for sensor coverage.",
"description_tr":"Bağımsız kontroller kullanın: sensör kapsaması.",
"check":"Identify blind spots in a controlled environment.",
"check_tr":"Kontrollü ortamda kör noktaları belirle.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting sensor coverage.",
"description_tr":"Etkileyen varsayımları kaydedin: sensör kapsaması.",
"check":"Identify blind spots in a controlled environment.",
"check_tr":"Kontrollü ortamda kör noktaları belirle.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for sensor coverage.",
"description_tr":"Özgün gözlemleri saklayın: sensör kapsaması.",
"check":"Identify blind spots in a controlled environment.",
"check_tr":"Kontrollü ortamda kör noktaları belirle.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying sensor coverage.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: sensör kapsaması.",
"check":"Identify blind spots in a controlled environment.",
"check_tr":"Kontrollü ortamda kör noktaları belirle.",
"completed":False 
}
]
},
{
"project":"roboserpentis",
"slug":"testing",
"title":"Repeatable testing",
"title_tr":"Tekrarlanabilir test",
"subject":"test conditions and outcomes",
"subject_tr":"test koşulları ve sonuçları",
"method":"Record failures alongside successful trials.",
"method_tr":"Başarılı denemelerle birlikte hataları da kaydet.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from test conditions and outcomes.",
"description_tr":"Şu konudan ne öğrenilebilir: test koşulları ve sonuçları.",
"check":"Record failures alongside successful trials.",
"check_tr":"Başarılı denemelerle birlikte hataları da kaydet.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of test conditions and outcomes.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: test koşulları ve sonuçları.",
"check":"Record failures alongside successful trials.",
"check_tr":"Başarılı denemelerle birlikte hataları da kaydet.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for test conditions and outcomes.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: test koşulları ve sonuçları.",
"check":"Record failures alongside successful trials.",
"check_tr":"Başarılı denemelerle birlikte hataları da kaydet.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for test conditions and outcomes.",
"description_tr":"Kontrollü bir yöntem tanımlayın: test koşulları ve sonuçları.",
"check":"Record failures alongside successful trials.",
"check_tr":"Başarılı denemelerle birlikte hataları da kaydet.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for test conditions and outcomes.",
"description_tr":"Bağımsız kontroller kullanın: test koşulları ve sonuçları.",
"check":"Record failures alongside successful trials.",
"check_tr":"Başarılı denemelerle birlikte hataları da kaydet.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting test conditions and outcomes.",
"description_tr":"Etkileyen varsayımları kaydedin: test koşulları ve sonuçları.",
"check":"Record failures alongside successful trials.",
"check_tr":"Başarılı denemelerle birlikte hataları da kaydet.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for test conditions and outcomes.",
"description_tr":"Özgün gözlemleri saklayın: test koşulları ve sonuçları.",
"check":"Record failures alongside successful trials.",
"check_tr":"Başarılı denemelerle birlikte hataları da kaydet.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying test conditions and outcomes.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: test koşulları ve sonuçları.",
"check":"Record failures alongside successful trials.",
"check_tr":"Başarılı denemelerle birlikte hataları da kaydet.",
"completed":False 
}
]
},
{
"project":"binarylab",
"slug":"orbits",
"title":"Orbital motion",
"title_tr":"Yörünge hareketi",
"subject":"relative position and velocity",
"subject_tr":"göreli konum ve hız",
"method":"Compare numerical trajectories with a simple analytical model.",
"method_tr":"Sayısal yörüngeleri basit bir analitik modelle karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from relative position and velocity.",
"description_tr":"Şu konudan ne öğrenilebilir: göreli konum ve hız.",
"check":"Compare numerical trajectories with a simple analytical model.",
"check_tr":"Sayısal yörüngeleri basit bir analitik modelle karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of relative position and velocity.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: göreli konum ve hız.",
"check":"Compare numerical trajectories with a simple analytical model.",
"check_tr":"Sayısal yörüngeleri basit bir analitik modelle karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for relative position and velocity.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: göreli konum ve hız.",
"check":"Compare numerical trajectories with a simple analytical model.",
"check_tr":"Sayısal yörüngeleri basit bir analitik modelle karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for relative position and velocity.",
"description_tr":"Kontrollü bir yöntem tanımlayın: göreli konum ve hız.",
"check":"Compare numerical trajectories with a simple analytical model.",
"check_tr":"Sayısal yörüngeleri basit bir analitik modelle karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for relative position and velocity.",
"description_tr":"Bağımsız kontroller kullanın: göreli konum ve hız.",
"check":"Compare numerical trajectories with a simple analytical model.",
"check_tr":"Sayısal yörüngeleri basit bir analitik modelle karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting relative position and velocity.",
"description_tr":"Etkileyen varsayımları kaydedin: göreli konum ve hız.",
"check":"Compare numerical trajectories with a simple analytical model.",
"check_tr":"Sayısal yörüngeleri basit bir analitik modelle karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for relative position and velocity.",
"description_tr":"Özgün gözlemleri saklayın: göreli konum ve hız.",
"check":"Compare numerical trajectories with a simple analytical model.",
"check_tr":"Sayısal yörüngeleri basit bir analitik modelle karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying relative position and velocity.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: göreli konum ve hız.",
"check":"Compare numerical trajectories with a simple analytical model.",
"check_tr":"Sayısal yörüngeleri basit bir analitik modelle karşılaştır.",
"completed":False 
}
]
},
{
"project":"binarylab",
"slug":"barycenter",
"title":"Barycenter",
"title_tr":"Kütle merkezi",
"subject":"relative stellar masses",
"subject_tr":"göreli yıldız kütleleri",
"method":"Check that mass-weighted positions balance around the barycenter.",
"method_tr":"Kütle ağırlıklı konumların kütle merkezi çevresinde dengelendiğini kontrol et.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from relative stellar masses.",
"description_tr":"Şu konudan ne öğrenilebilir: göreli yıldız kütleleri.",
"check":"Check that mass-weighted positions balance around the barycenter.",
"check_tr":"Kütle ağırlıklı konumların kütle merkezi çevresinde dengelendiğini kontrol et.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of relative stellar masses.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: göreli yıldız kütleleri.",
"check":"Check that mass-weighted positions balance around the barycenter.",
"check_tr":"Kütle ağırlıklı konumların kütle merkezi çevresinde dengelendiğini kontrol et.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for relative stellar masses.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: göreli yıldız kütleleri.",
"check":"Check that mass-weighted positions balance around the barycenter.",
"check_tr":"Kütle ağırlıklı konumların kütle merkezi çevresinde dengelendiğini kontrol et.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for relative stellar masses.",
"description_tr":"Kontrollü bir yöntem tanımlayın: göreli yıldız kütleleri.",
"check":"Check that mass-weighted positions balance around the barycenter.",
"check_tr":"Kütle ağırlıklı konumların kütle merkezi çevresinde dengelendiğini kontrol et.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for relative stellar masses.",
"description_tr":"Bağımsız kontroller kullanın: göreli yıldız kütleleri.",
"check":"Check that mass-weighted positions balance around the barycenter.",
"check_tr":"Kütle ağırlıklı konumların kütle merkezi çevresinde dengelendiğini kontrol et.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting relative stellar masses.",
"description_tr":"Etkileyen varsayımları kaydedin: göreli yıldız kütleleri.",
"check":"Check that mass-weighted positions balance around the barycenter.",
"check_tr":"Kütle ağırlıklı konumların kütle merkezi çevresinde dengelendiğini kontrol et.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for relative stellar masses.",
"description_tr":"Özgün gözlemleri saklayın: göreli yıldız kütleleri.",
"check":"Check that mass-weighted positions balance around the barycenter.",
"check_tr":"Kütle ağırlıklı konumların kütle merkezi çevresinde dengelendiğini kontrol et.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying relative stellar masses.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: göreli yıldız kütleleri.",
"check":"Check that mass-weighted positions balance around the barycenter.",
"check_tr":"Kütle ağırlıklı konumların kütle merkezi çevresinde dengelendiğini kontrol et.",
"completed":False 
}
]
},
{
"project":"binarylab",
"slug":"integration",
"title":"Numerical integration",
"title_tr":"Sayısal integrasyon",
"subject":"integration time step",
"subject_tr":"integrasyon zaman adımı",
"method":"Compare energy drift across different step sizes.",
"method_tr":"Farklı adım boylarında enerji sapmasını karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from integration time step.",
"description_tr":"Şu konudan ne öğrenilebilir: integrasyon zaman adımı.",
"check":"Compare energy drift across different step sizes.",
"check_tr":"Farklı adım boylarında enerji sapmasını karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of integration time step.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: integrasyon zaman adımı.",
"check":"Compare energy drift across different step sizes.",
"check_tr":"Farklı adım boylarında enerji sapmasını karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for integration time step.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: integrasyon zaman adımı.",
"check":"Compare energy drift across different step sizes.",
"check_tr":"Farklı adım boylarında enerji sapmasını karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for integration time step.",
"description_tr":"Kontrollü bir yöntem tanımlayın: integrasyon zaman adımı.",
"check":"Compare energy drift across different step sizes.",
"check_tr":"Farklı adım boylarında enerji sapmasını karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for integration time step.",
"description_tr":"Bağımsız kontroller kullanın: integrasyon zaman adımı.",
"check":"Compare energy drift across different step sizes.",
"check_tr":"Farklı adım boylarında enerji sapmasını karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting integration time step.",
"description_tr":"Etkileyen varsayımları kaydedin: integrasyon zaman adımı.",
"check":"Compare energy drift across different step sizes.",
"check_tr":"Farklı adım boylarında enerji sapmasını karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for integration time step.",
"description_tr":"Özgün gözlemleri saklayın: integrasyon zaman adımı.",
"check":"Compare energy drift across different step sizes.",
"check_tr":"Farklı adım boylarında enerji sapmasını karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying integration time step.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: integrasyon zaman adımı.",
"check":"Compare energy drift across different step sizes.",
"check_tr":"Farklı adım boylarında enerji sapmasını karşılaştır.",
"completed":False 
}
]
},
{
"project":"binarylab",
"slug":"eccentricity",
"title":"Eccentricity",
"title_tr":"Dış merkezlik",
"subject":"orbital shape",
"subject_tr":"yörünge biçimi",
"method":"Compare circular and elliptical trajectories.",
"method_tr":"Dairesel ve eliptik yörüngeleri karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from orbital shape.",
"description_tr":"Şu konudan ne öğrenilebilir: yörünge biçimi.",
"check":"Compare circular and elliptical trajectories.",
"check_tr":"Dairesel ve eliptik yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of orbital shape.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: yörünge biçimi.",
"check":"Compare circular and elliptical trajectories.",
"check_tr":"Dairesel ve eliptik yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for orbital shape.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: yörünge biçimi.",
"check":"Compare circular and elliptical trajectories.",
"check_tr":"Dairesel ve eliptik yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for orbital shape.",
"description_tr":"Kontrollü bir yöntem tanımlayın: yörünge biçimi.",
"check":"Compare circular and elliptical trajectories.",
"check_tr":"Dairesel ve eliptik yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for orbital shape.",
"description_tr":"Bağımsız kontroller kullanın: yörünge biçimi.",
"check":"Compare circular and elliptical trajectories.",
"check_tr":"Dairesel ve eliptik yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting orbital shape.",
"description_tr":"Etkileyen varsayımları kaydedin: yörünge biçimi.",
"check":"Compare circular and elliptical trajectories.",
"check_tr":"Dairesel ve eliptik yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for orbital shape.",
"description_tr":"Özgün gözlemleri saklayın: yörünge biçimi.",
"check":"Compare circular and elliptical trajectories.",
"check_tr":"Dairesel ve eliptik yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying orbital shape.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: yörünge biçimi.",
"check":"Compare circular and elliptical trajectories.",
"check_tr":"Dairesel ve eliptik yörüngeleri karşılaştır.",
"completed":False 
}
]
},
{
"project":"binarylab",
"slug":"units",
"title":"Units and scales",
"title_tr":"Birimler ve ölçekler",
"subject":"consistent physical units",
"subject_tr":"tutarlı fiziksel birimler",
"method":"Check dimensional consistency before interpreting outputs.",
"method_tr":"Çıktıları yorumlamadan önce boyutsal tutarlılığı kontrol et.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from consistent physical units.",
"description_tr":"Şu konudan ne öğrenilebilir: tutarlı fiziksel birimler.",
"check":"Check dimensional consistency before interpreting outputs.",
"check_tr":"Çıktıları yorumlamadan önce boyutsal tutarlılığı kontrol et.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of consistent physical units.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: tutarlı fiziksel birimler.",
"check":"Check dimensional consistency before interpreting outputs.",
"check_tr":"Çıktıları yorumlamadan önce boyutsal tutarlılığı kontrol et.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for consistent physical units.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: tutarlı fiziksel birimler.",
"check":"Check dimensional consistency before interpreting outputs.",
"check_tr":"Çıktıları yorumlamadan önce boyutsal tutarlılığı kontrol et.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for consistent physical units.",
"description_tr":"Kontrollü bir yöntem tanımlayın: tutarlı fiziksel birimler.",
"check":"Check dimensional consistency before interpreting outputs.",
"check_tr":"Çıktıları yorumlamadan önce boyutsal tutarlılığı kontrol et.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for consistent physical units.",
"description_tr":"Bağımsız kontroller kullanın: tutarlı fiziksel birimler.",
"check":"Check dimensional consistency before interpreting outputs.",
"check_tr":"Çıktıları yorumlamadan önce boyutsal tutarlılığı kontrol et.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting consistent physical units.",
"description_tr":"Etkileyen varsayımları kaydedin: tutarlı fiziksel birimler.",
"check":"Check dimensional consistency before interpreting outputs.",
"check_tr":"Çıktıları yorumlamadan önce boyutsal tutarlılığı kontrol et.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for consistent physical units.",
"description_tr":"Özgün gözlemleri saklayın: tutarlı fiziksel birimler.",
"check":"Check dimensional consistency before interpreting outputs.",
"check_tr":"Çıktıları yorumlamadan önce boyutsal tutarlılığı kontrol et.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying consistent physical units.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: tutarlı fiziksel birimler.",
"check":"Check dimensional consistency before interpreting outputs.",
"check_tr":"Çıktıları yorumlamadan önce boyutsal tutarlılığı kontrol et.",
"completed":False 
}
]
},
{
"project":"binarylab",
"slug":"visualization",
"title":"Scientific visualization",
"title_tr":"Bilimsel görselleştirme",
"subject":"coordinate and time scales",
"subject_tr":"koordinat ve zaman ölçekleri",
"method":"Label axes and disclose illustrative scaling.",
"method_tr":"Eksenleri etiketle ve temsili ölçeklemeyi belirt.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from coordinate and time scales.",
"description_tr":"Şu konudan ne öğrenilebilir: koordinat ve zaman ölçekleri.",
"check":"Label axes and disclose illustrative scaling.",
"check_tr":"Eksenleri etiketle ve temsili ölçeklemeyi belirt.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of coordinate and time scales.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: koordinat ve zaman ölçekleri.",
"check":"Label axes and disclose illustrative scaling.",
"check_tr":"Eksenleri etiketle ve temsili ölçeklemeyi belirt.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for coordinate and time scales.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: koordinat ve zaman ölçekleri.",
"check":"Label axes and disclose illustrative scaling.",
"check_tr":"Eksenleri etiketle ve temsili ölçeklemeyi belirt.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for coordinate and time scales.",
"description_tr":"Kontrollü bir yöntem tanımlayın: koordinat ve zaman ölçekleri.",
"check":"Label axes and disclose illustrative scaling.",
"check_tr":"Eksenleri etiketle ve temsili ölçeklemeyi belirt.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for coordinate and time scales.",
"description_tr":"Bağımsız kontroller kullanın: koordinat ve zaman ölçekleri.",
"check":"Label axes and disclose illustrative scaling.",
"check_tr":"Eksenleri etiketle ve temsili ölçeklemeyi belirt.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting coordinate and time scales.",
"description_tr":"Etkileyen varsayımları kaydedin: koordinat ve zaman ölçekleri.",
"check":"Label axes and disclose illustrative scaling.",
"check_tr":"Eksenleri etiketle ve temsili ölçeklemeyi belirt.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for coordinate and time scales.",
"description_tr":"Özgün gözlemleri saklayın: koordinat ve zaman ölçekleri.",
"check":"Label axes and disclose illustrative scaling.",
"check_tr":"Eksenleri etiketle ve temsili ölçeklemeyi belirt.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying coordinate and time scales.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: koordinat ve zaman ölçekleri.",
"check":"Label axes and disclose illustrative scaling.",
"check_tr":"Eksenleri etiketle ve temsili ölçeklemeyi belirt.",
"completed":False 
}
]
},
{
"project":"agromax",
"slug":"resolution",
"title":"Spatial resolution",
"title_tr":"Mekânsal çözünürlük",
"subject":"pixel size and field boundaries",
"subject_tr":"piksel boyutu ve tarla sınırları",
"method":"Compare mixed pixels near field boundaries.",
"method_tr":"Tarla sınırlarındaki karışık pikselleri karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from pixel size and field boundaries.",
"description_tr":"Şu konudan ne öğrenilebilir: piksel boyutu ve tarla sınırları.",
"check":"Compare mixed pixels near field boundaries.",
"check_tr":"Tarla sınırlarındaki karışık pikselleri karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of pixel size and field boundaries.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: piksel boyutu ve tarla sınırları.",
"check":"Compare mixed pixels near field boundaries.",
"check_tr":"Tarla sınırlarındaki karışık pikselleri karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for pixel size and field boundaries.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: piksel boyutu ve tarla sınırları.",
"check":"Compare mixed pixels near field boundaries.",
"check_tr":"Tarla sınırlarındaki karışık pikselleri karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for pixel size and field boundaries.",
"description_tr":"Kontrollü bir yöntem tanımlayın: piksel boyutu ve tarla sınırları.",
"check":"Compare mixed pixels near field boundaries.",
"check_tr":"Tarla sınırlarındaki karışık pikselleri karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for pixel size and field boundaries.",
"description_tr":"Bağımsız kontroller kullanın: piksel boyutu ve tarla sınırları.",
"check":"Compare mixed pixels near field boundaries.",
"check_tr":"Tarla sınırlarındaki karışık pikselleri karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting pixel size and field boundaries.",
"description_tr":"Etkileyen varsayımları kaydedin: piksel boyutu ve tarla sınırları.",
"check":"Compare mixed pixels near field boundaries.",
"check_tr":"Tarla sınırlarındaki karışık pikselleri karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for pixel size and field boundaries.",
"description_tr":"Özgün gözlemleri saklayın: piksel boyutu ve tarla sınırları.",
"check":"Compare mixed pixels near field boundaries.",
"check_tr":"Tarla sınırlarındaki karışık pikselleri karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying pixel size and field boundaries.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: piksel boyutu ve tarla sınırları.",
"check":"Compare mixed pixels near field boundaries.",
"check_tr":"Tarla sınırlarındaki karışık pikselleri karşılaştır.",
"completed":False 
}
]
},
{
"project":"agromax",
"slug":"calibration",
"title":"Radiometric calibration",
"title_tr":"Radyometrik kalibrasyon",
"subject":"sensor calibration metadata",
"subject_tr":"sensör kalibrasyon bilgisi",
"method":"Check reflectance scaling before calculating indices.",
"method_tr":"İndeks hesaplamadan önce yansıma ölçeklemesini kontrol et.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from sensor calibration metadata.",
"description_tr":"Şu konudan ne öğrenilebilir: sensör kalibrasyon bilgisi.",
"check":"Check reflectance scaling before calculating indices.",
"check_tr":"İndeks hesaplamadan önce yansıma ölçeklemesini kontrol et.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of sensor calibration metadata.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: sensör kalibrasyon bilgisi.",
"check":"Check reflectance scaling before calculating indices.",
"check_tr":"İndeks hesaplamadan önce yansıma ölçeklemesini kontrol et.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for sensor calibration metadata.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: sensör kalibrasyon bilgisi.",
"check":"Check reflectance scaling before calculating indices.",
"check_tr":"İndeks hesaplamadan önce yansıma ölçeklemesini kontrol et.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for sensor calibration metadata.",
"description_tr":"Kontrollü bir yöntem tanımlayın: sensör kalibrasyon bilgisi.",
"check":"Check reflectance scaling before calculating indices.",
"check_tr":"İndeks hesaplamadan önce yansıma ölçeklemesini kontrol et.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for sensor calibration metadata.",
"description_tr":"Bağımsız kontroller kullanın: sensör kalibrasyon bilgisi.",
"check":"Check reflectance scaling before calculating indices.",
"check_tr":"İndeks hesaplamadan önce yansıma ölçeklemesini kontrol et.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting sensor calibration metadata.",
"description_tr":"Etkileyen varsayımları kaydedin: sensör kalibrasyon bilgisi.",
"check":"Check reflectance scaling before calculating indices.",
"check_tr":"İndeks hesaplamadan önce yansıma ölçeklemesini kontrol et.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for sensor calibration metadata.",
"description_tr":"Özgün gözlemleri saklayın: sensör kalibrasyon bilgisi.",
"check":"Check reflectance scaling before calculating indices.",
"check_tr":"İndeks hesaplamadan önce yansıma ölçeklemesini kontrol et.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying sensor calibration metadata.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: sensör kalibrasyon bilgisi.",
"check":"Check reflectance scaling before calculating indices.",
"check_tr":"İndeks hesaplamadan önce yansıma ölçeklemesini kontrol et.",
"completed":False 
}
]
},
{
"project":"agromax",
"slug":"registration",
"title":"Image registration",
"title_tr":"Görüntü hizalama",
"subject":"spatial alignment error",
"subject_tr":"mekânsal hizalama hatası",
"method":"Compare stable landmarks across observation dates.",
"method_tr":"Gözlem tarihleri arasında sabit yer işaretlerini karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from spatial alignment error.",
"description_tr":"Şu konudan ne öğrenilebilir: mekânsal hizalama hatası.",
"check":"Compare stable landmarks across observation dates.",
"check_tr":"Gözlem tarihleri arasında sabit yer işaretlerini karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of spatial alignment error.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: mekânsal hizalama hatası.",
"check":"Compare stable landmarks across observation dates.",
"check_tr":"Gözlem tarihleri arasında sabit yer işaretlerini karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for spatial alignment error.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: mekânsal hizalama hatası.",
"check":"Compare stable landmarks across observation dates.",
"check_tr":"Gözlem tarihleri arasında sabit yer işaretlerini karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for spatial alignment error.",
"description_tr":"Kontrollü bir yöntem tanımlayın: mekânsal hizalama hatası.",
"check":"Compare stable landmarks across observation dates.",
"check_tr":"Gözlem tarihleri arasında sabit yer işaretlerini karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for spatial alignment error.",
"description_tr":"Bağımsız kontroller kullanın: mekânsal hizalama hatası.",
"check":"Compare stable landmarks across observation dates.",
"check_tr":"Gözlem tarihleri arasında sabit yer işaretlerini karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting spatial alignment error.",
"description_tr":"Etkileyen varsayımları kaydedin: mekânsal hizalama hatası.",
"check":"Compare stable landmarks across observation dates.",
"check_tr":"Gözlem tarihleri arasında sabit yer işaretlerini karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for spatial alignment error.",
"description_tr":"Özgün gözlemleri saklayın: mekânsal hizalama hatası.",
"check":"Compare stable landmarks across observation dates.",
"check_tr":"Gözlem tarihleri arasında sabit yer işaretlerini karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying spatial alignment error.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: mekânsal hizalama hatası.",
"check":"Compare stable landmarks across observation dates.",
"check_tr":"Gözlem tarihleri arasında sabit yer işaretlerini karşılaştır.",
"completed":False 
}
]
},
{
"project":"agromax",
"slug":"terrain",
"title":"Terrain model",
"title_tr":"Arazi modeli",
"subject":"elevation and slope",
"subject_tr":"yükseklik ve eğim",
"method":"Inspect elevation uncertainty before interpreting terrain.",
"method_tr":"Araziyi yorumlamadan önce yükseklik belirsizliğini incele.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from elevation and slope.",
"description_tr":"Şu konudan ne öğrenilebilir: yükseklik ve eğim.",
"check":"Inspect elevation uncertainty before interpreting terrain.",
"check_tr":"Araziyi yorumlamadan önce yükseklik belirsizliğini incele.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of elevation and slope.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: yükseklik ve eğim.",
"check":"Inspect elevation uncertainty before interpreting terrain.",
"check_tr":"Araziyi yorumlamadan önce yükseklik belirsizliğini incele.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for elevation and slope.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: yükseklik ve eğim.",
"check":"Inspect elevation uncertainty before interpreting terrain.",
"check_tr":"Araziyi yorumlamadan önce yükseklik belirsizliğini incele.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for elevation and slope.",
"description_tr":"Kontrollü bir yöntem tanımlayın: yükseklik ve eğim.",
"check":"Inspect elevation uncertainty before interpreting terrain.",
"check_tr":"Araziyi yorumlamadan önce yükseklik belirsizliğini incele.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for elevation and slope.",
"description_tr":"Bağımsız kontroller kullanın: yükseklik ve eğim.",
"check":"Inspect elevation uncertainty before interpreting terrain.",
"check_tr":"Araziyi yorumlamadan önce yükseklik belirsizliğini incele.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting elevation and slope.",
"description_tr":"Etkileyen varsayımları kaydedin: yükseklik ve eğim.",
"check":"Inspect elevation uncertainty before interpreting terrain.",
"check_tr":"Araziyi yorumlamadan önce yükseklik belirsizliğini incele.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for elevation and slope.",
"description_tr":"Özgün gözlemleri saklayın: yükseklik ve eğim.",
"check":"Inspect elevation uncertainty before interpreting terrain.",
"check_tr":"Araziyi yorumlamadan önce yükseklik belirsizliğini incele.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying elevation and slope.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: yükseklik ve eğim.",
"check":"Inspect elevation uncertainty before interpreting terrain.",
"check_tr":"Araziyi yorumlamadan önce yükseklik belirsizliğini incele.",
"completed":False 
}
]
},
{
"project":"agromax",
"slug":"zones",
"title":"Management zones",
"title_tr":"Yönetim bölgeleri",
"subject":"spatial variability",
"subject_tr":"mekânsal değişkenlik",
"method":"Check whether proposed zones remain stable over time.",
"method_tr":"Önerilen bölgelerin zaman içinde kararlı kalıp kalmadığını kontrol et.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from spatial variability.",
"description_tr":"Şu konudan ne öğrenilebilir: mekânsal değişkenlik.",
"check":"Check whether proposed zones remain stable over time.",
"check_tr":"Önerilen bölgelerin zaman içinde kararlı kalıp kalmadığını kontrol et.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of spatial variability.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: mekânsal değişkenlik.",
"check":"Check whether proposed zones remain stable over time.",
"check_tr":"Önerilen bölgelerin zaman içinde kararlı kalıp kalmadığını kontrol et.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for spatial variability.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: mekânsal değişkenlik.",
"check":"Check whether proposed zones remain stable over time.",
"check_tr":"Önerilen bölgelerin zaman içinde kararlı kalıp kalmadığını kontrol et.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for spatial variability.",
"description_tr":"Kontrollü bir yöntem tanımlayın: mekânsal değişkenlik.",
"check":"Check whether proposed zones remain stable over time.",
"check_tr":"Önerilen bölgelerin zaman içinde kararlı kalıp kalmadığını kontrol et.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for spatial variability.",
"description_tr":"Bağımsız kontroller kullanın: mekânsal değişkenlik.",
"check":"Check whether proposed zones remain stable over time.",
"check_tr":"Önerilen bölgelerin zaman içinde kararlı kalıp kalmadığını kontrol et.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting spatial variability.",
"description_tr":"Etkileyen varsayımları kaydedin: mekânsal değişkenlik.",
"check":"Check whether proposed zones remain stable over time.",
"check_tr":"Önerilen bölgelerin zaman içinde kararlı kalıp kalmadığını kontrol et.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for spatial variability.",
"description_tr":"Özgün gözlemleri saklayın: mekânsal değişkenlik.",
"check":"Check whether proposed zones remain stable over time.",
"check_tr":"Önerilen bölgelerin zaman içinde kararlı kalıp kalmadığını kontrol et.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying spatial variability.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: mekânsal değişkenlik.",
"check":"Check whether proposed zones remain stable over time.",
"check_tr":"Önerilen bölgelerin zaman içinde kararlı kalıp kalmadığını kontrol et.",
"completed":False 
}
]
},
{
"project":"agromax",
"slug":"metadata",
"title":"Data provenance",
"title_tr":"Veri kaynağı takibi",
"subject":"acquisition metadata",
"subject_tr":"edinim bilgisi",
"method":"Record acquisition date, sensor and processing version.",
"method_tr":"Edinim tarihini, sensörü ve işleme sürümünü kaydet.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from acquisition metadata.",
"description_tr":"Şu konudan ne öğrenilebilir: edinim bilgisi.",
"check":"Record acquisition date, sensor and processing version.",
"check_tr":"Edinim tarihini, sensörü ve işleme sürümünü kaydet.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of acquisition metadata.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: edinim bilgisi.",
"check":"Record acquisition date, sensor and processing version.",
"check_tr":"Edinim tarihini, sensörü ve işleme sürümünü kaydet.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for acquisition metadata.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: edinim bilgisi.",
"check":"Record acquisition date, sensor and processing version.",
"check_tr":"Edinim tarihini, sensörü ve işleme sürümünü kaydet.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for acquisition metadata.",
"description_tr":"Kontrollü bir yöntem tanımlayın: edinim bilgisi.",
"check":"Record acquisition date, sensor and processing version.",
"check_tr":"Edinim tarihini, sensörü ve işleme sürümünü kaydet.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for acquisition metadata.",
"description_tr":"Bağımsız kontroller kullanın: edinim bilgisi.",
"check":"Record acquisition date, sensor and processing version.",
"check_tr":"Edinim tarihini, sensörü ve işleme sürümünü kaydet.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting acquisition metadata.",
"description_tr":"Etkileyen varsayımları kaydedin: edinim bilgisi.",
"check":"Record acquisition date, sensor and processing version.",
"check_tr":"Edinim tarihini, sensörü ve işleme sürümünü kaydet.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for acquisition metadata.",
"description_tr":"Özgün gözlemleri saklayın: edinim bilgisi.",
"check":"Record acquisition date, sensor and processing version.",
"check_tr":"Edinim tarihini, sensörü ve işleme sürümünü kaydet.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying acquisition metadata.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: edinim bilgisi.",
"check":"Record acquisition date, sensor and processing version.",
"check_tr":"Edinim tarihini, sensörü ve işleme sürümünü kaydet.",
"completed":False 
}
]
},
{
"project":"yakamoz",
"slug":"drag",
"title":"Hydrodynamic drag",
"title_tr":"Hidrodinamik sürükleme",
"subject":"flow resistance",
"subject_tr":"akış direnci",
"method":"Compare simplified shapes at identical flow speeds in simulation.",
"method_tr":"Basitleştirilmiş şekilleri simülasyonda aynı akış hızlarında karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from flow resistance.",
"description_tr":"Şu konudan ne öğrenilebilir: akış direnci.",
"check":"Compare simplified shapes at identical flow speeds in simulation.",
"check_tr":"Basitleştirilmiş şekilleri simülasyonda aynı akış hızlarında karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of flow resistance.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: akış direnci.",
"check":"Compare simplified shapes at identical flow speeds in simulation.",
"check_tr":"Basitleştirilmiş şekilleri simülasyonda aynı akış hızlarında karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for flow resistance.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: akış direnci.",
"check":"Compare simplified shapes at identical flow speeds in simulation.",
"check_tr":"Basitleştirilmiş şekilleri simülasyonda aynı akış hızlarında karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for flow resistance.",
"description_tr":"Kontrollü bir yöntem tanımlayın: akış direnci.",
"check":"Compare simplified shapes at identical flow speeds in simulation.",
"check_tr":"Basitleştirilmiş şekilleri simülasyonda aynı akış hızlarında karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for flow resistance.",
"description_tr":"Bağımsız kontroller kullanın: akış direnci.",
"check":"Compare simplified shapes at identical flow speeds in simulation.",
"check_tr":"Basitleştirilmiş şekilleri simülasyonda aynı akış hızlarında karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting flow resistance.",
"description_tr":"Etkileyen varsayımları kaydedin: akış direnci.",
"check":"Compare simplified shapes at identical flow speeds in simulation.",
"check_tr":"Basitleştirilmiş şekilleri simülasyonda aynı akış hızlarında karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for flow resistance.",
"description_tr":"Özgün gözlemleri saklayın: akış direnci.",
"check":"Compare simplified shapes at identical flow speeds in simulation.",
"check_tr":"Basitleştirilmiş şekilleri simülasyonda aynı akış hızlarında karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying flow resistance.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: akış direnci.",
"check":"Compare simplified shapes at identical flow speeds in simulation.",
"check_tr":"Basitleştirilmiş şekilleri simülasyonda aynı akış hızlarında karşılaştır.",
"completed":False 
}
]
},
{
"project":"yakamoz",
"slug":"frame",
"title":"Frame design",
"title_tr":"Gövde tasarımı",
"subject":"structural deformation",
"subject_tr":"yapısal deformasyon",
"method":"Evaluate load cases before selecting frame geometry.",
"method_tr":"Gövde geometrisini seçmeden önce yük durumlarını değerlendir.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from structural deformation.",
"description_tr":"Şu konudan ne öğrenilebilir: yapısal deformasyon.",
"check":"Evaluate load cases before selecting frame geometry.",
"check_tr":"Gövde geometrisini seçmeden önce yük durumlarını değerlendir.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of structural deformation.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: yapısal deformasyon.",
"check":"Evaluate load cases before selecting frame geometry.",
"check_tr":"Gövde geometrisini seçmeden önce yük durumlarını değerlendir.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for structural deformation.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: yapısal deformasyon.",
"check":"Evaluate load cases before selecting frame geometry.",
"check_tr":"Gövde geometrisini seçmeden önce yük durumlarını değerlendir.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for structural deformation.",
"description_tr":"Kontrollü bir yöntem tanımlayın: yapısal deformasyon.",
"check":"Evaluate load cases before selecting frame geometry.",
"check_tr":"Gövde geometrisini seçmeden önce yük durumlarını değerlendir.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for structural deformation.",
"description_tr":"Bağımsız kontroller kullanın: yapısal deformasyon.",
"check":"Evaluate load cases before selecting frame geometry.",
"check_tr":"Gövde geometrisini seçmeden önce yük durumlarını değerlendir.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting structural deformation.",
"description_tr":"Etkileyen varsayımları kaydedin: yapısal deformasyon.",
"check":"Evaluate load cases before selecting frame geometry.",
"check_tr":"Gövde geometrisini seçmeden önce yük durumlarını değerlendir.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for structural deformation.",
"description_tr":"Özgün gözlemleri saklayın: yapısal deformasyon.",
"check":"Evaluate load cases before selecting frame geometry.",
"check_tr":"Gövde geometrisini seçmeden önce yük durumlarını değerlendir.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying structural deformation.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: yapısal deformasyon.",
"check":"Evaluate load cases before selecting frame geometry.",
"check_tr":"Gövde geometrisini seçmeden önce yük durumlarını değerlendir.",
"completed":False 
}
]
},
{
"project":"yakamoz",
"slug":"telemetry",
"title":"Telemetry",
"title_tr":"Telemetri",
"subject":"message latency and loss",
"subject_tr":"mesaj gecikmesi ve kaybı",
"method":"Measure communication reliability in a bench test.",
"method_tr":"Masaüstü testinde haberleşme güvenilirliğini ölç.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from message latency and loss.",
"description_tr":"Şu konudan ne öğrenilebilir: mesaj gecikmesi ve kaybı.",
"check":"Measure communication reliability in a bench test.",
"check_tr":"Masaüstü testinde haberleşme güvenilirliğini ölç.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of message latency and loss.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: mesaj gecikmesi ve kaybı.",
"check":"Measure communication reliability in a bench test.",
"check_tr":"Masaüstü testinde haberleşme güvenilirliğini ölç.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for message latency and loss.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: mesaj gecikmesi ve kaybı.",
"check":"Measure communication reliability in a bench test.",
"check_tr":"Masaüstü testinde haberleşme güvenilirliğini ölç.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for message latency and loss.",
"description_tr":"Kontrollü bir yöntem tanımlayın: mesaj gecikmesi ve kaybı.",
"check":"Measure communication reliability in a bench test.",
"check_tr":"Masaüstü testinde haberleşme güvenilirliğini ölç.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for message latency and loss.",
"description_tr":"Bağımsız kontroller kullanın: mesaj gecikmesi ve kaybı.",
"check":"Measure communication reliability in a bench test.",
"check_tr":"Masaüstü testinde haberleşme güvenilirliğini ölç.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting message latency and loss.",
"description_tr":"Etkileyen varsayımları kaydedin: mesaj gecikmesi ve kaybı.",
"check":"Measure communication reliability in a bench test.",
"check_tr":"Masaüstü testinde haberleşme güvenilirliğini ölç.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for message latency and loss.",
"description_tr":"Özgün gözlemleri saklayın: mesaj gecikmesi ve kaybı.",
"check":"Measure communication reliability in a bench test.",
"check_tr":"Masaüstü testinde haberleşme güvenilirliğini ölç.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying message latency and loss.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: mesaj gecikmesi ve kaybı.",
"check":"Measure communication reliability in a bench test.",
"check_tr":"Masaüstü testinde haberleşme güvenilirliğini ölç.",
"completed":False 
}
]
},
{
"project":"yakamoz",
"slug":"depth",
"title":"Depth measurement",
"title_tr":"Derinlik ölçümü",
"subject":"pressure sensor observations",
"subject_tr":"basınç sensörü gözlemleri",
"method":"Compare sensor readings with a known shallow-water reference.",
"method_tr":"Sensör okumalarını bilinen sığ su referansıyla karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from pressure sensor observations.",
"description_tr":"Şu konudan ne öğrenilebilir: basınç sensörü gözlemleri.",
"check":"Compare sensor readings with a known shallow-water reference.",
"check_tr":"Sensör okumalarını bilinen sığ su referansıyla karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of pressure sensor observations.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: basınç sensörü gözlemleri.",
"check":"Compare sensor readings with a known shallow-water reference.",
"check_tr":"Sensör okumalarını bilinen sığ su referansıyla karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for pressure sensor observations.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: basınç sensörü gözlemleri.",
"check":"Compare sensor readings with a known shallow-water reference.",
"check_tr":"Sensör okumalarını bilinen sığ su referansıyla karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for pressure sensor observations.",
"description_tr":"Kontrollü bir yöntem tanımlayın: basınç sensörü gözlemleri.",
"check":"Compare sensor readings with a known shallow-water reference.",
"check_tr":"Sensör okumalarını bilinen sığ su referansıyla karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for pressure sensor observations.",
"description_tr":"Bağımsız kontroller kullanın: basınç sensörü gözlemleri.",
"check":"Compare sensor readings with a known shallow-water reference.",
"check_tr":"Sensör okumalarını bilinen sığ su referansıyla karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting pressure sensor observations.",
"description_tr":"Etkileyen varsayımları kaydedin: basınç sensörü gözlemleri.",
"check":"Compare sensor readings with a known shallow-water reference.",
"check_tr":"Sensör okumalarını bilinen sığ su referansıyla karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for pressure sensor observations.",
"description_tr":"Özgün gözlemleri saklayın: basınç sensörü gözlemleri.",
"check":"Compare sensor readings with a known shallow-water reference.",
"check_tr":"Sensör okumalarını bilinen sığ su referansıyla karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying pressure sensor observations.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: basınç sensörü gözlemleri.",
"check":"Compare sensor readings with a known shallow-water reference.",
"check_tr":"Sensör okumalarını bilinen sığ su referansıyla karşılaştır.",
"completed":False 
}
]
},
{
"project":"yakamoz",
"slug":"lighting",
"title":"Lighting geometry",
"title_tr":"Aydınlatma geometrisi",
"subject":"light scattering",
"subject_tr":"ışık saçılması",
"method":"Compare illumination placement using the same test scene.",
"method_tr":"Aydınlatma konumlarını aynı test sahnesiyle karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from light scattering.",
"description_tr":"Şu konudan ne öğrenilebilir: ışık saçılması.",
"check":"Compare illumination placement using the same test scene.",
"check_tr":"Aydınlatma konumlarını aynı test sahnesiyle karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of light scattering.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: ışık saçılması.",
"check":"Compare illumination placement using the same test scene.",
"check_tr":"Aydınlatma konumlarını aynı test sahnesiyle karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for light scattering.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: ışık saçılması.",
"check":"Compare illumination placement using the same test scene.",
"check_tr":"Aydınlatma konumlarını aynı test sahnesiyle karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for light scattering.",
"description_tr":"Kontrollü bir yöntem tanımlayın: ışık saçılması.",
"check":"Compare illumination placement using the same test scene.",
"check_tr":"Aydınlatma konumlarını aynı test sahnesiyle karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for light scattering.",
"description_tr":"Bağımsız kontroller kullanın: ışık saçılması.",
"check":"Compare illumination placement using the same test scene.",
"check_tr":"Aydınlatma konumlarını aynı test sahnesiyle karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting light scattering.",
"description_tr":"Etkileyen varsayımları kaydedin: ışık saçılması.",
"check":"Compare illumination placement using the same test scene.",
"check_tr":"Aydınlatma konumlarını aynı test sahnesiyle karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for light scattering.",
"description_tr":"Özgün gözlemleri saklayın: ışık saçılması.",
"check":"Compare illumination placement using the same test scene.",
"check_tr":"Aydınlatma konumlarını aynı test sahnesiyle karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying light scattering.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: ışık saçılması.",
"check":"Compare illumination placement using the same test scene.",
"check_tr":"Aydınlatma konumlarını aynı test sahnesiyle karşılaştır.",
"completed":False 
}
]
},
{
"project":"roboserpentis",
"slug":"traction",
"title":"Surface traction",
"title_tr":"Yüzey tutuşu",
"subject":"contact friction",
"subject_tr":"temas sürtünmesi",
"method":"Compare motion on repeatable surface samples.",
"method_tr":"Tekrarlanabilir yüzey örneklerinde hareketi karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from contact friction.",
"description_tr":"Şu konudan ne öğrenilebilir: temas sürtünmesi.",
"check":"Compare motion on repeatable surface samples.",
"check_tr":"Tekrarlanabilir yüzey örneklerinde hareketi karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of contact friction.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: temas sürtünmesi.",
"check":"Compare motion on repeatable surface samples.",
"check_tr":"Tekrarlanabilir yüzey örneklerinde hareketi karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for contact friction.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: temas sürtünmesi.",
"check":"Compare motion on repeatable surface samples.",
"check_tr":"Tekrarlanabilir yüzey örneklerinde hareketi karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for contact friction.",
"description_tr":"Kontrollü bir yöntem tanımlayın: temas sürtünmesi.",
"check":"Compare motion on repeatable surface samples.",
"check_tr":"Tekrarlanabilir yüzey örneklerinde hareketi karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for contact friction.",
"description_tr":"Bağımsız kontroller kullanın: temas sürtünmesi.",
"check":"Compare motion on repeatable surface samples.",
"check_tr":"Tekrarlanabilir yüzey örneklerinde hareketi karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting contact friction.",
"description_tr":"Etkileyen varsayımları kaydedin: temas sürtünmesi.",
"check":"Compare motion on repeatable surface samples.",
"check_tr":"Tekrarlanabilir yüzey örneklerinde hareketi karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for contact friction.",
"description_tr":"Özgün gözlemleri saklayın: temas sürtünmesi.",
"check":"Compare motion on repeatable surface samples.",
"check_tr":"Tekrarlanabilir yüzey örneklerinde hareketi karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying contact friction.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: temas sürtünmesi.",
"check":"Compare motion on repeatable surface samples.",
"check_tr":"Tekrarlanabilir yüzey örneklerinde hareketi karşılaştır.",
"completed":False 
}
]
},
{
"project":"roboserpentis",
"slug":"communication",
"title":"Module communication",
"title_tr":"Modül haberleşmesi",
"subject":"message delivery reliability",
"subject_tr":"mesaj teslim güvenilirliği",
"method":"Simulate message loss and observe recovery behavior.",
"method_tr":"Mesaj kaybını simüle et ve toparlanma davranışını gözle.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from message delivery reliability.",
"description_tr":"Şu konudan ne öğrenilebilir: mesaj teslim güvenilirliği.",
"check":"Simulate message loss and observe recovery behavior.",
"check_tr":"Mesaj kaybını simüle et ve toparlanma davranışını gözle.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of message delivery reliability.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: mesaj teslim güvenilirliği.",
"check":"Simulate message loss and observe recovery behavior.",
"check_tr":"Mesaj kaybını simüle et ve toparlanma davranışını gözle.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for message delivery reliability.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: mesaj teslim güvenilirliği.",
"check":"Simulate message loss and observe recovery behavior.",
"check_tr":"Mesaj kaybını simüle et ve toparlanma davranışını gözle.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for message delivery reliability.",
"description_tr":"Kontrollü bir yöntem tanımlayın: mesaj teslim güvenilirliği.",
"check":"Simulate message loss and observe recovery behavior.",
"check_tr":"Mesaj kaybını simüle et ve toparlanma davranışını gözle.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for message delivery reliability.",
"description_tr":"Bağımsız kontroller kullanın: mesaj teslim güvenilirliği.",
"check":"Simulate message loss and observe recovery behavior.",
"check_tr":"Mesaj kaybını simüle et ve toparlanma davranışını gözle.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting message delivery reliability.",
"description_tr":"Etkileyen varsayımları kaydedin: mesaj teslim güvenilirliği.",
"check":"Simulate message loss and observe recovery behavior.",
"check_tr":"Mesaj kaybını simüle et ve toparlanma davranışını gözle.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for message delivery reliability.",
"description_tr":"Özgün gözlemleri saklayın: mesaj teslim güvenilirliği.",
"check":"Simulate message loss and observe recovery behavior.",
"check_tr":"Mesaj kaybını simüle et ve toparlanma davranışını gözle.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying message delivery reliability.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: mesaj teslim güvenilirliği.",
"check":"Simulate message loss and observe recovery behavior.",
"check_tr":"Mesaj kaybını simüle et ve toparlanma davranışını gözle.",
"completed":False 
}
]
},
{
"project":"roboserpentis",
"slug":"kinematics",
"title":"Forward kinematics",
"title_tr":"İleri kinematik",
"subject":"joint angles and endpoint position",
"subject_tr":"eklem açıları ve uç nokta konumu",
"method":"Compare calculated endpoints with CAD reference positions.",
"method_tr":"Hesaplanan uç noktaları CAD referans konumlarıyla karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from joint angles and endpoint position.",
"description_tr":"Şu konudan ne öğrenilebilir: eklem açıları ve uç nokta konumu.",
"check":"Compare calculated endpoints with CAD reference positions.",
"check_tr":"Hesaplanan uç noktaları CAD referans konumlarıyla karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of joint angles and endpoint position.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: eklem açıları ve uç nokta konumu.",
"check":"Compare calculated endpoints with CAD reference positions.",
"check_tr":"Hesaplanan uç noktaları CAD referans konumlarıyla karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for joint angles and endpoint position.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: eklem açıları ve uç nokta konumu.",
"check":"Compare calculated endpoints with CAD reference positions.",
"check_tr":"Hesaplanan uç noktaları CAD referans konumlarıyla karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for joint angles and endpoint position.",
"description_tr":"Kontrollü bir yöntem tanımlayın: eklem açıları ve uç nokta konumu.",
"check":"Compare calculated endpoints with CAD reference positions.",
"check_tr":"Hesaplanan uç noktaları CAD referans konumlarıyla karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for joint angles and endpoint position.",
"description_tr":"Bağımsız kontroller kullanın: eklem açıları ve uç nokta konumu.",
"check":"Compare calculated endpoints with CAD reference positions.",
"check_tr":"Hesaplanan uç noktaları CAD referans konumlarıyla karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting joint angles and endpoint position.",
"description_tr":"Etkileyen varsayımları kaydedin: eklem açıları ve uç nokta konumu.",
"check":"Compare calculated endpoints with CAD reference positions.",
"check_tr":"Hesaplanan uç noktaları CAD referans konumlarıyla karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for joint angles and endpoint position.",
"description_tr":"Özgün gözlemleri saklayın: eklem açıları ve uç nokta konumu.",
"check":"Compare calculated endpoints with CAD reference positions.",
"check_tr":"Hesaplanan uç noktaları CAD referans konumlarıyla karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying joint angles and endpoint position.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: eklem açıları ve uç nokta konumu.",
"check":"Compare calculated endpoints with CAD reference positions.",
"check_tr":"Hesaplanan uç noktaları CAD referans konumlarıyla karşılaştır.",
"completed":False 
}
]
},
{
"project":"roboserpentis",
"slug":"maintenance",
"title":"Serviceability",
"title_tr":"Bakım kolaylığı",
"subject":"module replacement steps",
"subject_tr":"modül değiştirme adımları",
"method":"Document the steps needed to inspect and replace a module.",
"method_tr":"Bir modülü incelemek ve değiştirmek için gereken adımları belgele.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from module replacement steps.",
"description_tr":"Şu konudan ne öğrenilebilir: modül değiştirme adımları.",
"check":"Document the steps needed to inspect and replace a module.",
"check_tr":"Bir modülü incelemek ve değiştirmek için gereken adımları belgele.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of module replacement steps.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: modül değiştirme adımları.",
"check":"Document the steps needed to inspect and replace a module.",
"check_tr":"Bir modülü incelemek ve değiştirmek için gereken adımları belgele.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for module replacement steps.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: modül değiştirme adımları.",
"check":"Document the steps needed to inspect and replace a module.",
"check_tr":"Bir modülü incelemek ve değiştirmek için gereken adımları belgele.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for module replacement steps.",
"description_tr":"Kontrollü bir yöntem tanımlayın: modül değiştirme adımları.",
"check":"Document the steps needed to inspect and replace a module.",
"check_tr":"Bir modülü incelemek ve değiştirmek için gereken adımları belgele.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for module replacement steps.",
"description_tr":"Bağımsız kontroller kullanın: modül değiştirme adımları.",
"check":"Document the steps needed to inspect and replace a module.",
"check_tr":"Bir modülü incelemek ve değiştirmek için gereken adımları belgele.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting module replacement steps.",
"description_tr":"Etkileyen varsayımları kaydedin: modül değiştirme adımları.",
"check":"Document the steps needed to inspect and replace a module.",
"check_tr":"Bir modülü incelemek ve değiştirmek için gereken adımları belgele.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for module replacement steps.",
"description_tr":"Özgün gözlemleri saklayın: modül değiştirme adımları.",
"check":"Document the steps needed to inspect and replace a module.",
"check_tr":"Bir modülü incelemek ve değiştirmek için gereken adımları belgele.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying module replacement steps.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: modül değiştirme adımları.",
"check":"Document the steps needed to inspect and replace a module.",
"check_tr":"Bir modülü incelemek ve değiştirmek için gereken adımları belgele.",
"completed":False 
}
]
},
{
"project":"roboserpentis",
"slug":"thermal",
"title":"Thermal observations",
"title_tr":"Isıl gözlemler",
"subject":"component temperature",
"subject_tr":"bileşen sıcaklığı",
"method":"Compare temperature trends under controlled rated loads.",
"method_tr":"Kontrollü nominal yükler altında sıcaklık eğilimlerini karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from component temperature.",
"description_tr":"Şu konudan ne öğrenilebilir: bileşen sıcaklığı.",
"check":"Compare temperature trends under controlled rated loads.",
"check_tr":"Kontrollü nominal yükler altında sıcaklık eğilimlerini karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of component temperature.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: bileşen sıcaklığı.",
"check":"Compare temperature trends under controlled rated loads.",
"check_tr":"Kontrollü nominal yükler altında sıcaklık eğilimlerini karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for component temperature.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: bileşen sıcaklığı.",
"check":"Compare temperature trends under controlled rated loads.",
"check_tr":"Kontrollü nominal yükler altında sıcaklık eğilimlerini karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for component temperature.",
"description_tr":"Kontrollü bir yöntem tanımlayın: bileşen sıcaklığı.",
"check":"Compare temperature trends under controlled rated loads.",
"check_tr":"Kontrollü nominal yükler altında sıcaklık eğilimlerini karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for component temperature.",
"description_tr":"Bağımsız kontroller kullanın: bileşen sıcaklığı.",
"check":"Compare temperature trends under controlled rated loads.",
"check_tr":"Kontrollü nominal yükler altında sıcaklık eğilimlerini karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting component temperature.",
"description_tr":"Etkileyen varsayımları kaydedin: bileşen sıcaklığı.",
"check":"Compare temperature trends under controlled rated loads.",
"check_tr":"Kontrollü nominal yükler altında sıcaklık eğilimlerini karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for component temperature.",
"description_tr":"Özgün gözlemleri saklayın: bileşen sıcaklığı.",
"check":"Compare temperature trends under controlled rated loads.",
"check_tr":"Kontrollü nominal yükler altında sıcaklık eğilimlerini karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying component temperature.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: bileşen sıcaklığı.",
"check":"Compare temperature trends under controlled rated loads.",
"check_tr":"Kontrollü nominal yükler altında sıcaklık eğilimlerini karşılaştır.",
"completed":False 
}
]
},
{
"project":"binarylab",
"slug":"energy",
"title":"Orbital energy",
"title_tr":"Yörünge enerjisi",
"subject":"kinetic and potential energy",
"subject_tr":"kinetik ve potansiyel enerji",
"method":"Monitor total energy in an isolated numerical model.",
"method_tr":"Yalıtılmış sayısal modelde toplam enerjiyi izle.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from kinetic and potential energy.",
"description_tr":"Şu konudan ne öğrenilebilir: kinetik ve potansiyel enerji.",
"check":"Monitor total energy in an isolated numerical model.",
"check_tr":"Yalıtılmış sayısal modelde toplam enerjiyi izle.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of kinetic and potential energy.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: kinetik ve potansiyel enerji.",
"check":"Monitor total energy in an isolated numerical model.",
"check_tr":"Yalıtılmış sayısal modelde toplam enerjiyi izle.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for kinetic and potential energy.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: kinetik ve potansiyel enerji.",
"check":"Monitor total energy in an isolated numerical model.",
"check_tr":"Yalıtılmış sayısal modelde toplam enerjiyi izle.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for kinetic and potential energy.",
"description_tr":"Kontrollü bir yöntem tanımlayın: kinetik ve potansiyel enerji.",
"check":"Monitor total energy in an isolated numerical model.",
"check_tr":"Yalıtılmış sayısal modelde toplam enerjiyi izle.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for kinetic and potential energy.",
"description_tr":"Bağımsız kontroller kullanın: kinetik ve potansiyel enerji.",
"check":"Monitor total energy in an isolated numerical model.",
"check_tr":"Yalıtılmış sayısal modelde toplam enerjiyi izle.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting kinetic and potential energy.",
"description_tr":"Etkileyen varsayımları kaydedin: kinetik ve potansiyel enerji.",
"check":"Monitor total energy in an isolated numerical model.",
"check_tr":"Yalıtılmış sayısal modelde toplam enerjiyi izle.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for kinetic and potential energy.",
"description_tr":"Özgün gözlemleri saklayın: kinetik ve potansiyel enerji.",
"check":"Monitor total energy in an isolated numerical model.",
"check_tr":"Yalıtılmış sayısal modelde toplam enerjiyi izle.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying kinetic and potential energy.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: kinetik ve potansiyel enerji.",
"check":"Monitor total energy in an isolated numerical model.",
"check_tr":"Yalıtılmış sayısal modelde toplam enerjiyi izle.",
"completed":False 
}
]
},
{
"project":"binarylab",
"slug":"momentum",
"title":"Angular momentum",
"title_tr":"Açısal momentum",
"subject":"angular momentum conservation",
"subject_tr":"açısal momentum korunumu",
"method":"Compare angular momentum before and after integration steps.",
"method_tr":"İntegrasyon adımlarından önce ve sonra açısal momentumu karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from angular momentum conservation.",
"description_tr":"Şu konudan ne öğrenilebilir: açısal momentum korunumu.",
"check":"Compare angular momentum before and after integration steps.",
"check_tr":"İntegrasyon adımlarından önce ve sonra açısal momentumu karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of angular momentum conservation.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: açısal momentum korunumu.",
"check":"Compare angular momentum before and after integration steps.",
"check_tr":"İntegrasyon adımlarından önce ve sonra açısal momentumu karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for angular momentum conservation.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: açısal momentum korunumu.",
"check":"Compare angular momentum before and after integration steps.",
"check_tr":"İntegrasyon adımlarından önce ve sonra açısal momentumu karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for angular momentum conservation.",
"description_tr":"Kontrollü bir yöntem tanımlayın: açısal momentum korunumu.",
"check":"Compare angular momentum before and after integration steps.",
"check_tr":"İntegrasyon adımlarından önce ve sonra açısal momentumu karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for angular momentum conservation.",
"description_tr":"Bağımsız kontroller kullanın: açısal momentum korunumu.",
"check":"Compare angular momentum before and after integration steps.",
"check_tr":"İntegrasyon adımlarından önce ve sonra açısal momentumu karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting angular momentum conservation.",
"description_tr":"Etkileyen varsayımları kaydedin: açısal momentum korunumu.",
"check":"Compare angular momentum before and after integration steps.",
"check_tr":"İntegrasyon adımlarından önce ve sonra açısal momentumu karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for angular momentum conservation.",
"description_tr":"Özgün gözlemleri saklayın: açısal momentum korunumu.",
"check":"Compare angular momentum before and after integration steps.",
"check_tr":"İntegrasyon adımlarından önce ve sonra açısal momentumu karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying angular momentum conservation.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: açısal momentum korunumu.",
"check":"Compare angular momentum before and after integration steps.",
"check_tr":"İntegrasyon adımlarından önce ve sonra açısal momentumu karşılaştır.",
"completed":False 
}
]
},
{
"project":"binarylab",
"slug":"period",
"title":"Orbital period",
"title_tr":"Yörünge periyodu",
"subject":"orbital period estimates",
"subject_tr":"yörünge periyodu tahminleri",
"method":"Compare measured model periods with Keplerian predictions.",
"method_tr":"Ölçülen model periyotlarını Kepler tahminleriyle karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from orbital period estimates.",
"description_tr":"Şu konudan ne öğrenilebilir: yörünge periyodu tahminleri.",
"check":"Compare measured model periods with Keplerian predictions.",
"check_tr":"Ölçülen model periyotlarını Kepler tahminleriyle karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of orbital period estimates.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: yörünge periyodu tahminleri.",
"check":"Compare measured model periods with Keplerian predictions.",
"check_tr":"Ölçülen model periyotlarını Kepler tahminleriyle karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for orbital period estimates.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: yörünge periyodu tahminleri.",
"check":"Compare measured model periods with Keplerian predictions.",
"check_tr":"Ölçülen model periyotlarını Kepler tahminleriyle karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for orbital period estimates.",
"description_tr":"Kontrollü bir yöntem tanımlayın: yörünge periyodu tahminleri.",
"check":"Compare measured model periods with Keplerian predictions.",
"check_tr":"Ölçülen model periyotlarını Kepler tahminleriyle karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for orbital period estimates.",
"description_tr":"Bağımsız kontroller kullanın: yörünge periyodu tahminleri.",
"check":"Compare measured model periods with Keplerian predictions.",
"check_tr":"Ölçülen model periyotlarını Kepler tahminleriyle karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting orbital period estimates.",
"description_tr":"Etkileyen varsayımları kaydedin: yörünge periyodu tahminleri.",
"check":"Compare measured model periods with Keplerian predictions.",
"check_tr":"Ölçülen model periyotlarını Kepler tahminleriyle karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for orbital period estimates.",
"description_tr":"Özgün gözlemleri saklayın: yörünge periyodu tahminleri.",
"check":"Compare measured model periods with Keplerian predictions.",
"check_tr":"Ölçülen model periyotlarını Kepler tahminleriyle karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying orbital period estimates.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: yörünge periyodu tahminleri.",
"check":"Compare measured model periods with Keplerian predictions.",
"check_tr":"Ölçülen model periyotlarını Kepler tahminleriyle karşılaştır.",
"completed":False 
}
]
},
{
"project":"binarylab",
"slug":"projection",
"title":"Viewing geometry",
"title_tr":"Görüş geometrisi",
"subject":"projected orbital inclination",
"subject_tr":"izdüşümsel yörünge eğimi",
"method":"Compare apparent trajectories at different viewing angles.",
"method_tr":"Farklı görüş açılarındaki görünür yörüngeleri karşılaştır.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from projected orbital inclination.",
"description_tr":"Şu konudan ne öğrenilebilir: izdüşümsel yörünge eğimi.",
"check":"Compare apparent trajectories at different viewing angles.",
"check_tr":"Farklı görüş açılarındaki görünür yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of projected orbital inclination.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: izdüşümsel yörünge eğimi.",
"check":"Compare apparent trajectories at different viewing angles.",
"check_tr":"Farklı görüş açılarındaki görünür yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for projected orbital inclination.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: izdüşümsel yörünge eğimi.",
"check":"Compare apparent trajectories at different viewing angles.",
"check_tr":"Farklı görüş açılarındaki görünür yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for projected orbital inclination.",
"description_tr":"Kontrollü bir yöntem tanımlayın: izdüşümsel yörünge eğimi.",
"check":"Compare apparent trajectories at different viewing angles.",
"check_tr":"Farklı görüş açılarındaki görünür yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for projected orbital inclination.",
"description_tr":"Bağımsız kontroller kullanın: izdüşümsel yörünge eğimi.",
"check":"Compare apparent trajectories at different viewing angles.",
"check_tr":"Farklı görüş açılarındaki görünür yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting projected orbital inclination.",
"description_tr":"Etkileyen varsayımları kaydedin: izdüşümsel yörünge eğimi.",
"check":"Compare apparent trajectories at different viewing angles.",
"check_tr":"Farklı görüş açılarındaki görünür yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for projected orbital inclination.",
"description_tr":"Özgün gözlemleri saklayın: izdüşümsel yörünge eğimi.",
"check":"Compare apparent trajectories at different viewing angles.",
"check_tr":"Farklı görüş açılarındaki görünür yörüngeleri karşılaştır.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying projected orbital inclination.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: izdüşümsel yörünge eğimi.",
"check":"Compare apparent trajectories at different viewing angles.",
"check_tr":"Farklı görüş açılarındaki görünür yörüngeleri karşılaştır.",
"completed":False 
}
]
},
{
"project":"binarylab",
"slug":"convergence",
"title":"Convergence",
"title_tr":"Yakınsama",
"subject":"numerical convergence error",
"subject_tr":"sayısal yakınsama hatası",
"method":"Repeat a numerical experiment with progressively smaller time steps.",
"method_tr":"Sayısal deneyi giderek küçülen zaman adımlarıyla tekrarla.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from numerical convergence error.",
"description_tr":"Şu konudan ne öğrenilebilir: sayısal yakınsama hatası.",
"check":"Repeat a numerical experiment with progressively smaller time steps.",
"check_tr":"Sayısal deneyi giderek küçülen zaman adımlarıyla tekrarla.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of numerical convergence error.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: sayısal yakınsama hatası.",
"check":"Repeat a numerical experiment with progressively smaller time steps.",
"check_tr":"Sayısal deneyi giderek küçülen zaman adımlarıyla tekrarla.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for numerical convergence error.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: sayısal yakınsama hatası.",
"check":"Repeat a numerical experiment with progressively smaller time steps.",
"check_tr":"Sayısal deneyi giderek küçülen zaman adımlarıyla tekrarla.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for numerical convergence error.",
"description_tr":"Kontrollü bir yöntem tanımlayın: sayısal yakınsama hatası.",
"check":"Repeat a numerical experiment with progressively smaller time steps.",
"check_tr":"Sayısal deneyi giderek küçülen zaman adımlarıyla tekrarla.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for numerical convergence error.",
"description_tr":"Bağımsız kontroller kullanın: sayısal yakınsama hatası.",
"check":"Repeat a numerical experiment with progressively smaller time steps.",
"check_tr":"Sayısal deneyi giderek küçülen zaman adımlarıyla tekrarla.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting numerical convergence error.",
"description_tr":"Etkileyen varsayımları kaydedin: sayısal yakınsama hatası.",
"check":"Repeat a numerical experiment with progressively smaller time steps.",
"check_tr":"Sayısal deneyi giderek küçülen zaman adımlarıyla tekrarla.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for numerical convergence error.",
"description_tr":"Özgün gözlemleri saklayın: sayısal yakınsama hatası.",
"check":"Repeat a numerical experiment with progressively smaller time steps.",
"check_tr":"Sayısal deneyi giderek küçülen zaman adımlarıyla tekrarla.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying numerical convergence error.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: sayısal yakınsama hatası.",
"check":"Repeat a numerical experiment with progressively smaller time steps.",
"check_tr":"Sayısal deneyi giderek küçülen zaman adımlarıyla tekrarla.",
"completed":False 
}
]
},
{
"project":"binarylab",
"slug":"initial",
"title":"Initial conditions",
"title_tr":"Başlangıç koşulları",
"subject":"initial position and velocity",
"subject_tr":"başlangıç konumu ve hızı",
"method":"Document initial conditions before comparing simulation results.",
"method_tr":"Simülasyon sonuçlarını karşılaştırmadan önce başlangıç koşullarını belgele.",
"status":"Proposed study",
"status_tr":"Önerilen çalışma",
"sections":[
{
"id":"question",
"title":"Research question",
"title_tr":"Araştırma sorusu",
"description":"What can be learned from initial position and velocity.",
"description_tr":"Şu konudan ne öğrenilebilir: başlangıç konumu ve hızı.",
"check":"Document initial conditions before comparing simulation results.",
"check_tr":"Simülasyon sonuçlarını karşılaştırmadan önce başlangıç koşullarını belgele.",
"completed":False 
},
{
"id":"input",
"title":"Inputs",
"title_tr":"Girdiler",
"description":"Document the source and units of initial position and velocity.",
"description_tr":"Kaynağını ve birimlerini belgeleyin: başlangıç konumu ve hızı.",
"check":"Document initial conditions before comparing simulation results.",
"check_tr":"Simülasyon sonuçlarını karşılaştırmadan önce başlangıç koşullarını belgele.",
"completed":False 
},
{
"id":"baseline",
"title":"Baseline",
"title_tr":"Referans",
"description":"Establish a reproducible reference for initial position and velocity.",
"description_tr":"Tekrarlanabilir bir referans oluşturun: başlangıç konumu ve hızı.",
"check":"Document initial conditions before comparing simulation results.",
"check_tr":"Simülasyon sonuçlarını karşılaştırmadan önce başlangıç koşullarını belgele.",
"completed":False 
},
{
"id":"method",
"title":"Method",
"title_tr":"Yöntem",
"description":"Define a controlled procedure for initial position and velocity.",
"description_tr":"Kontrollü bir yöntem tanımlayın: başlangıç konumu ve hızı.",
"check":"Document initial conditions before comparing simulation results.",
"check_tr":"Simülasyon sonuçlarını karşılaştırmadan önce başlangıç koşullarını belgele.",
"completed":False 
},
{
"id":"validation",
"title":"Validation",
"title_tr":"Doğrulama",
"description":"Use independent checks for initial position and velocity.",
"description_tr":"Bağımsız kontroller kullanın: başlangıç konumu ve hızı.",
"check":"Document initial conditions before comparing simulation results.",
"check_tr":"Simülasyon sonuçlarını karşılaştırmadan önce başlangıç koşullarını belgele.",
"completed":False 
},
{
"id":"limitations",
"title":"Limitations",
"title_tr":"Sınırlamalar",
"description":"Record assumptions affecting initial position and velocity.",
"description_tr":"Etkileyen varsayımları kaydedin: başlangıç konumu ve hızı.",
"check":"Document initial conditions before comparing simulation results.",
"check_tr":"Simülasyon sonuçlarını karşılaştırmadan önce başlangıç koşullarını belgele.",
"completed":False 
},
{
"id":"evidence",
"title":"Evidence",
"title_tr":"Kanıt",
"description":"Retain original observations for initial position and velocity.",
"description_tr":"Özgün gözlemleri saklayın: başlangıç konumu ve hızı.",
"check":"Document initial conditions before comparing simulation results.",
"check_tr":"Simülasyon sonuçlarını karşılaştırmadan önce başlangıç koşullarını belgele.",
"completed":False 
},
{
"id":"next",
"title":"Next experiment",
"title_tr":"Sonraki deney",
"description":"Change one variable at a time when studying initial position and velocity.",
"description_tr":"İncelerken bir seferde tek değişkeni değiştirin: başlangıç konumu ve hızı.",
"check":"Document initial conditions before comparing simulation results.",
"check_tr":"Simülasyon sonuçlarını karşılaştırmadan önce başlangıç koşullarını belgele.",
"completed":False 
}
]
}
]

from functools import lru_cache 
from argparse import ArgumentParser 
from datetime import date 
from urllib .parse import quote 
import math 

CSS +='''
.archive-nav { display:flex; flex-wrap:wrap; gap:12px; margin:32px 0; }
.archive-nav a { border:1px solid var(--line); padding:12px 18px; }
.study-list { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:0 32px; }
.study-entry { border-top:1px solid var(--line); padding:25px 0; }
.study-entry h3 { margin:10px 0; }
.study-entry p { color:var(--muted); }
.study-entry a { display:inline-block; margin-top:14px; }
.study-step { display:grid; grid-template-columns:70px 1fr 1fr; gap:24px; padding:28px 0; border-top:1px solid var(--line); }
.study-step p { color:var(--muted); }
.study-step label { display:flex; align-items:center; gap:10px; margin-top:12px; font-size:13px; }
.study-step input { accent-color:var(--accent); }
.lab-controls { display:grid; grid-template-columns:1fr 1fr; gap:24px; padding:24px 0; }
.lab-controls label { display:grid; gap:8px; }
.lab-controls input { width:100%; accent-color:var(--accent); }
.lab-result { font-size:clamp(48px,8vw,100px); letter-spacing:-.06em; line-height:1; padding:24px 0; }
.lab-plot { width:100%; max-width:800px; background:var(--panel); border:1px solid var(--line); }
.archive-tools { display:flex; gap:12px; flex-wrap:wrap; margin:24px 0; }
.archive-tools input,.archive-tools select { background:var(--bg); color:var(--fg); border:1px solid var(--line); padding:12px; font:inherit; }
.reading-progress { position:fixed; top:0; left:0; height:3px; background:var(--accent); z-index:100; width:0; }
@media(max-width:700px){ .study-list,.study-step,.lab-controls {grid-template-columns:1fr;} }
'''
JS +='''
const studySearch=document.querySelector('#study-search');
const studyCategory=document.querySelector('#study-category');
function filterStudies(){
 let count=0;
 document.querySelectorAll('.study-entry').forEach(el=>{
  const match=(!studySearch||el.dataset.search.toLowerCase().includes(studySearch.value.toLowerCase()))&&(!studyCategory||!studyCategory.value||el.dataset.project===studyCategory.value);
  el.hidden=!match;
  if(match)count++;
 });
 const output=document.querySelector('#study-count');
 if(output)output.textContent=count;
}
if(studySearch)studySearch.addEventListener('input',filterStudies);
if(studyCategory)studyCategory.addEventListener('change',filterStudies);
if(studySearch)filterStudies();
document.querySelectorAll('[data-check]').forEach(el=>{
 const key='portfolio-study-'+el.dataset.check;
 try{el.checked=localStorage.getItem(key)==='1';}catch(e){}
 el.addEventListener('change',()=>{try{localStorage.setItem(key,el.checked?'1':'0');}catch(e){}});
});
const progress=document.createElement('div');
progress.className='reading-progress';
progress.setAttribute('aria-hidden','true');
document.body.append(progress);
function updateProgress(){const max=document.documentElement.scrollHeight-innerHeight;progress.style.width=(max>0?scrollY/max*100:0)+'%';}
addEventListener('scroll',updateProgress,{passive:true});
updateProgress();
const nir=document.querySelector('#nir');
const red=document.querySelector('#red');
function ndvi(){
 const a=Number(nir.value),b=Number(red.value);
 document.querySelector('#nir-value').textContent=a.toFixed(2);
 document.querySelector('#red-value').textContent=b.toFixed(2);
 document.querySelector('#ndvi-result').textContent=a+b===0?'—':((a-b)/(a+b)).toFixed(3);
}
if(nir){nir.addEventListener('input',ndvi);red.addEventListener('input',ndvi);ndvi();}
const ratio=document.querySelector('#mass-ratio');
function orbit(){
 const q=Number(ratio.value),r1=250*q/(1+q),r2=250/(1+q);
 document.querySelector('#ratio-value').textContent=q.toFixed(2);
 for(const [id,r] of [['orbit-one',r1],['orbit-two',r2]])document.querySelector('#'+id).setAttribute('r',r);
 document.querySelector('#star-one').setAttribute('cx',300-r1);
 document.querySelector('#star-two').setAttribute('cx',300+r2);
}
if(ratio){ratio.addEventListener('input',orbit);orbit();}
'''

def archive_links ():
    return '<div class="archive-nav">'+''.join (
    f'<a href="{url }">{bi (en ,tr )} ↗</a>'
    for url ,en ,tr in [
    ('/research','Research archive','Araştırma arşivi'),
    ('/lab','Interactive experiments','Etkileşimli deneyler'),
    ('/about','Full profile','Ayrıntılı profil'),
    ('/projects','Project index','Proje dizini'),
    ])+'</div>'

def study_card (r ):
    return f'''<article class="study-entry" data-project="{e (r ['project'])}" data-search="{e (' '.join ([r ['title'],r ['title_tr'],r ['subject'],r ['subject_tr']]))}">
    <div class="meta">{e (r ['project'])} / {bi (r ['status'],r ['status_tr'])}</div>
    <h3>{bi (r ['title'],r ['title_tr'])}</h3>
    <p>{bi (r ['method'],r ['method_tr'])}</p>
    <a class="link" href="/research/{e (r ['slug'])}">{bi ('Open study plan','Çalışma planını aç')} ↗</a></article>'''

def research_index ():
    options =''.join (f'<option value="{e (p ["id"])}">{e (p ["name"])}</option>'for p in PROJECTS )
    return shell ('Research — '+NAME ,f'''<section>{label ('Research library','Araştırma kütüphanesi')}
    <h2>{bi ('Questions worth exploring.','Araştırmaya değer sorular.')}</h2>
    <p class="lead">{bi ('Proposed technical studies, not published findings.','Önerilen teknik çalışmalar; yayımlanmış bulgular değildir.')}</p>
    <div class="archive-tools"><input id="study-search" type="search" aria-label="Search studies" placeholder="Search / Ara"><select id="study-category" aria-label="Project"><option value="">All / Tümü</option>{options }</select><span id="study-count" aria-live="polite"></span></div>
    <div class="study-list">{''.join (study_card (r )for r in RESEARCH )}</div>{archive_links ()}</section>''')

def study_page (r ):
    steps =[]
    for i ,step in enumerate (r ['sections'],1 ):
        steps .append (f'''<div class="study-step"><span class="meta">{i :02}</span><div><h3>{bi (step ['title'],step ['title_tr'])}</h3><p>{bi (step ['description'],step ['description_tr'])}</p></div><div><p>{bi (step ['check'],step ['check_tr'])}</p><label><input type="checkbox" data-check="{e (r ['slug']+'-'+step ['id'])}" {'checked'if step ['completed']else ''}>{bi ('Reviewed locally','Yerel olarak incelendi')}</label></div></div>''')
    return shell (r ['title']+' — '+NAME ,f'''<article class="detail"><a class="link" href="/research">← {bi ('Research archive','Araştırma arşivi')}</a><section>{label (r ['status'],r ['status_tr'])}<h1>{bi (r ['title'],r ['title_tr'])}</h1><p class="lead">{bi (r ['method'],r ['method_tr'])}</p></section><section><h2>{bi ('Study protocol','Çalışma protokolü')}</h2>{''.join (steps )}</section><section><p>{bi ('Checklist progress is stored in this browser only. No experimental outcome is claimed.','Kontrol listesi yalnızca bu tarayıcıda saklanır. Deney sonucu iddia edilmez.')}</p><a class="link" href="/projects/{e (r ['project'])}">{bi ('Related project','İlgili proje')} ↗</a>{archive_links ()}</section></article>''')

def lab_page ():
    return shell ('Interactive lab — '+NAME ,f'''<section>{label ('Interactive lab','Etkileşimli laboratuvar')}<h2>{bi ('Models, not measurements.','Model, ölçüm değil.')}</h2><p class="lead">{bi ('Explore simplified concepts with editable parameters.','Basitleştirilmiş kavramları değiştirilebilir parametrelerle keşfet.')}</p></section>
    <section><h2>01 / NDVI</h2><p>{bi ('Normalized difference vegetation index: (NIR − Red) / (NIR + Red). These are synthetic reflectance values, not field observations.','Normalize fark bitki indeksi: (NIR − Red) / (NIR + Red). Bunlar sentetik yansıma değerleridir, saha gözlemi değildir.')}</p><div class="lab-controls"><label>NIR <output id="nir-value"></output><input id="nir" type="range" min="0" max="1" step="0.01" value="0.7"></label><label>Red <output id="red-value"></output><input id="red" type="range" min="0" max="1" step="0.01" value="0.2"></label></div><div id="ndvi-result" class="lab-result" aria-live="polite"></div><p>{bi ('The index alone cannot diagnose crop health.','İndeks tek başına bitki sağlığını teşhis edemez.')}</p></section>
    <section><h2>{bi ('02 / Binary star geometry','02 / Çift yıldız geometrisi')}</h2><p>{bi ('Illustrative circular orbit geometry around a shared barycenter; not a time-integrated simulation.','Ortak kütle merkezi çevresinde temsili dairesel yörünge geometrisi; zaman integrasyonlu simülasyon değildir.')}</p><div class="lab-controls"><label>{bi ('Mass ratio m₂/m₁','Kütle oranı m₂/m₁')} <output id="ratio-value"></output><input id="mass-ratio" type="range" min="0.1" max="10" step="0.1" value="1"></label></div><svg class="lab-plot" viewBox="0 0 600 550" role="img" aria-label="Barycentric orbital geometry"><g stroke="currentColor" fill="none" opacity=".5"><circle id="orbit-one" cx="300" cy="275" r="125"/><circle id="orbit-two" cx="300" cy="275" r="125"/></g><circle cx="300" cy="275" r="4" fill="currentColor"/><circle id="star-one" cx="175" cy="275" r="12" fill="#e9b670"/><circle id="star-two" cx="425" cy="275" r="10" fill="#a6cfff"/></svg></section>{archive_links ()}''')

def about_page ():
    return shell ('About — '+NAME ,f'''<section>{label ('Personal profile','Kişisel profil')}<h1>{e (NAME )}</h1><p class="lead">{bi ('Student, independent builder and engineering enthusiast.','Öğrenci, bağımsız geliştirici ve mühendislik meraklısı.')}</p></section><section class="split"><h2>{bi ('Learning by building.','Üreterek öğrenmek.')}</h2><div class="copy"><p>{bi ('My interests connect robotics, software, science and technology. I aim to develop practical systems and document how they evolve.','İlgi alanlarım robotik, yazılım, bilim ve teknolojiyi birleştiriyor. Uygulanabilir sistemler geliştirmeyi ve gelişimlerini belgelemeyi amaçlıyorum.')}</p><p>{bi ('I am interested in international collaboration and ambitious engineering problems.','Uluslararası iş birlikleri ve zorlu mühendislik problemleriyle ilgileniyorum.')}</p></div></section>{archive_links ()}''')

def projects_index ():
    return shell ('Projects — '+NAME ,f'''<section>{label ('Project index','Proje dizini')}<h2>{bi ('Selected work.','Seçili çalışmalar.')}</h2><div class="projects">{''.join (f'<article class="project"><a class="visual" href="/projects/{e (p ["id"])}">{art (p ,i )}</a><div class="project-info"><h3>{e (p ["name"])}</h3><p>{bi (p ["en"],p ["tr"])}</p><a class="link" href="/projects/{e (p ["id"])}">{bi ("Explore","İncele")} ↗</a></div></article>'for i ,p in enumerate (PROJECTS ))}</div>{archive_links ()}</section>''')

original_home =home 
original_detail =detail 

def home ():
    return original_home ().replace ('</main>',archive_links ()+'</main>')

def detail (p ,i ):
    related =[r for r in RESEARCH if r ['project']==p ['id']]
    content =f'<section><h2>{bi ("Related research plans","İlgili araştırma planları")}</h2><div class="study-list">'+''.join (study_card (r )for r in related )+'</div>'+archive_links ()+'</section>'
    return original_detail (p ,i ).replace ('</main>',content +'</main>')

@lru_cache (maxsize =1 )
def pages ():
    result ={'/':home (),'/projects':projects_index (),'/about':about_page (),'/research':research_index (),'/lab':lab_page ()}
    result .update ({'/projects/'+p ['id']:detail (p ,i )for i ,p in enumerate (PROJECTS )})
    result .update ({'/research/'+r ['slug']:study_page (r )for r in RESEARCH })
    return result 

def main ():
    parser =ArgumentParser (description ='Single-file engineering portfolio')
    parser .add_argument ('--port',type =int ,default =8000 )
    parser .add_argument ('--export',action ='store_true')
    parser .add_argument ('--base',type =str ,default ='',help ='Base path prefix (e.g. /website)')
    parser .add_argument ('--check',action ='store_true')
    args =parser .parse_args ()
    if args .check :
        assert len (pages ())==len (RESEARCH )+len (PROJECTS )+5 
        assert all ('<!doctype html>'in page for page in pages ().values ())
        print (f'Validated {len (pages ())} generated pages.')
    elif args .export :
        export (args .base )
    else :
        print (f'Portfolio: http://127.0.0.1:{args .port }')
        try :
            ThreadingHTTPServer (('127.0.0.1',args .port ),Handler ).serve_forever ()
        except KeyboardInterrupt :
            print ('Stopped.')

if __name__ =='__main__':
    main ()