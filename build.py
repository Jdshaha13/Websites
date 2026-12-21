from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
PAGES = [('Home', 'index.html'), ('Menu', 'menu.html'), ('About', 'about.html'), ('Contact', 'contact.html')]
MARK = """<svg class="brand-mark" viewBox="0 0 48 48" fill="none" aria-hidden="true"><g stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 24h28v5a12 12 0 0 1-12 12h-4A12 12 0 0 1 8 29zM36 26h3a5 5 0 0 1 0 10h-5M5 43h34M15 19c-4-5 5-6 1-12M23 19c-4-5 5-6 1-12M31 19c-4-5 5-6 1-12"/><path d="M5 13l3 2M9 6l3 4M37 5l-2 4M42 12l-4 3"/></g></svg>"""
BRAND = f'<a class="brand" href="index.html" aria-label="Demo Cafe home">{MARK}<span class="brand-name">Demo Cafe<small>Neighborhood Café</small></span></a>'
BAG = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l1 13H4zM9 9V6a3 3 0 0 1 6 0v3"/></svg>'
ARROW = '<span aria-hidden="true">↗</span>'
SEAL = """<div class="photo-seal" aria-hidden="true"><svg viewBox="0 0 80 80" fill="none"><defs><path id="seal-circle" d="M40 40m-29 0a29 29 0 1 1 58 0a29 29 0 1 1-58 0"/></defs><text fill="currentColor" font-size="9.3" font-family="Arial" font-weight="bold" letter-spacing="2"><textPath href="#seal-circle">FRESHLY BREWED • DAILY • </textPath></text><g stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M26 37h25v5a11 11 0 0 1-11 11h-3a11 11 0 0 1-11-11zM51 39h3a4 4 0 0 1 0 8h-5M23 56h31M33 32c-4-4 4-5 1-10M42 32c-4-4 4-5 1-10"/></g></svg></div>"""

def nav(page):
    return ''.join(f'<a href="{url}"' + (' aria-current="page"' if url == page else '') + f'>{name}</a>' for name, url in PAGES)

def layout(page, title, content):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Demo Cafe neighborhood café — coffee, fresh bakes and a welcoming place to gather."><title>{title} | Demo Cafe Website</title><link rel="stylesheet" href="assets/cafe.css"><script defer src="assets/cafe.js"></script></head>
<body><header class="header"><div class="wrap header-inner">{BRAND}<nav class="nav" id="main-nav" aria-label="Main navigation">{nav(page)}</nav><div class="header-actions"><button class="icon-btn" data-open-cart aria-label="Open order bag">{BAG}<span data-count>0</span></button><button class="icon-btn menu-toggle" aria-label="Toggle navigation" aria-expanded="false" aria-controls="main-nav">☰</button></div></div></header>
<main>{content}</main>
<footer class="footer"><div class="wrap"><div class="footer-top">{BRAND}<nav class="footer-links" aria-label="Footer navigation">{nav(page)}</nav></div><div class="footer-bottom">© 2026 Demo Cafe · Made for slow mornings and good company.</div></div></footer>
<div class="overlay" id="cart-overlay" hidden><section class="drawer" role="dialog" aria-modal="true" aria-labelledby="cart-title"><div class="drawer-head"><h2 id="cart-title">Your order</h2><button class="icon-btn" data-close-cart aria-label="Close order bag">✕</button></div><div id="cart-items"></div><div class="cart-total"><span>Total</span><span id="cart-total">$0.00</span></div><button class="btn" id="checkout">Request order by email ↗</button><p class="note">Your email app will open with your order for the café to confirm.</p><a class="text-link" href="menu.html">Browse the menu</a></section></div>
</body></html>"""

home = f"""<section class="hero"><div class="wrap hero-grid"><div class="hero-copy"><div class="eyebrow">Your neighborhood café</div><h1>A little café,<br>a lot of <em>heart.</em></h1><p>Handcrafted coffee, freshly baked bites, and a cozy corner to call your own. Come on in.</p><div class="hero-actions"><a class="btn" href="menu.html#menu">Order Now {ARROW}</a><a class="text-link" href="about.html">Our story</a></div></div><div class="hero-photo"><img src="assets/interior.jpg" alt="Welcoming café interior with warm lights, plants and tables" fetchpriority="high">{SEAL}</div></div></section>
<div class="ribbon"><div class="wrap ribbon-inner"><span>Freshly brewed</span><span class="star">✳</span><span>Baked daily</span><span class="star">✳</span><span>Always welcoming</span><span class="star extra">✳</span><span class="extra">Made with care</span></div></div>
<section class="section"><div class="wrap"><div class="section-heading"><div><div class="eyebrow">From our kitchen</div><h2>Explore the menu.</h2></div><a class="text-link" href="menu.html">View full menu ↗</a></div><div class="cards">
<a class="category-card" href="menu.html#coffee"><img src="assets/coffee.jpg" alt="Latte art in ceramic cups" loading="lazy"><div class="card-body"><h3>Coffee</h3><p>Espresso, lattes and daily brews.</p></div></a>
<a class="category-card" href="menu.html#snacks"><img src="assets/snacks.jpg" alt="Golden baked croissants" loading="lazy"><div class="card-body"><h3>Snacks</h3><p>Fresh bakes and savory bites.</p></div></a>
<a class="category-card" href="menu.html#desserts"><img src="assets/dessert.jpg" alt="Chocolate cake with rich frosting" loading="lazy"><div class="card-body"><h3>Desserts</h3><p>A sweet finish to your visit.</p></div></a>
</div></div></section>"""

ITEMS = [
 ('coffee','Café Latte','4.75','Espresso with silky steamed milk.','coffee.jpg'),
 ('coffee','Espresso','3.25','A rich, balanced double shot.','espresso.jpg'),
 ('snacks','Butter Croissant','3.50','Flaky, golden and baked fresh.','snacks.jpg'),
 ('snacks','Breakfast Toast','6.50','Toasted sourdough with egg and greens.','toast.jpg'),
 ('desserts','Chocolate Cake','5.75','Layers of chocolate cake and frosting.','dessert.jpg'),
 ('desserts','Strawberry Panna Cotta','4.95','Silky vanilla cream topped with strawberries.','berry.jpg'),
]
sections = ''
for cat in ['coffee','snacks','desserts']:
    cards = ''
    for category, name, price, desc, photo in ITEMS:
        if category != cat: continue
        cards += f'<article class="item"><img src="assets/{photo}" alt="{escape(name)}" loading="lazy"><div class="item-content"><div class="item-top"><h3>{escape(name)}</h3><span class="price">${price}</span></div><p>{desc}</p><button class="add" data-add="{escape(name)}" data-price="{price}">+ Add to order</button></div></article>'
    sections += f'<section class="menu-section" id="{cat}" data-category="{cat}"><h2>{cat.title()}</h2><div class="menu-grid">{cards}</div></section>'
menu = f"""<section class="page-intro"><div class="wrap"><div class="eyebrow">Made fresh</div><h1>Our menu.</h1><p>Find your favorite cup or something sweet to go with it. Add items to your order bag as you browse.</p></div></section><div class="section" id="menu"><div class="wrap"><div class="filters" aria-label="Filter menu"><button class="filter" data-filter="all" aria-pressed="true">All items</button><button class="filter" data-filter="coffee" aria-pressed="false">Coffee</button><button class="filter" data-filter="snacks" aria-pressed="false">Snacks</button><button class="filter" data-filter="desserts" aria-pressed="false">Desserts</button></div>{sections}</div></div>"""
about = """<section class="page-intro"><div class="wrap"><div class="eyebrow">About us</div><h1>Our café story.</h1><p>A neighborhood gathering place built around good coffee and genuine hospitality.</p></div></section>
<section class="section"><div class="wrap story-grid"><img src="assets/hero.jpg" alt="Warm lights above the café counter"><div><div class="eyebrow">How it began</div><h2>From a cup to a community.</h2><p>Demo Cafe began with a simple idea: a café should feel like a familiar place from the moment you walk in. We bring carefully brewed coffee and freshly baked treats to the table every day.</p><p>Whether you’re catching up with a friend or taking a quiet break, there’s a seat for you here.</p><a class="text-link" href="contact.html">Plan your visit ↗</a><div class="info-box"><h3>Business information</h3><p>Independent neighborhood café<br>Portland, Oregon</p><a class="text-link" href="contact.html">Hours and contact details ↗</a></div></div></div></section>
<section class="section"><div class="wrap"><div class="section-heading"><div><div class="eyebrow">Inside the café</div><h2>A look around.</h2></div></div><div class="gallery"><img src="assets/interior.jpg" alt="Seating and plants inside the café" loading="lazy"><img src="assets/coffee.jpg" alt="Hand-poured latte art" loading="lazy"></div></div></section>"""
contact = """<section class="page-intro"><div class="wrap"><div class="eyebrow">Get in touch</div><h1>Visit the café.</h1><p>Questions, feedback, or planning a visit? We’d love to hear from you.</p></div></section>
<section class="section"><div class="wrap contact-grid"><div><div class="eyebrow">Send a message</div><h2>Contact us.</h2><form id="contact-form"><label>Your name<input name="name" autocomplete="name" required></label><label>Email address<input name="email" type="email" autocomplete="email" required></label><label>Message<textarea name="message" required></textarea></label><button class="btn" type="submit">Open email draft ↗</button><p class="note">This opens your email app with your message ready to send.</p></form></div>
<div><div class="eyebrow">Find us</div><h2>Come on in.</h2><div class="info-box"><h3>Address</h3><p>124 Maple Street<br>Portland, OR 97201</p><a class="text-link" href="https://www.google.com/maps/search/?api=1&amp;query=124+Maple+Street+Portland+OR+97201" target="_blank" rel="noopener noreferrer">Get directions ↗</a></div><div class="info-box"><h3>Opening hours</h3><ul class="hours"><li><span>Monday – Friday</span><span>7 am – 6 pm</span></li><li><span>Saturday</span><span>8 am – 6 pm</span></li><li><span>Sunday</span><span>8 am – 4 pm</span></li></ul></div><div class="info-box"><h3>Email</h3><a class="text-link" href="mailto:hello@democafe.example">hello@democafe.example</a></div></div></div></section>"""

for file, title, content in [('index.html','Home',home),('menu.html','Menu',menu),('about.html','About',about),('contact.html','Contact',contact)]:
    (ROOT / file).write_text(layout(file,title,content), encoding='utf-8')
