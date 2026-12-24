"""Week 9 graphics. Run from a copy of templates/graphics (needs base.css, gen.py, logo.py, render.js):
python3 gen-graphics.py  -> writes <name>.html files and prints the render.js arguments."""
import math
import sys
sys.path.insert(0, '.')
from logo import LOGO, STAR
from gen import page, CHECK

g = {}
SCHK = CHECK.replace('width="40" height="40"', 'width="34" height="34" style="flex:none"')
SRC = 'font-size:22px;color:var(--muted);width:1080px;line-height:1.35'
INK = '#0E0B1F'


def star(size, color):
    return STAR.replace('width="46" height="46"', f'width="{size}" height="{size}"').replace('#5B2EFF', color)


def drop(size, color):
    return (f'<svg width="{size}" height="{int(size*1.35)}" viewBox="0 0 40 54"><path d="M20 2 C26 16 37 26 37 36 A17 17 0 0 1 3 36 C3 26 14 16 20 2Z" '
            f'fill="{color}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></svg>')


# ---------- Featured image: "the digital marketing umbrella" (ink night sky with rain; all text inside x 320..1280) ----------
rain = ''
for i in range(70):
    x = (i * 137) % 1600
    y = (i * 263) % 1000
    c = ['#5B2EFF', '#FF4F9A', '#3DEBB0', '#FFE14D'][i % 4]
    rain += f'<line x1="{x}" y1="{y}" x2="{x-14}" y2="{y+46}" stroke="{c}" stroke-opacity=".32" stroke-width="4" stroke-linecap="round"/>'
CX, CY, R = 800, 735, 385
wedges = [('Ads', '#FF4F9A', '#fff'), ('Social', '#3DEBB0', INK), ('SEO', '#FFE14D', INK), ('Content', '#5B2EFF', '#fff'), ('Email', '#FBFAFF', INK)]
canopy, labels = '', ''
for i, (t, fill, tc) in enumerate(wedges):
    a1, a2 = math.radians(180 + 36 * i), math.radians(180 + 36 * (i + 1))
    p1 = (CX + R * math.cos(a1), CY + R * math.sin(a1))
    p2 = (CX + R * math.cos(a2), CY + R * math.sin(a2))
    canopy += (f'<path d="M{CX} {CY} L{p1[0]:.1f} {p1[1]:.1f} A{R} {R} 0 0 1 {p2[0]:.1f} {p2[1]:.1f} Z" fill="{fill}" '
               f'stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>')
    am = math.radians(180 + 36 * i + 18)
    rr = R * (0.66 if t != 'SEO' else 0.6)
    lx, ly = CX + rr * math.cos(am), CY + rr * math.sin(am)
    fs = 66 if t == 'SEO' else 34
    labels += (f'<text x="{lx:.0f}" y="{ly + fs*0.35:.0f}" text-anchor="middle" font-family="Bricolage Grotesque" font-weight="800" '
               f'font-size="{fs}" fill="{tc}" letter-spacing="-1">{t}</text>')
# scalloped hem: ink-coloured bites along the base line between rib ends
bites = ''.join(f'<ellipse cx="{CX - R + 80 * k + 40}" cy="{CY + 2}" rx="40" ry="16" fill="{INK}"/>' for k in range(10))
umbrella = f'''<svg style="position:absolute;left:0;top:0" width="1600" height="1000">
  <rect x="{CX-6}" y="{CY-R-46}" width="12" height="50" rx="6" fill="#fff" stroke="{INK}" stroke-width="4"/>
  {canopy}{bites}{labels}
  <path d="M{CX} {CY} L{CX} 915 A42 42 0 0 0 {CX+84} 915" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round"/>
  <path d="M{CX} {CY} L{CX} 915 A42 42 0 0 0 {CX+84} 915" fill="none" stroke="#FF4F9A" stroke-width="10" stroke-linecap="round"/>
</svg>'''
g['seo-marketing-vs-digital-marketing'] = (page(f'''
<svg style="position:absolute;left:0;top:0" width="1600" height="1000">{rain}</svg>
<div style="position:absolute;left:60px;top:300px;transform:rotate(-10deg)">{drop(110, 'var(--mint)')}</div>
<div style="position:absolute;left:150px;top:640px;transform:rotate(12deg)">{drop(80, 'var(--pink)')}</div>
<div style="position:absolute;right:70px;top:250px;transform:rotate(8deg)">{drop(100, 'var(--yellow)')}</div>
<div style="position:absolute;right:150px;top:640px">{star(120, '#5B2EFF')}</div>
<div style="position:absolute;left:40px;top:60px">{star(70, '#FFE14D')}</div>
<div style="position:absolute;right:40px;top:880px">{star(60, '#3DEBB0')}</div>
<div style="position:absolute;left:320px;top:36px;width:960px;text-align:center;color:#fff">
  <div class="tag" style="background:var(--yellow);color:var(--ink);font-size:24px;letter-spacing:.08em;text-transform:uppercase">Which one do you need?</div>
  <div class="d" style="font-size:88px;margin-top:16px"><span class="hl" style="background:var(--pink)">SEO</span> marketing vs</div>
  <div class="d" style="font-size:88px;margin-top:2px">digital marketing</div>
</div>
{umbrella}
<div style="position:absolute;left:895px;top:790px;width:360px;transform:rotate(3deg)">
  <div class="card" style="padding:18px 24px;border-radius:24px;box-shadow:8px 8px 0 var(--yellow);font-size:27px;font-weight:700;line-height:1.2">SEO is one channel under the digital marketing umbrella</div></div>
<div style="position:absolute;left:330px;top:880px;background:#fff;border:4px solid var(--ink);border-radius:999px;padding:6px 24px">{LOGO}</div>
''', INK, 1000), 'jpg')

# ---------- 1. Difference: SEO is one channel of digital marketing ----------
chans = [('Paid ads', 'Google and Meta ads. Fast, stops when the budget stops.', 'var(--pink)'),
         ('Social media', 'Instagram, LinkedIn, YouTube content and community.', 'var(--mint)'),
         ('Content', 'Guides, videos, case studies that answer questions.', 'var(--yellow)'),
         ('Email + WhatsApp', 'Follow-ups and offers to people who already know you.', '#fff'),
         ('Influencers', 'Creators who put you in front of their audience.', '#FFD3E6'),
         ('Website', 'The page every channel sends people to.', '#C9BEFF')]
chips = ''.join(f'''<div style="background:{c};border:4px solid var(--ink);border-radius:24px;padding:22px 24px;box-shadow:6px 6px 0 var(--ink)">
  <div class="d" style="font-size:34px">{t}</div><div style="font-size:22px;margin-top:8px;line-height:1.3;color:var(--ink)">{d}</div></div>''' for t, d, c in chans)
g['seo-marketing-vs-digital-marketing-difference'] = (page(f'''
<div class="pill">SEO vs digital marketing</div>
<div class="d" style="font-size:80px;margin-top:34px">SEO is <span class="hl">one channel</span> of digital marketing</div>
<div style="margin-top:50px;border:5px dashed var(--ink);border-radius:40px;padding:58px 36px 36px;position:relative;background:#F1EDFF">
  <div class="tag" style="position:absolute;top:-26px;left:40px;background:var(--ink);color:#fff;font-size:26px">Digital marketing: every online channel</div>
  <div style="display:grid;grid-template-columns:1.3fr 1fr 1fr 1fr;gap:20px">
    <div style="grid-row:span 2;background:var(--purple);color:#fff;border:5px solid var(--ink);border-radius:30px;padding:34px 32px;box-shadow:10px 10px 0 var(--ink)">
      <div style="font-weight:700;font-size:22px;letter-spacing:.08em;text-transform:uppercase;opacity:.85">Organic, earned</div>
      <div class="d" style="font-size:84px;margin-top:10px">SEO</div>
      <div style="font-size:27px;line-height:1.35;margin-top:16px">Google, Maps and AI answers. No cost per click. Slow to start, keeps working.</div>
      <div style="margin-top:22px;font-size:23px;background:rgba(255,255,255,.14);border-radius:16px;padding:14px 18px">Google: “no one can buy better placement in organic Search results”</div>
    </div>
    {chips}
  </div>
</div>
<div style="margin-top:44px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Source: Google, “How Search works: ads on Search”. Ads are labelled and sold separately from organic results.</div>{LOGO}</div>
''', 'var(--bg)'), 'png')

# ---------- 2. What an SEO marketing agency does each month ----------
weeks = [('Week 1', 'Review the data', 'Search Console, Analytics, leads: what moved, what slipped', 'var(--yellow)'),
         ('Week 2', 'Technical fixes', 'Broken pages, speed, indexing, crawler access', 'var(--mint)'),
         ('Week 3', 'Pages and content', 'Improve service pages, publish and update guides', '#FFD3E6'),
         ('Week 4', 'Authority + report', 'Links and mentions earned, plain-language report and call', '#fff')]
wk = ''.join(f'''<div style="flex:1;display:flex;flex-direction:column;align-items:center">
  <div class="d" style="width:110px;height:110px;border-radius:50%;background:{c};border:5px solid var(--ink);display:flex;align-items:center;justify-content:center;font-size:56px;position:relative;z-index:2">{i+1}</div>
  <div class="card" style="margin-top:26px;padding:26px 24px 30px;width:100%;flex:1">
    <div style="font-weight:700;font-size:22px;text-transform:uppercase;letter-spacing:.08em;color:var(--muted)">{w}</div>
    <div class="d" style="font-size:40px;margin-top:8px">{t}</div>
    <div style="font-size:24px;line-height:1.32;margin-top:12px">{d}</div></div></div>''' for i, (w, t, d, c) in enumerate(weeks))
g['seo-marketing-agency-monthly-work'] = (page(f'''
<div class="pill" style="background:var(--yellow);color:var(--ink)">Month to month</div>
<div class="d" style="font-size:80px;margin-top:34px;color:#fff">What an <span class="hl" style="background:var(--pink)">SEO marketing agency</span> does each month</div>
<div style="position:relative;display:flex;gap:26px;margin-top:56px;align-items:stretch">
  <div style="position:absolute;left:10%;right:10%;top:51px;height:8px;background:#fff;border-radius:4px"></div>
  {wk}
</div>
<div style="display:flex;align-items:center;gap:18px;margin-top:40px;color:#fff;font-size:28px;font-weight:700">
  <svg width="60" height="60" viewBox="0 0 24 24"><path d="M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3" fill="none" stroke="#FFE14D" stroke-width="2.6" stroke-linecap="round"/><path d="M18 2.5v4.5h-4.5M6 21.5V17h4.5" fill="none" stroke="#FFE14D" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
  Repeat every month. The six-month arc: audit, then pages and content, then authority.</div>
<div style="margin-top:40px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC};color:#E6E1FF">A typical monthly rhythm, not a ranking promise. Google: optimising for AI features “is still SEO”.</div><div style="background:#fff;border-radius:999px;padding:6px 20px">{LOGO}</div></div>
''', 'var(--purple)'), 'png')

# ---------- 3. Decision tree ----------
def q(n, text):
    return (f'<div style="display:flex;align-items:center;gap:22px;background:#fff;border:5px solid var(--ink);border-radius:28px;padding:22px 28px;box-shadow:8px 8px 0 var(--ink);width:760px">'
            f'<div class="d" style="width:70px;height:70px;flex:none;border-radius:50%;background:var(--yellow);border:4px solid var(--ink);display:flex;align-items:center;justify-content:center;font-size:40px">{n}</div>'
            f'<div style="font-weight:700;font-size:34px;line-height:1.15">{text}</div></div>')


def out(label, text, bg, fg='var(--ink)'):
    return (f'<div style="background:{bg};color:{fg};border:5px solid var(--ink);border-radius:28px;padding:20px 26px;width:560px">'
            f'<div style="font-weight:700;font-size:21px;text-transform:uppercase;letter-spacing:.08em;opacity:.85">{label}</div>'
            f'<div class="d" style="font-size:36px;margin-top:6px">{text}</div></div>')


def arrow(lbl):
    return (f'<div style="display:flex;align-items:center;gap:10px;width:150px;flex:none;justify-content:center">'
            f'<div class="tag" style="background:var(--ink);color:#fff;font-size:22px;padding:4px 16px">{lbl}</div>'
            f'<svg width="40" height="30" viewBox="0 0 40 30"><path d="M2 15h30M24 6l10 9-10 9" fill="none" stroke="#0E0B1F" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')


down = ('<div style="width:760px;display:flex;justify-content:center;align-items:center;gap:12px;height:74px">'
        '<svg width="30" height="56" viewBox="0 0 30 56"><path d="M15 2v44M6 38l9 10 9-10" fill="none" stroke="#0E0B1F" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        '<div class="tag" style="background:#fff;font-size:22px;padding:4px 16px">{}</div></div>')
rowst = 'display:flex;align-items:center'
g['seo-or-seo-plus-ads-decision-tree'] = (page(f'''
<div class="pill">Decision tree</div>
<div class="d" style="font-size:78px;margin-top:34px">SEO alone, or <span class="hl" style="background:var(--pink)">SEO plus ads?</span></div>
<div style="margin-top:50px">
  <div style="{rowst}">{q(1, 'Do people already search for what you sell?')}{arrow('No')}{out('Create demand first', 'Ads, social or creators + SEO for your brand name', 'var(--pink)', '#fff')}</div>
  {down.format('Yes')}
  <div style="{rowst}">{q(2, 'Do you need enquiries within 90 days?')}{arrow('Yes')}{out('Speed + base', 'SEO + paid search or Meta ads', 'var(--yellow)')}</div>
  {down.format('No')}
  <div style="{rowst}">{q(3, 'Do you sell something visual or impulse-led?')}{arrow('Yes')}{out('Show and search', 'SEO + Meta ads + social', 'var(--purple)', '#fff')}</div>
  {down.format('No')}
  <div style="{rowst}"><div style="width:760px;background:var(--mint);border:5px solid var(--ink);border-radius:28px;padding:22px 28px;box-shadow:8px 8px 0 var(--ink)">
    <div style="font-weight:700;font-size:21px;text-transform:uppercase;letter-spacing:.08em">Start here</div>
    <div class="d" style="font-size:46px;margin-top:6px">SEO alone. Review in six months.</div></div></div>
</div>
<div style="margin-top:46px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">A rule of thumb for small and mid-sized businesses, not a formula. Budget and competition change the answer.</div>{LOGO}</div>
''', '#FFF6C7'), 'png')

# ---------- 4. Cost of each set-up in India ----------
setups = [('SEO only', 'var(--mint)', [('Market', '₹20,000 – 50,000 a month (standard SEO)')], 'From ₹25,000 a month', 'No ad spend'),
          ('SEO + Meta ads', 'var(--yellow)', [('SEO', 'as in set-up 1'), ('Ads mgmt', '₹8,000 – 60,000+ flat, or 10–20% of spend')],
           'SEO from ₹25,000 + 15% of ad budget (min ₹5,000)', 'Ad spend to Meta: ₹20,000 – 40,000+ (local)'),
          ('SEO + ads + social', 'var(--pink)', [('Add social', '₹18,000 – 35,000 a month')], '+ social from ₹20,000 a month', 'Ad spend as before')]
sc = ''.join(f'''<div class="card" style="flex:1;padding:0;overflow:hidden;display:flex;flex-direction:column">
  <div style="background:{c};padding:24px 28px;border-bottom:5px solid var(--ink);color:{'#fff' if c == 'var(--pink)' else 'var(--ink)'}">
    <div style="font-weight:700;font-size:22px;letter-spacing:.08em;opacity:.85">SET-UP {i+1}</div><div class="d" style="font-size:46px;margin-top:6px">{t}</div></div>
  <div style="padding:24px 28px 28px;display:flex;flex-direction:column;gap:16px;flex:1">
    {''.join(f'<div><div style="font-weight:700;font-size:20px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)">{k}</div><div style="font-size:27px;font-weight:700;margin-top:4px;line-height:1.25">{v}</div></div>' for k, v in rows)}
    <div style="flex:1"></div>
    <div style="background:#F1EDFF;border:3px solid var(--ink);border-radius:18px;padding:14px 16px"><div style="font-weight:700;font-size:19px;text-transform:uppercase;letter-spacing:.06em;color:var(--purple)">Amatchless</div><div style="font-size:24px;font-weight:700;margin-top:4px;line-height:1.25">{am}</div></div>
    <div style="font-size:22px;color:var(--muted)">{sp}</div>
  </div></div>''' for i, (t, c, rows, am, sp) in enumerate(setups))
g['seo-and-digital-marketing-cost-india-2026'] = (page(f'''
<div class="pill">Delhi asking prices · Dec 2026</div>
<div class="d" style="font-size:78px;margin-top:34px">What SEO and <span class="hl">digital marketing</span> cost in India</div>
<div style="display:flex;gap:24px;margin-top:50px;align-items:stretch">{sc}</div>
<div style="margin-top:34px;display:flex;gap:18px;flex-wrap:wrap">
  <div class="tag" style="background:#fff;font-size:24px">Worked example: SEO + ₹50,000 Meta budget with us ≈ ₹82,500 a month incl. ad spend</div>
  <div class="tag" style="background:#fff;font-size:24px">Market prices usually exclude 18% GST</div></div>
<div style="margin-top:38px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Sources: ZestRank (updated 21 Nov 2026), VoidMatrix (29 Sep 2026), Singh Media Group (Sep 2026). Asking prices, not audited data.</div>{LOGO}</div>
''', '#E9E4FF'), 'png')

# ---------- 5. How SEO and paid ads work together (loop) ----------
nodes = [('Ads test fast', 'Which offer and words get clicks', 'var(--pink)', '#fff'),
         ('Winners become SEO pages', 'Long-term pages built on proven messages', 'var(--yellow)', INK),
         ('SEO pages land ads', 'Landing page experience is part of Quality Score', 'var(--mint)', INK),
         ('Visitors see ads again', 'Retarget people who read your guides', 'var(--purple)', '#fff'),
         ('Ads + creators grow searches', 'People Google your name, SEO catches them', '#fff', INK)]
LX, LY, RX, RY = 800, 400, 520, 290
pos = [(LX + RX * math.cos(math.radians(-90 + 72 * i)), LY + RY * math.sin(math.radians(-90 + 72 * i))) for i in range(5)]
nd = ''.join(f'''<div style="position:absolute;left:{x-175:.0f}px;top:{y-78:.0f}px;width:350px;background:{c};color:{tc};border:5px solid var(--ink);border-radius:26px;padding:16px 20px;box-shadow:7px 7px 0 #fff;text-align:center">
  <div class="d" style="font-size:34px">{t}</div><div style="font-size:21px;margin-top:6px;line-height:1.25">{d}</div></div>''' for (t, d, c, tc), (x, y) in zip(nodes, pos))
g['how-seo-and-paid-ads-work-together'] = (page(f'''
<div class="pill" style="background:var(--yellow);color:var(--ink)">One plan</div>
<div class="d" style="font-size:78px;margin-top:34px;color:#fff">How SEO and <span class="hl" style="background:var(--pink)">paid ads</span> feed each other</div>
<div style="position:relative;height:780px;margin-top:30px;margin-left:-110px;width:1600px">
  <svg style="position:absolute;left:0;top:0" width="1600" height="780">
    <ellipse cx="{LX}" cy="{LY}" rx="{RX}" ry="{RY}" fill="none" stroke="#fff" stroke-width="8" stroke-dasharray="22 18"/>
  </svg>
  <div style="position:absolute;left:{LX-120}px;top:{LY-60}px;width:240px;text-align:center;color:#fff">
    <div class="d" style="font-size:44px">One story</div><div style="font-size:22px;margin-top:6px;color:#E6E1FF">same claims and tone on site, ads and social</div></div>
  <div style="position:absolute;left:0;top:0;width:1600px;height:780px">{nd}</div>
</div>
<div style="margin-top:10px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC};color:#E6E1FF">Sources: Google Ads Help, “About Quality Score”; Google, “How Search works: ads on Search” (ads give no organic ranking boost).</div><div style="background:#fff;border-radius:999px;padding:6px 20px">{LOGO}</div></div>
''', INK), 'png')

for name, (html, ext) in g.items():
    open(f'{name}.html', 'w').write(html)
print(' '.join(f'{n}:{e}' for n, (h, e) in g.items()))
