"""Week 7 graphics. Run from a copy of templates/graphics (needs base.css, gen.py, logo.py, render.js):
python3 gen-graphics.py  -> writes <name>.html files and prints the render.js arguments."""
import sys
sys.path.insert(0, '.')
from logo import LOGO, STAR
from gen import page, CHECK

g = {}
SCHK = CHECK.replace('width="40" height="40"', 'width="34" height="34" style="flex:none"')
CROSS = ('<svg width="34" height="34" viewBox="0 0 24 24" style="flex:none"><path d="M6 6l12 12M18 6L6 18" fill="none" '
         'stroke="#FF4F9A" stroke-width="3.4" stroke-linecap="round"/></svg>')
SRC = 'font-size:22px;color:var(--muted);width:1080px;line-height:1.35'


def pin(s=120, fill='#FF4F9A', dot='#fff'):
    return (f'<svg width="{s}" height="{int(s*1.3)}" viewBox="0 0 40 52" style="flex:none">'
            f'<path d="M20 50 C20 50 4 31 4 19 A16 16 0 0 1 36 19 C36 31 20 50 20 50Z" fill="{fill}" stroke="#0E0B1F" stroke-width="3" stroke-linejoin="round"/>'
            f'<circle cx="20" cy="19" r="6.5" fill="{dot}" stroke="#0E0B1F" stroke-width="3"/></svg>')


def glass(s=46):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" style="flex:none"><circle cx="10" cy="10" r="6.5" fill="none" stroke="#0E0B1F" stroke-width="3"/>'
            '<path d="M15 15l6 6" stroke="#0E0B1F" stroke-width="3.4" stroke-linecap="round"/></svg>')


def star5(n=5, s=30):
    one = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 2l3 6.6 7 .8-5.2 4.8 1.5 7-6.3-3.7-6.3 3.7 1.5-7L2 9.4l7-.8z" fill="{c}" stroke="#0E0B1F" stroke-width="1.6" stroke-linejoin="round"/></svg>'
    return ''.join(one.format(s=s, c='#FFE14D' if i < n else '#fff') for i in range(5))


# ---------- Featured image: "radar rings around a Delhi pin" (orange background; text centre-safe x 320..1280) ----------
CX, CY = 800, 800
rings = ''.join(f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="#0E0B1F" stroke-width="{w}" opacity="{o}" {d}/>'
                for r, w, o, d in [(130, 6, .9, ''), (250, 5, .55, ''), (380, 5, .4, 'stroke-dasharray="18 16"'),
                                   (520, 4, .3, ''), (680, 4, .22, 'stroke-dasharray="18 16"'), (860, 4, .16, '')])
areas = [('Rohini', 380, 640, -6, 'var(--yellow)'), ('Dwarka', 420, 820, 4, '#fff'),
         ('Laxmi Nagar', 1000, 640, 5, 'var(--mint)'), ('Saket', 1060, 820, -4, '#fff')]
tags = ''.join(f'<div class="tag" style="position:absolute;left:{x}px;top:{y}px;background:{bg};transform:rotate({r}deg);'
               f'font-size:30px;padding:8px 24px;box-shadow:5px 5px 0 var(--ink);display:flex;align-items:center;gap:8px">'
               f'{pin(26, "#5B2EFF")}{t}</div>' for t, x, y, r, bg in areas)
g['local-seo-delhi-google-maps-guide'] = (page(f'''
<svg style="position:absolute;left:0;top:0" width="1600" height="1000" viewBox="0 0 1600 1000">{rings}
  <g fill="#0E0B1F" opacity=".14">{''.join(f'<rect x="{x}" y="{y}" width="10" height="10" rx="2"/>' for x in range(30, 290, 52) for y in range(40, 1000, 52))}</g>
  <g fill="#0E0B1F" opacity=".14">{''.join(f'<rect x="{x}" y="{y}" width="10" height="10" rx="2"/>' for x in range(1330, 1600, 52) for y in range(40, 1000, 52))}</g>
</svg>
<div style="position:absolute;left:100px;top:110px;transform:rotate(-10deg)">{STAR.replace('width="46" height="46"', 'width="110" height="110"').replace('#5B2EFF', '#FFE14D')}</div>
<div style="position:absolute;right:110px;top:330px;transform:rotate(12deg)">{pin(90, '#5B2EFF')}</div>
<div style="position:absolute;left:120px;top:560px;transform:rotate(-14deg)">{pin(70, '#3DEBB0')}</div>
<div style="position:absolute;left:320px;top:60px;width:960px;display:flex;justify-content:center">
  <div class="card" style="width:820px;border-radius:999px;padding:20px 34px;display:flex;align-items:center;gap:20px;box-shadow:8px 8px 0 var(--ink)">
    {glass(46)}<div style="font-size:38px;font-weight:500;flex:1">dentist <b>near me</b><span style="display:inline-block;width:4px;height:38px;background:var(--purple);margin-left:6px;vertical-align:-6px"></span></div>
    <div class="tag" style="background:var(--yellow);font-size:24px">Maps</div>
  </div>
</div>
<div style="position:absolute;left:320px;top:215px;width:960px;text-align:center">
  <div class="d" style="font-size:136px">Local SEO in <span class="hl" style="background:var(--purple)">Delhi</span></div>
  <div style="font-size:40px;font-weight:700;margin-top:22px">Rank in Google Maps and ‘near me’ searches</div>
</div>
{tags}
<div style="position:absolute;left:{CX - 60}px;top:{CY - 150}px">{pin(120)}</div>
<div style="position:absolute;left:320px;top:910px;width:960px;display:flex;justify-content:center"><div style="display:inline-block;background:#fff;border:4px solid var(--ink);border-radius:999px;padding:6px 22px">{LOGO}</div></div>
''', '#FF7A1A', 1000), 'jpg')


# ---------- 1. Ranking factors ----------
def factor(title, bg, fg, icon, quote, can):
    li = ''.join(f'<li style="display:flex;gap:12px;align-items:flex-start;margin-top:14px">{SCHK}<span>{c}</span></li>' for c in can)
    return f'''<div class="card" style="flex:1;padding:0;overflow:hidden;display:flex;flex-direction:column">
      <div style="background:{bg};color:{fg};padding:30px 32px;border-bottom:5px solid var(--ink);display:flex;align-items:center;gap:18px">
        <div style="width:78px;height:78px;border-radius:50%;background:#fff;border:4px solid var(--ink);display:flex;align-items:center;justify-content:center;flex:none">{icon}</div>
        <div class="d" style="font-size:54px">{title}</div></div>
      <div style="padding:28px 32px 34px">
        <div style="font-size:27px;font-style:italic;line-height:1.3;color:var(--muted)">{quote}</div>
        <div style="font-weight:700;font-size:24px;margin-top:24px;text-transform:uppercase;letter-spacing:.06em">What you can change</div>
        <ul style="list-style:none;font-size:27px;line-height:1.25">{li}</ul></div></div>'''


TARGET = '<svg width="46" height="46" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="#0E0B1F" stroke-width="2.6"/><circle cx="12" cy="12" r="4.5" fill="#FF4F9A" stroke="#0E0B1F" stroke-width="2.2"/></svg>'
g['local-seo-delhi-ranking-factors'] = (page(f'''
<div class="pill">How Google ranks local results</div>
<div class="d" style="font-size:80px;margin-top:34px">Three things decide <span class="hl" style="background:var(--pink)">who shows up</span></div>
<div style="display:flex;gap:30px;margin-top:56px;align-items:stretch">
{factor('Relevance', 'var(--yellow)', 'var(--ink)', TARGET, '“How well a Business Profile matches what someone is searching for.”', ['Specific primary category', 'Services listed and described', 'Website pages for each service'])}
{factor('Distance', 'var(--mint)', 'var(--ink)', pin(40, '#5B2EFF'), '“How far each business is from the customer who’s searching.”', ['Exact address and map pin', 'Realistic service area', 'A profile for each branch'])}
{factor('Prominence', 'var(--purple)', '#fff', STAR, '“How well-known a business is.”', ['More reviews, and replies to them', 'Links from local websites', 'Same details across directories'])}
</div>
<div style="margin-top:48px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Quotes: Google Business Profile Help, “Tips to improve your local ranking on Google” (Dec 2026). You can’t pay for a better local ranking.</div>{LOGO}</div>
''', 'var(--bg)'), 'png')

# ---------- 2. Google Business Profile checklist ----------
items = [('Real business name', 'no keywords, areas or taglines'), ('One specific primary category', 'what you are, not everything you sell'),
         ('Exact address and pin', 'or a service area if you travel'), ('Phone you control', 'same number everywhere'),
         ('Hours + festival hours', 'Diwali, Holi, Sundays'), ('Services with descriptions', 'and price ranges if you can'),
         ('Photos', 'shopfront, inside, team, work'), ('Updates', 'offers, news, new photos')]
chk = ''.join(f'''<div style="display:flex;gap:16px;align-items:center;background:#fff;border:4px solid var(--ink);border-radius:22px;padding:14px 20px">
  <div style="width:46px;height:46px;flex:none;border-radius:12px;background:var(--mint);border:3px solid var(--ink);display:flex;align-items:center;justify-content:center">{SCHK}</div>
  <div><div style="font-weight:700;font-size:28px;line-height:1.1">{a}</div><div style="font-size:22px;color:var(--muted);margin-top:4px">{b}</div></div></div>''' for a, b in items)
btn = lambda t, bg: f'<div style="flex:1;text-align:center;border:3px solid var(--ink);border-radius:999px;padding:10px 0;font-weight:700;font-size:22px;background:{bg}">{t}</div>'
g['google-business-profile-checklist-delhi'] = (page(f'''
<div class="pill">Step 1</div>
<div class="d" style="font-size:80px;margin-top:34px">Your Google Business Profile, <span class="hl">fully filled in</span></div>
<div style="display:flex;gap:44px;margin-top:56px;align-items:flex-start">
  <div class="card" style="width:520px;flex:none;padding:0;overflow:hidden;transform:rotate(-1.5deg)">
    <div style="height:190px;background:repeating-linear-gradient(45deg,#E9E4FF 0 18px,#F6F3FF 18px 36px);border-bottom:4px solid var(--ink);display:flex;align-items:center;justify-content:center">{pin(80)}</div>
    <div style="padding:26px 30px 32px">
      <div class="d" style="font-size:44px">Sharma Dental Clinic</div>
      <div style="display:flex;align-items:center;gap:10px;margin-top:12px;font-size:24px;font-weight:700">4.8 {star5(5, 26)} <span style="font-weight:500;color:var(--muted)">(212)</span></div>
      <div style="margin-top:12px;font-size:23px;color:var(--muted)">Pediatric dentist · Sector 7, Rohini</div>
      <div style="margin-top:8px;font-size:23px;color:#0A8F62;font-weight:700">Open · Closes 8 pm</div>
      <div style="display:flex;gap:10px;margin-top:22px">{btn('Call', 'var(--yellow)')}{btn('Directions', 'var(--mint)')}{btn('Website', '#fff')}</div>
    </div>
  </div>
  <div style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:16px">{chk}</div>
</div>
<div style="margin-top:46px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Example profile is illustrative. Rules: Google Business Profile Help, “Guidelines for representing your business on Google”.</div>{LOGO}</div>
''', 'var(--mint)'), 'png')

# ---------- 3. NAP consistency ----------
dirs = [('Your website', True, ''), ('Google Business Profile', True, ''), ('Justdial', True, ''), ('Sulekha', False, 'old phone number'),
        ('IndiaMART', True, ''), ('Bing Places', False, '“Sec-7” vs “Sector 7”'), ('Apple Business Connect', True, ''), ('Facebook / Instagram', True, '')]
rows = ''.join(f'''<div style="display:flex;align-items:center;gap:14px;background:{'#fff' if ok else '#FFE3EF'};border:4px solid var(--ink);border-radius:20px;padding:14px 20px">
  {SCHK if ok else CROSS}<div style="font-weight:700;font-size:27px;flex:1">{n}</div>{'' if ok else f'<div class="tag" style="font-size:20px;padding:4px 14px;background:var(--pink);color:#fff">{why}</div>'}</div>''' for n, ok, why in dirs)
g['nap-consistency-delhi-directories'] = (page(f'''
<div class="pill" style="background:var(--yellow);color:var(--ink)">Step 2</div>
<div class="d" style="font-size:80px;margin-top:34px;color:#fff">Same name, address and phone, <span class="hl" style="background:var(--pink)">everywhere</span></div>
<div style="display:flex;gap:44px;margin-top:56px;align-items:center">
  <div class="card" style="width:500px;flex:none;padding:34px 36px;background:var(--yellow);transform:rotate(-2deg)">
    <div style="font-weight:700;font-size:24px;text-transform:uppercase;letter-spacing:.08em">Your master NAP</div>
    <div style="margin-top:20px;font-size:23px;color:var(--muted)">Name</div><div class="d" style="font-size:40px">Sharma Dental Clinic</div>
    <div style="margin-top:16px;font-size:23px;color:var(--muted)">Address</div><div style="font-weight:700;font-size:28px;line-height:1.2">Shop 12, Sector 7, Rohini, New Delhi 110085</div>
    <div style="margin-top:16px;font-size:23px;color:var(--muted)">Phone</div><div style="font-weight:700;font-size:28px">+91 98XXX XXXXX</div>
    <div style="margin-top:22px;font-size:22px;font-weight:500">Copy this exact format to every listing.</div>
  </div>
  <div style="flex:1;display:grid;grid-template-columns:1fr;gap:12px">{rows}</div>
</div>
<div style="margin-top:46px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC};color:#E6E1FF">Illustrative example. Fix the red rows first: mismatched details confuse customers, Google and AI tools.</div><div style="background:#fff;border-radius:999px;padding:6px 20px">{LOGO}</div></div>
''', 'var(--purple)'), 'png')

# ---------- 4. Neighbourhood pages vs doorway pages ----------
stack = ''.join(f'''<div style="position:absolute;left:{i*22}px;top:{i*58}px;width:420px;background:#fff;border:4px solid var(--ink);border-radius:20px;padding:20px 24px;box-shadow:6px 6px 0 var(--ink)">
  <div style="font-weight:700;font-size:28px">Best dentist in {a}</div>
  <div style="margin-top:12px;height:12px;border-radius:6px;background:#E4DFF2;width:90%"></div><div style="margin-top:10px;height:12px;border-radius:6px;background:#E4DFF2;width:75%"></div><div style="margin-top:10px;height:12px;border-radius:6px;background:#E4DFF2;width:82%"></div></div>'''
                for i, a in enumerate(['Rohini', 'Dwarka', 'Pitampura', 'Saket', 'Janakpuri']))
good = ['A real reason: a branch, a team or many customers there', 'Address or radius, nearest metro, parking, timings',
        'Photos and work from that area', 'Answers to that area’s questions', 'Call, WhatsApp and directions']
gl = ''.join(f'<li style="display:flex;gap:12px;align-items:flex-start;margin-top:16px">{SCHK}<span>{x}</span></li>' for x in good)
g['neighbourhood-pages-vs-doorway-pages'] = (page(f'''
<div class="pill">Step 3</div>
<div class="d" style="font-size:80px;margin-top:34px">Area pages that help, <span class="hl" style="background:var(--pink)">not doorways</span></div>
<div style="display:flex;gap:40px;margin-top:56px;align-items:stretch">
  <div class="card" style="flex:1;padding:34px 36px;background:#FFE3EF">
    <div style="display:flex;align-items:center;gap:14px">{CROSS}<div class="d" style="font-size:48px">Doorway pages</div></div>
    <div style="font-size:25px;margin-top:10px;color:var(--muted)">Same text, area name swapped</div>
    <div style="position:relative;height:400px;margin-top:22px">{stack}</div>
    <div style="font-size:24px;margin-top:18px;font-weight:700;line-height:1.3">Google’s spam policies call city pages that funnel to one page “doorway abuse”.</div>
  </div>
  <div class="card" style="flex:1;padding:34px 36px">
    <div style="display:flex;align-items:center;gap:14px">{SCHK}<div class="d" style="font-size:48px">A useful area page</div></div>
    <div style="font-size:25px;margin-top:10px;color:var(--muted)">e.g. “Dental clinic in Dwarka Sector 12”</div>
    <ul style="list-style:none;font-size:28px;line-height:1.25;margin-top:10px">{gl}</ul>
    <div class="tag" style="margin-top:24px;background:var(--mint);font-size:22px">+ LocalBusiness schema: name, address, phone, hours</div>
  </div>
</div>
<div style="margin-top:46px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Sources: Google Search Central, “Spam policies for Google web search” and “Local business structured data”.</div>{LOGO}</div>
''', 'var(--yellow)'), 'png')

# ---------- 5. 90-day plan ----------
phases = [('Days 1 – 30', 'Fix the basics', 'var(--yellow)', ['Claim and verify the profile', 'Name, category, hours, services', 'Photos and website link', 'List and fix NAP everywhere']),
          ('Days 31 – 60', 'Pages and reviews', 'var(--mint)', ['LocalBusiness schema', 'Area pages that earn their place', 'Review link + WhatsApp routine', 'Reply to every review']),
          ('Days 61 – 90', 'Grow and measure', 'var(--pink)', ['Local content customers search', 'Associations and local news', 'Monthly Performance report', 'Calls and enquiries tracked'])]
cards = ''.join(f'''<div style="flex:1;position:relative">
  <div style="width:64px;height:64px;border-radius:50%;background:{c};border:5px solid #fff;margin:0 auto;position:relative;z-index:2"></div>
  <div class="card" style="margin-top:24px;padding:30px 30px 34px;box-shadow:10px 10px 0 {c}">
    <div style="font-weight:700;font-size:24px;text-transform:uppercase;letter-spacing:.08em;color:var(--muted)">{d}</div>
    <div class="d" style="font-size:48px;margin-top:8px">{t}</div>
    <ul style="list-style:none;font-size:27px;line-height:1.25;margin-top:10px">{''.join(f'<li style="display:flex;gap:12px;align-items:flex-start;margin-top:14px">{SCHK}<span>{x}</span></li>' for x in xs)}</ul>
  </div></div>''' for d, t, c, xs in phases)
g['local-seo-delhi-90-day-plan'] = (page(f'''
<div class="pill" style="background:var(--yellow);color:var(--ink)">A working plan</div>
<div class="d" style="font-size:80px;margin-top:34px;color:#fff">Local SEO in Delhi: <span class="hl">the first 90 days</span></div>
<div style="position:relative;display:flex;gap:34px;margin-top:60px">
  <div style="position:absolute;left:12%;right:12%;top:28px;height:8px;background:#fff;border-radius:4px"></div>
  {cards}
</div>
<div style="margin-top:50px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC};color:#CFC8E8">A typical order of work, not a ranking promise: timing depends on your category and competitors.</div><div style="background:#fff;border-radius:999px;padding:6px 20px">{LOGO}</div></div>
''', 'var(--ink)'), 'png')

for name, (html, ext) in g.items():
    open(f'{name}.html', 'w').write(html)
print(' '.join(f'{n}:{e}' for n, (h, e) in g.items()))
