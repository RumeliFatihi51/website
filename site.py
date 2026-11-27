"""Single-file portfolio. Python 3.10+. Run: python portfolio.py
Optional static export: python portfolio.py --export
Edit the CONTENT section below. No third-party packages required.
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from html import escape
from urllib.parse import urlsplit
import json
import sys
from pathlib import Path

# ==================== CONTENT / İÇERİK ====================
NAME = 'Eymen Güler'
EMAIL = ''  # Your public email
GITHUB = ''  # Full https:// URL
LINKEDIN = ''
PROJECTS = [
    dict(id='agromax', name='AgroMax', category='AgriTech / Remote sensing', color='#b8d69c',
         en='Intelligent field monitoring through satellite drones and data analysis.',
         tr='Uydu görüntüleri, drone ve veri analiziyle akıllı tarla takibi.',
         status='In development', status_tr='Geliştirme aşamasında',
         problem='Agricultural decisions require timely, spatially detailed information about crop health and water conditions.',
         problem_tr='Tarımsal kararlar bitki sağlığı ve su durumuna ilişkin güncel, konumsal bilgi gerektirir.',
         approach='AgroMax aims to combine vegetation indices, satellite imagery and UAV observations. TerraOS is a planned module for 3D inspection, historical comparison and mission planning.',
         approach_tr='AgroMax bitki indekslerini, uydu görüntülerini ve İHA gözlemlerini birleştirmeyi hedefler. TerraOS, üç boyutlu inceleme, geçmiş karşılaştırması ve görev planlama için planlanan modüldür.',
         tech='Satellite imagery · NDVI · UAV · AI · Geospatial analytics', image=''),
    dict(id='yakamoz', name='Yakamoz ROV', category='Robotics / Underwater systems', color='#8dbbc9',
         en='Exploring underwater robotics, mechanical design and remote control.', tr='Su altı robotiği, mekanik tasarım ve uzaktan kontrol üzerine çalışmalar.',
         status='Project profile', status_tr='Proje profili',
         problem='Underwater exploration requires adaptable mechanical and control systems.', problem_tr='Su altı keşfi uyarlanabilir mekanik ve kontrol sistemleri gerektirir.',
         approach='The project explores remotely operated platforms, stability, modularity and practical prototyping.', approach_tr='Proje uzaktan kumandalı platformlar, denge, modülerlik ve prototipleme üzerine odaklanır.',
         tech='Mechanical design · Electronics · Control', image=''),
    dict(id='roboserpentis', name='RoboSerpentis', category='Robotics / Modular systems', color='#d1b597',
         en='A modular robotics concept exploring movement and search-and-rescue applications.', tr='Hareket ve arama kurtarma uygulamalarına odaklanan modüler robotik konsepti.',
         status='Concept', status_tr='Konsept', problem='Constrained environments can limit conventional robotic mobility.', problem_tr='Dar alanlar geleneksel robotların hareket kabiliyetini kısıtlayabilir.',
         approach='Explore modular movement mechanisms and embedded control as a research direction.', approach_tr='Modüler hareket mekanizmaları ve gömülü kontrolü araştırma yönü olarak incelemek.', tech='Modular design · Embedded systems', image=''),
    dict(id='binarylab', name='BinaryLab', category='Science / Simulation', color='#b1a8d6',
         en='A scientific simulation concept for exploring binary star systems.', tr='Çift yıldız sistemlerini incelemek için bilimsel simülasyon konsepti.',
         status='Concept', status_tr='Konsept', problem='Complex orbital dynamics can be difficult to understand intuitively.', problem_tr='Karmaşık yörünge dinamiklerini sezgisel olarak anlamak zor olabilir.',
         approach='Explore computational models and visual representations of binary star systems.', approach_tr='Çift yıldız sistemlerinin hesaplamalı modellerini ve görsel temsillerini incelemek.', tech='Physics · Python · Computational modeling', image=''),
]
NOTES = [
    ('01', 'Remote sensing and crop health', 'Uzaktan algılama ve bitki sağlığı', 'Exploring', 'NDVI, imagery and field-level interpretation.', 'NDVI, görüntüler ve tarla düzeyinde yorumlama.'),
    ('02', 'Modular robotic mobility', 'Modüler robot hareketi', 'Idea', 'Movement mechanisms for constrained environments.', 'Dar ortamlar için hareket mekanizmaları.'),
    ('03', 'Visualizing orbital dynamics', 'Yörünge dinamiklerini görselleştirmek', 'Idea', 'Computational approaches to binary star systems.', 'Çift yıldız sistemlerine hesaplamalı yaklaşımlar.'),
]
# Add only verified entries: (year, event, English status, Turkish status)
ACHIEVEMENTS = [ ('2026', 'NASA Space Apps Challenge', 'AgroMax · Global nominee (as reported; final result not listed)', 'AgroMax · Küresel aday (bildirilen durum; nihai sonuç belirtilmedi)') ]
# Images can be public HTTPS URLs or data:image/...;base64,... strings.
GALLERY = []  # Example: ('Prototype', 'https://...')
# ==================== DESIGN / ENGINE ====================
def e(s): return escape(str(s), quote=True)
def bi(en, tr): return f'<span data-en="{e(en)}" data-tr="{e(tr)}">{e(en)}</span>'
def label(en,tr): return f'<div class="eyebrow">{bi(en,tr)}</div>'
def art(p, i):
    if p['image']: return f'<img loading="lazy" src="{e(p["image"])}" alt="{e(p["name"])}">'
    shapes = [
        '<g transform="translate(300 180) rotate(-24)">'+''.join(f'<rect x="{-190+j*39}" y="-115" width="31" height="230" rx="3" fill="currentColor" opacity="{.18+j*.055}"/>' for j in range(10))+'</g><path d="M70 280 L530 80 M90 80 L510 280" stroke="currentColor" opacity=".3"/>',
        '<g fill="none" stroke="currentColor" stroke-width="2"><rect x="150" y="100" width="300" height="160" rx="12"/><rect x="180" y="125" width="240" height="110"/><circle cx="300" cy="180" r="47"/><circle cx="300" cy="180" r="25"/><circle cx="150" cy="180" r="32"/><circle cx="450" cy="180" r="32"/><path d="M150 100L220 55H480V215L450 260 M450 100L480 55 M220 55V100" opacity=".6"/></g>',
        '<g fill="none" stroke="currentColor" stroke-width="2">'+''.join(f'<rect x="{65+j*65}" y="{130+int(45*__import__("math").sin(j*.8))}" width="58" height="75" rx="8"/><circle cx="{94+j*65}" cy="{167+int(45*__import__("math").sin(j*.8))}" r="12"/>' for j in range(7))+'</g>',
        '<g fill="none" stroke="currentColor"><ellipse cx="300" cy="180" rx="225" ry="90" transform="rotate(-20 300 180)"/><ellipse cx="300" cy="180" rx="125" ry="55" transform="rotate(-20 300 180)" stroke-dasharray="5 5"/><circle cx="185" cy="220" r="28" fill="currentColor"/><circle cx="490" cy="112" r="13" fill="currentColor"/><circle cx="300" cy="180" r="4"/></g>'
    ]
    return f'<svg viewBox="0 0 600 360" role="img" aria-label="Concept illustration" style="color:{e(p["color"])}"><defs><pattern id="grid{i}" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="currentColor" opacity=".1"/></pattern></defs><rect width="600" height="360" fill="#161c1b"/><rect width="600" height="360" fill="url(#grid{i})"/>{shapes[i%4]}<text x="22" y="334" fill="currentColor" font-size="10" font-family="monospace">CONCEPT STUDY / {i+1:02}</text></svg>'
CSS = '''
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
  