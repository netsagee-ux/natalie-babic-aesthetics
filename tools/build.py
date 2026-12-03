"""Build the St Helens clinic pages using the LW Hair Artist page layouts."""
import json
import math
import os
from html import escape as esc
from pathlib import Path
from urllib.parse import quote, urlencode

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'public'
OUT.mkdir(exist_ok=True)
BASE = os.getenv('SITE_URL','https://natalie-babic-aesthetics.vercel.app').rstrip('/')
FB = 'https://www.facebook.com/semipermanenteyelashextentions/'
IG = 'https://www.instagram.com/aestheticsandlashes_by_natalie/'
FACES = 'https://fmp.facesconsent.com/clinics/aesthetics-lashes-by-natalie-122067/aestheticslashesbynatalie?clinicName=aestheticslashesbynatalie'
WA = 'https://wa.me/447716689104'
BRAND = 'Natalie Babic Aesthetics'
NAV = [('index.html','Home'),('lookbook.html','Lookbook'),('services.html','Treatments'),('studio.html','Meet Natalie'),('booking.html','Book online')]
LOOKS = [
 ('hybrid-detail','Soft hybrid set','Hybrids','A few fine fans through the lash line give this set its soft, feathery edge.','Close-up of Natalie’s finished hybrid eyelash set','hybrid','DdUk5kDsOWq'),
 ('lift-and-brows','Lift, tint & brow shape','Lifts & brows','A lift and tint on her own lashes, with a tidy through the brows to finish.','Lash lift, lash tint and freshly shaped brow by Natalie','lift','Df6me0bqhg-'),
 ('natural-lift','Natural lash lift','Lifts & brows','This curl is all her own lashes. A lift opens up the lash line without adding extensions.','Natalie’s lash lift viewed from the front','lift','DfT_Wc6sMfc'),
]
TREAT = {
 'classic': ('Classic lashes','£25','1 hr 15 mins','classics'),
 'hybrid': ('Hybrid lashes','£35','1 hr','hybrid-detail'),
 'lift': ('LVL lash lift','£30','','lift-and-brows'),
 'brows': ('Eyebrow wax & tint','£10','30 mins','natural-lift'),
 'other': ('Another treatment','','','natalie'),
}
ALT = {x[0]:x[4] for x in LOOKS}
ALT.update({'natalie':'Natalie Babic in her St Helens clinic','hybrid-portrait':'Another angle of the same finished hybrid set','classics':'Technique illustration showing individual classic lash extensions','hybrids':'Technique illustration showing single lashes and small fans'})
def img(slug, alt=None, eager=False):
 ext='svg' if slug in ('classics','hybrids') else 'webp'
 return f'<img src="assets/{slug}.{ext}" alt="{esc(alt or ALT[slug],quote=True)}" decoding="async" loading="{"eager" if eager else "lazy"}">'
def btn(label, href, kind='ink', external=False):
 extra=' target="_blank" rel="noopener noreferrer"' if external else ''
 return f'<a class="btn {kind}" href="{esc(href,quote=True)}"{extra}>{esc(label)}</a>'
def socials():
 return f'<a href="{IG}" target="_blank" rel="noopener noreferrer">Instagram</a><a href="{FB}" target="_blank" rel="noopener noreferrer">Facebook</a>'
def brand():
 return '<span class="brand-mark" aria-hidden="true"><span class="letters">NB</span><span class="signature">Aesthetics</span></span>'
def nav(page,short=False):
 return ''.join(f'<a href="{url}"'+(' aria-current="page"' if url==page else '')+f'>{name}</a>' for url,name in (NAV[1:-1] if short else NAV))
def header(page):
 return f'''<header class="header {'' if page=='index.html' else 'interior-header'}"><div class="bar wrap"><a class="brand" href="index.html" aria-label="Natalie Babic Aesthetics home">{brand()}</a><nav class="main-nav" aria-label="Main navigation">{nav(page,True)}</nav><div class="header-actions"><a class="header-book" href="booking.html">Book online</a><button class="menu-button" aria-haspopup="dialog" aria-expanded="false" aria-controls="site-menu">Menu</button></div></div></header><dialog id="site-menu" aria-label="Site menu"><div class="drawer-head"><a class="brand" href="index.html" aria-label="Home">{brand()}</a><button data-close>Close</button></div><nav aria-label="All pages">{nav(page)}</nav><div class="social-links">{socials()}</div></dialog>'''
def footer(page):
 return f'''<footer><div class="wrap"><div class="footer-main"><div><p class="kicker">St Helens · Merseyside</p><h2>See you in clinic.</h2><p>63 Mulvanney Crescent, St Helens, WA10 2UG</p>{btn('Book an appointment','booking.html','cream')}</div><div class="footer-lists"><nav aria-label="Footer navigation">{nav(page)}</nav><div><a href="tel:+447716689104">07716 689104</a>{socials()}</div></div></div><div class="footer-base"><a href="index.html" class="brand" aria-label="Home">{brand()}</a><a href="#top">Back to top</a></div></div></footer>'''
def book(slug):return 'booking.html?'+urlencode({'service':slug})
def price(slug):return ' · '.join(v for v in TREAT[slug][1:3] if v)
def intro(k,h,p):
 return f'<div class="page-intro wrap"><div><p class="kicker">{k}</p><h1>{h}</h1></div><p class="intro-copy">{p}</p></div>'
def wa(slug):
 msg='Hi Natalie, I found your website. '
 msg+= 'Could I ask about '+TREAT[slug][0].lower()+' and your next appointments?' if slug!='other' else 'Could I ask about booking a treatment?'
 return WA+'?'+urlencode({'text':msg})
def card(r):
 slug,name,cat,txt,alt,treat,post=r
 return f'''<article class="look-card" data-category="{cat}" data-description="{esc(txt,quote=True)}" data-post="https://www.instagram.com/p/{post}/"><a class="card-link" href="{book(treat)}" aria-label="View {name}"><div class="card-image">{img(slug)}<span class="card-hint">View look</span></div><div class="card-copy"><span class="card-category">{cat}</span><h3>{name}</h3></div></a></article>'''
def modal():
 return '<dialog id="look-detail" aria-labelledby="detail-title"><button class="close-detail" data-close>Close</button><div class="dialog-layout"><div class="detail-image"><img id="detail-photo" alt=""></div><div class="detail-text"><p id="detail-category" class="kicker"></p><h2 id="detail-title"></h2><p id="detail-description"></p><a class="btn ink" id="detail-enquiry">Book this look</a><a class="underlink post-link" id="detail-post" target="_blank" rel="noopener noreferrer">View Natalie’s post</a></div></div></dialog>'
def compare():
 pieces=[]
 for key,slug,line in [('classic','classics','One extension per natural lash. Light and neatly defined.'),('hybrid','hybrids','Individual lashes plus soft fans. A little fuller and fluffier.')]:
  title=TREAT[key][0]
  pieces.append(f'<figure><a href="{key}-lashes-st-helens.html">{img(slug)}<figcaption><strong>{title}</strong><span>{price(key)}</span></figcaption></a><p>{line}</p><a class="underlink" href="{book(key)}">Book {title.lower()}</a></figure>')
 return f'''<section class="transformation space" id="compare"><div class="wrap split"><div class="feature-copy"><p class="kicker">The lash guide</p><h2>Classic or<br>hybrid?</h2><p>If you like the look of a single coat of mascara, try classics. If you’d like a softer, fuller edge, have a look at hybrids.</p><p class="guide-note">The drawings show how the extensions sit on your natural lashes.</p></div><div class="transformation-images">{''.join(pieces)}</div></div></section>'''
def marquee():
 group='<div class="marquee-group">'+''.join('<span>'+x+'</span>' for x in ('Classic lashes','Hybrid lashes','Lash lift & tint','Brows','Skin treatments','St Helens'))+'</div>'
 return f'<div class="marquee" aria-hidden="true"><div class="marquee-track">{group*4}</div></div>'
def home():
 frames=''.join(f'<div class="hero-frame {"active" if i==0 else ""}" data-title="{lbl}" data-type="Natalie’s work">{img(slug,eager=i==0)}</div>' for i,(slug,lbl) in enumerate([('hybrid-detail','Soft hybrid set'),('lift-and-brows','Lash lift & brow shape'),('natural-lift','Natural lash lift')]))
 tiles=''.join(f'<a class="service-teaser" href="{url}">{img(pic)}<div><h3>{title}</h3><p>{sub}</p></div></a>' for pic,title,sub,url in [('hybrid-portrait','Lash extensions','Classic definition or a little more fullness.','services.html#extensions'),('lift-and-brows','Lash lifts & brows','Lift your natural lashes and tidy the brows.','services.html#lifts'),('natalie','Skin & clinic treatments','Take a look at the rest of Natalie’s treatment menu.','services.html#skin')])
 return f'''<section class="hero"><div class="hero-scene" aria-hidden="true"><div class="studio-back"></div>{frames}<div class="hero-shade"></div></div><div class="wrap hero-body"><div class="hero-copy"><p class="kicker">Lash & beauty clinic in St Helens</p><h1><span class="hero-lw">Natalie Babic</span><span class="hero-name">Aesthetics</span></h1><p class="hero-text">A light classic set, a soft hybrid or a lift on your own lashes. Take a closer look before you book.</p><div class="actions">{btn('Compare lash sets','#compare','cream')}{btn('Book online','booking.html','smoke')}</div></div></div><div class="hero-caption wrap" aria-hidden="true"><span id="slide-name">Soft hybrid set</span><span id="slide-category">Natalie’s work</span></div></section>{marquee()}
 <section class="lookbook-feature space" id="lookbook"><div class="wrap section-head"><div><p class="kicker">From Natalie’s appointments</p><h2>The lookbook</h2></div>{btn('Full lookbook','lookbook.html','tint')}</div><div class="rail" tabindex="0" role="region" aria-label="Scroll through Natalie’s lash work"><div class="rail-track"><div class="rail-set">{''.join(map(card,LOOKS))}</div></div></div></section>{compare()}
 <section class="space services-home"><div class="wrap"><div class="section-head"><div><p class="kicker">At the clinic</p><h2>Treatments</h2></div>{btn('See the menu','services.html','tint')}</div><div class="service-cards">{tiles}</div></div></section><section class="studio-home space"><div class="wrap split studio-home-inner"><div class="studio-photo">{img('natalie')}</div><div class="feature-copy"><p class="kicker">The woman behind the work</p><h2>Meet Natalie</h2><p>Natalie sees clients on Mulvanney Crescent in St Helens. Lashes are part of her week, alongside brows, skin treatments and one-to-one training.</p>{btn('Meet Natalie','studio.html')}</div></div></section>{modal()}'''
def lookbook():
 filters=''.join(f'<button data-filter="{n}" aria-pressed="{str(i==0).lower()}">{n}</button>' for i,n in enumerate(('All looks',*dict.fromkeys(r[2] for r in LOOKS))))
 return intro('Natalie’s portfolio','The lookbook','These are Natalie’s own appointments. Open a photo to see the finish up close, read the original post or book that look.')+f'<section class="gallery-page wrap"><div class="filters" role="group" aria-label="Filter looks">{filters}</div><span class="sr" id="gallery-count" role="status"></span><div class="portfolio-grid">{"".join(map(card,LOOKS))}</div></section>'+compare()+modal()
def services():
 rows=[('extensions','hybrid-detail','Lash extensions','Want just a touch of definition, or a fuller lash line?','Classic lashes are £25 for 1 hr 15 mins. Hybrids are £35 for 1 hr. You can see how the two sets are put together in the lash guide.',btn('Compare classic and hybrid','lookbook.html#compare')),('lifts','lift-and-brows','Lash lifts & brows','Keep your own lashes and give them a little lift.','Natalie’s LVL lift is £30. Her lash lift and tint post shows it with freshly shaped brows. An eyebrow wax and tint is also available separately for £10.',btn('Ask about a lash lift',book('lift'))),('skin','natalie','Skin & clinic treatments','There’s more on the menu at Mulvanney Crescent.','Natalie also offers facials, dermaplaning, waxing, laser and aesthetics. Her clinic menu lists individual appointments and prices.',btn('Open the clinic menu',FACES,'ink',True))]
 return intro('The clinic menu','Treatments','Compare lash appointments, find a brow tidy or browse the full clinic menu on Faces.')+'<div class="wrap service-editorial">'+''.join(f'<section class="service-row" id="{key}"><figure>{img(pic)}</figure><div class="feature-copy"><h2>{h}</h2><p class="service-lede">{lead}</p><p>{d}</p>{b}</div></section>' for key,pic,h,lead,d,b in rows)+'</div>'
def studio():
 return intro('Mulvanney Crescent, St Helens','Meet Natalie','You might already know Natalie through her Facebook page, Aesthetic’s & Lashes by Natalie.')+f'''<section class="studio-story wrap"><figure class="studio-main-photo">{img('natalie',eager=True)}</figure><div class="feature-copy"><p class="kicker">Natalie Babic</p><h2>Behind the lashes.</h2><p>Natalie has spent over ten years in beauty. Alongside seeing lash, brow and skin clients in St Helens, she teaches one to one.</p><p>Her September hybrid set is a good place to start if you like a wispy lash line. For something lighter, look at the lift she paired with a brow tidy in November.</p>{btn('See Natalie’s work','lookbook.html')}</div></section><section class="studio-notes space"><div class="wrap split"><div><p class="kicker">Find the clinic</p><h2>In St Helens.</h2></div><div class="feature-copy"><p>63 Mulvanney Crescent<br>St Helens, Merseyside<br>WA10 2UG</p><p><a class="underlink" href="tel:+447716689104">07716 689104</a></p><div class="social-links">{socials()}</div>{btn('Get directions','https://www.google.com/maps/search/?api=1&query=63+Mulvanney+Crescent+St+Helens+WA10+2UG','ink',True)}</div></div></section>'''
def booking():
 options=''.join(f'<option value="{k}">{x[0]}{" · "+x[1] if x[1] else ""}</option>' for k,x in TREAT.items())
 return intro('Appointments in St Helens','Book online','Choose a treatment here, then open Natalie’s clinic diary on Faces. If you’d like a hand choosing a set, you can message her directly.')+f'''<section class="wrap enquiry-layout"><div id="enquiry"><h2>Your appointment</h2><label for="topic">Choose a treatment</label><select id="topic">{options}</select><div class="booking-summary" aria-live="polite"><strong id="service-title">Classic lashes</strong><p id="service-summary">£25 · 1 hr 15 mins</p><p id="booking-help">Choose Classic lashes in the Faces menu, then select an available appointment.</p></div>{btn('Continue to Faces',FACES,'ink',True)}<a class="underlink post-link" id="wa-enquiry" href="{esc(wa('classic'),quote=True)}" target="_blank" rel="noopener noreferrer">Ask Natalie on WhatsApp</a></div><aside class="enquiry-aside">{img('hybrid-detail')}<div><p class="kicker">Your clinic</p><h3>Natalie Babic Aesthetics</h3><p>63 Mulvanney Crescent, St Helens, WA10 2UG</p><a class="underlink" href="tel:+447716689104">07716 689104</a></div></aside></section><section class="faq space"><div class="wrap split"><div><p class="kicker">Before you book</p><h2>Questions</h2></div><div class="questions"><details><summary>Where do I choose a time? <span>+</span></summary><p>Open the Faces diary, select your treatment and follow the appointment steps. Available times and the final confirmation are handled by the clinic there.</p></details><details><summary>What if my treatment or day is missing? <span>+</span></summary><p>Use the WhatsApp link above. Tell Natalie which treatment and day you had in mind so she can check for you.</p></details><details><summary>Can I show Natalie a set I like? <span>+</span></summary><p>Yes. Open the look in the gallery, then share Natalie’s original Instagram post when you message her.</p></details></div></div></section>'''
def service_page(k):
 name=TREAT[k][0]
 is_hybrid=k=='hybrid'
 p1='Natalie mixes individual extensions with little fans. The singles give the set shape and the fans fill out the gaps with a soft, wispy finish.' if is_hybrid else 'For a classic set, Natalie places one extension on each natural lash she works on. The spacing follows your own lash line, so you get definition with a lighter finish.'
 p2='Look closely at Natalie’s September set. There’s texture through the top line and a little more depth at the roots.' if is_hybrid else 'If you usually wear a single coat of mascara and like to see individual lashes, start here. For a fluffier finish, compare the hybrid option.'
 pic='hybrid-detail' if is_hybrid else ('classic-set' if (OUT/'assets/classic-set.webp').exists() else 'classics')
 return intro('Lash extensions · St Helens',f'{name} in St Helens',p1)+f'<section class="studio-story wrap"><figure class="studio-main-photo service-photo">{img(pic)}<figcaption>{"Natalie’s hybrid set" if is_hybrid else ("Natalie’s classic set" if pic=="classic-set" else "Classic extension technique · illustration")}</figcaption></figure><div class="feature-copy"><p class="kicker">{price(k)}</p><h2>{"A softer, fuller edge." if is_hybrid else "Lightly defined."}</h2><p>{p2}</p>{btn("Book "+name.lower(),book(k))}<a class="underlink post-link" href="lookbook.html#compare">Compare both sets</a></div></section>'
def technique(fan):
 # Original line study of lash placement. It is explicitly captioned as an illustration.
 import random
 rnd=random.Random(11); strokes=[]
 for i in range(30):
  t=i/29; x=31+236*t; y=153-29*math.sin(math.pi*t)+11*t
  drift=-20+48*t; height=22+34*math.sin(math.pi*t)+rnd.uniform(-5,5)
  offsets=[-12,0,12] if fan and i%3==1 else [0]
  for off in offsets:
   strokes.append(f'<path d="M{x:.1f} {y:.1f} q{drift*.14+off*.24:.1f} {-height*.67:.1f} {drift+off:.1f} {-height:.1f}"/>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 210"><rect width="300" height="210" fill="#e9ded0"/><path d="M30 156 Q144 93 270 168" fill="none" stroke="#a28472" stroke-width="2"/><g fill="none" stroke="#3a2b26" stroke-width="1.85" stroke-linecap="round">'+''.join(strokes)+'</g></svg>'

if (OUT/'assets/classic-set.webp').exists():
 ALT['classic-set']='Classic eyelash extensions by Natalie'
 LOOKS.insert(0,('classic-set','Classic lash set','Classics','Individual extensions follow the natural lash line for a lighter finish.',ALT['classic-set'],'classic',os.environ['CLASSIC_POST']))
for k in ['classics','hybrids']:
 (OUT/'assets'/f'{k}.svg').write_text(technique(k=='hybrids'))
(OUT/'assets/icon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="20" fill="#2e221d"/><text x="49" y="66" text-anchor="middle" font-family="Georgia,serif" font-size="50" letter-spacing="-4" fill="#f8f4ed">NB</text></svg>')
pages=[
 ('index.html','Lashes in St Helens | Natalie Babic Aesthetics','Classic and hybrid lash extensions, lash lifts and brows on Mulvanney Crescent, St Helens. See Natalie’s work and book online.',home),
 ('lookbook.html','Lash Lookbook & Classic vs Hybrid Guide | Natalie Babic','Browse Natalie’s real hybrid sets and lash lifts. Compare classic and hybrid lash extensions side by side in St Helens.',lookbook),
 ('services.html','Lash, Brow & Skin Treatments in St Helens | Natalie Babic','Explore Natalie’s treatment menu, compare lash prices and find her clinic booking diary.',services),
 ('studio.html','Meet Natalie Babic | St Helens Lash & Beauty Clinic','Find Natalie’s clinic on Mulvanney Crescent in St Helens, see her recent work and get in touch.',studio),
 ('booking.html','Book Lashes Online in St Helens | Natalie Babic Aesthetics','Book classic or hybrid lashes through Natalie’s St Helens clinic diary or ask Natalie about an appointment on WhatsApp.',booking),
 ('classic-lashes-st-helens.html','Classic Lashes in St Helens | Natalie Babic Aesthetics','Explore classic eyelash extensions with Natalie in St Helens. A £25 classic set takes 1 hour 15 minutes. Compare sets and book online.',lambda:service_page('classic')),
 ('hybrid-lashes-st-helens.html','Hybrid Lashes in St Helens | Natalie Babic Aesthetics','See Natalie’s soft hybrid lash set in St Helens. Individual extensions and fine fans, £35 for one hour. View the look and book online.',lambda:service_page('hybrid'))]
def canonical(path):return BASE+'/' + ('' if path=='index.html' else path)
schema={'@context':'https://schema.org','@type':'BeautySalon','@id':BASE+'/#clinic','name':BRAND,'alternateName':"Aesthetic's & Lashes by Natalie",'url':BASE+'/','telephone':'+447716689104','address':{'@type':'PostalAddress','streetAddress':'63 Mulvanney Crescent','addressLocality':'St Helens','addressRegion':'Merseyside','postalCode':'WA10 2UG','addressCountry':'GB'},'sameAs':[FB,IG],'image':BASE+'/assets/hybrid-detail.webp','hasMap':'https://www.google.com/maps/search/?api=1&query=63+Mulvanney+Crescent+St+Helens+WA10+2UG'}
for file,title,desc,render in pages:
 url=canonical(file)
 entity=schema
 if file.startswith(('classic-lashes-','hybrid-lashes-')):
  key=file.split('-')[0]
  entity={'@context':'https://schema.org','@type':'Service','name':TREAT[key][0],'areaServed':'St Helens','provider':{'@type':'BeautySalon','name':BRAND,'@id':BASE+'/#clinic'},'url':url,'offers':{'@type':'Offer','price':TREAT[key][1][1:],'priceCurrency':'GBP','url':BASE+'/'+book(key)}}
 html=f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#241c16"><title>{esc(title)}</title><meta name="description" content="{esc(desc,quote=True)}"><link rel="canonical" href="{url}"><meta property="og:locale" content="en_GB"><meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}"><meta property="og:title" content="{esc(title,quote=True)}"><meta property="og:description" content="{esc(desc,quote=True)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/assets/hybrid-detail.webp"><link rel="icon" href="assets/icon.svg"><link rel="preload" as="font" type="font/woff2" href="assets/poppins.woff2" crossorigin><link rel="stylesheet" href="style.css"><script type="application/ld+json">{json.dumps(entity,ensure_ascii=False)}</script><script src="site.js" defer></script></head><body id="top"><a class="skip" href="#main">Skip to content</a>{header(file)}<main id="main">{render()}</main>{footer(file)}</body></html>'''
 (OUT/file).write_text(html)
(OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{canonical(f)}</loc></url>' for f,*_ in pages)+'</urlset>')
