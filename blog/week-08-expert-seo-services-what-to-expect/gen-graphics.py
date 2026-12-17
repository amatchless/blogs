"""Week 8 graphics. Run from a copy of templates/graphics (needs base.css, gen.py, logo.py, render.js):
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
LILAC = '#C9BEFF'


def bubble(s=90, fill='#fff', txt='AI'):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 40 40" style="flex:none"><path d="M6 6h28a3 3 0 0 1 3 3v17a3 3 0 0 1-3 3H17l-8 7v-7H6a3 3 0 0 1-3-3V9a3 3 0 0 1 3-3z" '
            f'fill="{fill}" stroke="#0E0B1F" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<text x="20" y="22" text-anchor="middle" font-family="Bricolage Grotesque" font-weight="800" font-size="11" fill="#0E0B1F">{txt}</text></svg>')


def pencil(w=320):
    return (f'<svg width="{w}" height="{w//6}" viewBox="0 0 120 20"><rect x="14" y="3" width="86" height="14" fill="#FFE14D" stroke="#0E0B1F" stroke-width="2.4"/>'
            '<rect x="100" y="3" width="14" height="14" rx="3" fill="#FF4F9A" stroke="#0E0B1F" stroke-width="2.4"/>'
            '<path d="M14 3 L2 10 L14 17Z" fill="#F4D7B0" stroke="#0E0B1F" stroke-width="2.4" stroke-linejoin="round"/><path d="M2 10 L6 8 L6 12Z" fill="#0E0B1F"/></svg>')


def box(state):
    if state == 'done':
        return f'<div style="width:58px;height:58px;flex:none;border-radius:14px;background:var(--mint);border:4px solid var(--ink);display:flex;align-items:center;justify-content:center">{CHECK}</div>'
    return '<div style="width:58px;height:58px;flex:none;border-radius:14px;background:#fff;border:4px solid var(--ink)"></div>'


# ---------- Featured image: "clipboard checklist on graph paper" (lilac grid; all text inside x 320..1280) ----------
grid = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="1000" stroke="#0E0B1F" stroke-opacity="{.16 if x % 200 == 0 else .07}" stroke-width="2"/>' for x in range(0, 1601, 40)) + \
       ''.join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#0E0B1F" stroke-opacity="{.16 if y % 200 == 0 else .07}" stroke-width="2"/>' for y in range(0, 1001, 40))
rows = [('done', 'Month 1', 'Audit and quick fixes'), ('done', 'Months 2–3', 'Pages and content'),
        ('open', 'Months 4–6', 'Authority + AI answers')]
rowh = ''.join(f'''<div style="display:flex;align-items:center;gap:22px;padding:18px 0;border-top:{'0' if i == 0 else '3px dashed #CFC8E8'}">
  {box(s)}<div style="font-weight:700;font-size:25px;text-transform:uppercase;letter-spacing:.06em;width:200px;flex:none;white-space:nowrap;color:var(--muted)">{m}</div>
  <div style="font-weight:700;font-size:34px;line-height:1.1">{t}</div></div>''' for i, (s, m, t) in enumerate(rows))
g['expert-seo-services-what-to-expect'] = (page(f'''
<svg style="position:absolute;left:0;top:0" width="1600" height="1000">{grid}</svg>
<div style="position:absolute;left:70px;top:150px;transform:rotate(-12deg)">{bubble(150, 'var(--yellow)', 'AI')}</div>
<div style="position:absolute;left:110px;top:560px;transform:rotate(8deg)">{STAR.replace('width="46" height="46"', 'width="120" height="120"').replace('#5B2EFF', '#FF4F9A')}</div>
<div style="position:absolute;right:70px;top:110px;transform:rotate(10deg)">{bubble(130, 'var(--mint)', 'SEO')}</div>
<div style="position:absolute;right:20px;top:690px;transform:rotate(-38deg)">{pencil(330)}</div>
<div style="position:absolute;left:30px;top:860px;transform:rotate(14deg)">{STAR.replace('width="46" height="46"', 'width="70" height="70"').replace('#5B2EFF', '#FFE14D')}</div>
<div style="position:absolute;left:320px;top:52px;width:960px;text-align:center">
  <div class="tag" style="background:var(--ink);color:#fff;font-size:24px;letter-spacing:.08em;text-transform:uppercase">2026 retainer checklist</div>
  <div class="d" style="font-size:112px;margin-top:22px"><span class="hl" style="background:var(--purple)">Expert SEO</span> services</div>
  <div style="font-size:38px;font-weight:700;margin-top:18px">Monthly deliverables for rankings and AI answers</div>
</div>
<div style="position:absolute;left:390px;top:405px;width:820px;transform:rotate(-1.5deg)">
  <div style="position:absolute;left:310px;top:-34px;width:200px;height:68px;background:var(--ink);border-radius:18px;z-index:3;display:flex;align-items:center;justify-content:center">
    <div style="width:70px;height:20px;border-radius:10px;background:{LILAC}"></div></div>
  <div class="card" style="padding:52px 48px 30px;border-radius:30px;box-shadow:14px 14px 0 var(--ink)">
    {rowh}
    <div style="display:flex;justify-content:space-between;align-items:center;margin-top:10px;border-top:3px solid var(--ink);padding-top:20px">
      <div class="tag" style="background:var(--pink);color:#fff;font-size:24px">No #1 guarantees</div>{LOGO}</div>
  </div>
</div>
''', LILAC, 1000), 'jpg')

# ---------- 1. Core deliverables ----------
areas = [('Technical', 'var(--yellow)', 'Crawling, indexing, speed, mobile, redirects', 'Audit + monthly fix log'),
         ('On-page', 'var(--mint)', 'Titles, headings, copy, internal links', 'Keyword-to-page map'),
         ('Content', 'var(--pink)', 'Service, location and guide pages', 'Calendar + published URLs'),
         ('Authority', 'var(--purple)', 'Earned links and mentions', 'Named list of links gained'),
         ('Reporting', '#fff', 'Search Console, leads, AI checks', 'Plain-language report + call')]
cols = ''.join(f'''<div class="card" style="flex:1;padding:0;overflow:hidden;display:flex;flex-direction:column">
  <div style="background:{c};color:{'#fff' if c == 'var(--purple)' or c == 'var(--pink)' else 'var(--ink)'};padding:24px 22px;border-bottom:5px solid var(--ink)">
    <div style="font-weight:700;font-size:22px;letter-spacing:.08em;opacity:.8">0{i+1}</div><div class="d" style="font-size:44px;margin-top:6px">{t}</div></div>
  <div style="padding:24px 22px 28px;display:flex;flex-direction:column;flex:1">
    <div style="font-size:26px;line-height:1.3;flex:1">{w}</div>
    <div style="margin-top:22px;font-weight:700;font-size:20px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)">You should see</div>
    <div style="display:flex;gap:10px;align-items:flex-start;margin-top:8px;font-weight:700;font-size:24px;line-height:1.25">{SCHK}<span>{s}</span></div></div></div>'''
               for i, (t, c, w, s) in enumerate(areas))
g['expert-seo-services-core-deliverables'] = (page(f'''
<div class="pill">What a retainer covers</div>
<div class="d" style="font-size:80px;margin-top:34px">Expert SEO services: <span class="hl" style="background:var(--pink)">five areas</span>, none missing</div>
<div style="display:flex;gap:22px;margin-top:56px;align-items:stretch">{cols}</div>
<div style="margin-top:48px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Links are earned, not bought: Google’s spam policies list “buying or selling links for ranking purposes” as link spam.</div>{LOGO}</div>
''', 'var(--bg)'), 'png')

# ---------- 2. AI answers checklist ----------
steps = [('Indexable and quotable', 'Indexed, snippet-eligible, clear answers up top'), ('Right bots let in', 'robots.txt and firewall allow search crawlers'),
         ('One clear entity', 'Same name, service, place everywhere'), ('Honest structured data', 'Only what the page actually shows'),
         ('Cited elsewhere', 'Mentions in directories, press, reviews'), ('Tracked monthly', 'Search Console AI query groups + spot checks')]
tiles = ''.join(f'''<div style="display:flex;gap:18px;align-items:center;background:#fff;border:4px solid var(--ink);border-radius:24px;padding:20px 24px;box-shadow:6px 6px 0 var(--ink)">
  <div class="d" style="width:64px;height:64px;flex:none;border-radius:50%;background:var(--yellow);border:4px solid var(--ink);display:flex;align-items:center;justify-content:center;font-size:34px">{i+1}</div>
  <div><div style="font-weight:700;font-size:30px;line-height:1.1">{a}</div><div style="font-size:23px;color:var(--muted);margin-top:6px">{b}</div></div></div>''' for i, (a, b) in enumerate(steps))
g['seo-for-ai-answers-checklist'] = (page(f'''
<div class="pill" style="background:var(--yellow);color:var(--ink)">New in 2026</div>
<div class="d" style="font-size:80px;margin-top:34px;color:#fff">Showing up in <span class="hl" style="background:var(--pink)">AI answers</span></div>
<div style="font-size:32px;color:#E6E1FF;margin-top:18px;font-weight:500">Google: optimising for AI search “is still SEO”. No special markup needed.</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:48px">{tiles}</div>
<div style="margin-top:46px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC};color:#E6E1FF">Sources: Google Search Central, “AI features and your website”; OpenAI, “Overview of OpenAI crawlers” (OAI-SearchBot).</div><div style="background:#fff;border-radius:999px;padding:6px 20px">{LOGO}</div></div>
''', 'var(--purple)'), 'png')

# ---------- 3. Month-by-month checklist ----------
phases = [('Month 1', 'Audit and access', 'var(--yellow)', ['Access in your name', 'Technical audit + fixes', 'Keyword-to-page map', 'Lead tracking + baseline']),
          ('Months 2–3', 'Pages and content', 'var(--mint)', ['Service pages improved', 'Missing pages added', '2–6 guides a month', 'Structured data that matches']),
          ('Months 4–6', 'Authority and AI', 'var(--pink)', ['Links and mentions earned', 'Old content refreshed', 'Monthly AI answer checks', 'Six-month review + plan'])]
cards = ''.join(f'''<div style="flex:1;position:relative">
  <div style="width:64px;height:64px;border-radius:50%;background:{c};border:5px solid var(--ink);margin:0 auto;position:relative;z-index:2"></div>
  <div class="card" style="margin-top:24px;padding:30px 30px 34px;box-shadow:10px 10px 0 {c}">
    <div style="font-weight:700;font-size:24px;text-transform:uppercase;letter-spacing:.08em;color:var(--muted)">{d}</div>
    <div class="d" style="font-size:48px;margin-top:8px">{t}</div>
    <ul style="list-style:none;font-size:27px;line-height:1.25;margin-top:10px">{''.join(f'<li style="display:flex;gap:12px;align-items:flex-start;margin-top:14px">{SCHK}<span>{x}</span></li>' for x in xs)}</ul>
  </div></div>''' for d, t, c, xs in phases)
g['expert-seo-services-month-by-month-checklist'] = (page(f'''
<div class="pill">Month by month</div>
<div class="d" style="font-size:80px;margin-top:34px">The first six months of <span class="hl">expert SEO</span></div>
<div style="position:relative;display:flex;gap:34px;margin-top:60px">
  <div style="position:absolute;left:12%;right:12%;top:28px;height:8px;background:var(--ink);border-radius:4px"></div>
  {cards}
</div>
<div style="margin-top:50px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">A typical order of work, not a ranking promise. Google: some changes show in hours, others take several months.</div>{LOGO}</div>
''', 'var(--yellow)'.replace('var(--yellow)', '#FFF6C7')), 'png')

# ---------- 4. Green flags vs red flags ----------
pairs = [('Proof', 'Named case studies, a reference you can call', 'Rankings screenshots with the domain hidden'),
         ('Reporting', 'What was done, leads, what’s next', '40 pages of keyword positions'),
         ('Access', 'Your accounts, their user access', 'They own your Search Console or profile'),
         ('Links', 'Earned, named sites', '“50 backlinks a month” from unnamed sites'),
         ('Promises', 'A plan and honest timelines', 'Guaranteed #1 ranking or date')]
rws = ''.join(f'''<div style="display:grid;grid-template-columns:200px 1fr 1fr;gap:18px;align-items:stretch;margin-top:16px">
  <div class="d" style="font-size:36px;display:flex;align-items:center">{a}</div>
  <div style="background:#E3FBF2;border:4px solid var(--ink);border-radius:20px;padding:16px 20px;display:flex;gap:12px;align-items:center;font-size:25px;font-weight:500">{SCHK}<span>{gd}</span></div>
  <div style="background:#FFE3EF;border:4px solid var(--ink);border-radius:20px;padding:16px 20px;display:flex;gap:12px;align-items:center;font-size:25px;font-weight:500">{CROSS}<span>{bd}</span></div></div>''' for a, gd, bd in pairs)
g['professional-seo-services-india-red-flags'] = (page(f'''
<div class="pill">How to judge a provider</div>
<div class="d" style="font-size:76px;margin-top:34px">Professional SEO services in India: <span class="hl" style="background:var(--pink)">green vs red flags</span></div>
<div style="display:grid;grid-template-columns:200px 1fr 1fr;gap:18px;margin-top:46px">
  <div></div><div class="tag" style="background:var(--mint);text-align:center">Green flag</div><div class="tag" style="background:var(--pink);color:#fff;text-align:center">Red flag</div></div>
{rws}
<div style="margin-top:44px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Google: “No one can guarantee a #1 ranking on Google.” Give a new SEO read access to Search Console first.</div>{LOGO}</div>
''', 'var(--bg)'), 'png')

# ---------- 5. Retainer cost India ----------
tiers = [('Basic local SEO', '₹10,000 – 20,000', 'One location, low competition', 'var(--mint)', 46),
         ('Standard SEO', '₹20,000 – 50,000', 'Content + technical work, moderate competition', 'var(--yellow)', 62),
         ('Advanced SEO', '₹50,000 – 1,00,000+', 'Competitive, multi-location or e-commerce', 'var(--pink)', 100)]
bars = ''.join(f'''<div style="display:flex;align-items:center;gap:26px;margin-top:26px">
  <div style="width:330px;flex:none"><div class="d" style="font-size:40px">{n}</div><div style="font-size:22px;color:var(--muted);margin-top:6px">{d}</div></div>
  <div style="flex:1"><div style="width:{w}%;background:{c};border:4px solid var(--ink);border-radius:20px;padding:20px 26px;box-shadow:6px 6px 0 var(--ink)">
    <div class="d" style="font-size:44px;white-space:nowrap">{p}<span style="font-family:DM Sans;font-weight:500;font-size:24px"> /month</span></div></div></div></div>''' for n, p, d, c, w in tiers)
g['seo-retainer-cost-india-2026'] = (page(f'''
<div class="pill">Delhi asking prices · 2026</div>
<div class="d" style="font-size:80px;margin-top:34px">What an SEO retainer <span class="hl">costs in India</span></div>
<div style="margin-top:30px">{bars}</div>
<div style="display:flex;gap:20px;margin-top:44px;flex-wrap:wrap">
  <div class="tag" style="background:#fff;font-size:24px">+ 18% GST: most agencies quote without it</div>
  <div class="tag" style="background:#fff;font-size:24px">AI search work: often scoped separately</div>
  <div class="tag" style="background:var(--purple);color:#fff;font-size:24px">Amatchless SEO from ₹25,000 a month</div>
</div>
<div style="margin-top:44px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Source: ZestRank, “SEO packages and pricing in Delhi” (updated 21 Nov 2026), excl. GST. Asking prices, not audited data.</div>{LOGO}</div>
''', '#E9E4FF'), 'png')

for name, (html, ext) in g.items():
    open(f'{name}.html', 'w').write(html)
print(' '.join(f'{n}:{e}' for n, (h, e) in g.items()))
