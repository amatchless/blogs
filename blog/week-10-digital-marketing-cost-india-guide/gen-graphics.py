"""Week 10 graphics. Run from a copy of templates/graphics (needs base.css, gen.py, logo.py, render.js):
python3 gen-graphics.py  -> writes <name>.html files and prints the render.js arguments."""
import sys
sys.path.insert(0, '.')
from logo import LOGO, STAR
from gen import page

g = {}
SRC = 'font-size:22px;color:var(--muted);width:1080px;line-height:1.35'
INK = '#0E0B1F'


def star(size, color):
    return STAR.replace('width="46" height="46"', f'width="{size}" height="{size}"').replace('#5B2EFF', color)


def coin(size, bg='var(--yellow)'):
    return (f'<div class="d" style="width:{size}px;height:{size}px;border-radius:50%;background:{bg};border:5px solid var(--ink);'
            f'box-shadow:6px 6px 0 var(--ink);display:flex;align-items:center;justify-content:center;font-size:{int(size*.55)}px">₹</div>')


# ---------- Featured image: "the budget calculator" (light pink with rupee pattern; all text inside x 320..1280) ----------
pattern = ''.join(
    f'<text x="{(i * 173) % 1600}" y="{60 + (i * 271) % 960}" font-family="Bricolage Grotesque" font-weight="800" font-size="{40 + (i % 3) * 14}" '
    f'fill="#0E0B1F" fill-opacity=".07" transform="rotate({(i % 5 - 2) * 8} {(i * 173) % 1600} {60 + (i * 271) % 960})">₹</text>'
    for i in range(60))
keys = [('SEO', 'var(--mint)', INK), ('ADS', 'var(--pink)', '#fff'), ('+', '#fff', INK),
        ('SOCIAL', 'var(--yellow)', INK), ('CONTENT', '#C9BEFF', INK), ('+', '#fff', INK),
        ('CREATORS', '#fff', INK), ('GST', '#fff', INK), ('=', 'var(--purple)', '#fff')]
keypad = ''.join(
    f'<div class="d" style="background:{bg};color:{fc};border:4px solid var(--ink);border-radius:18px;box-shadow:0 6px 0 var(--ink);'
    f'height:74px;display:flex;align-items:center;justify-content:center;font-size:{44 if len(t) == 1 else (19 if len(t) > 6 else 27)}px;letter-spacing:0">{t}</div>'
    for t, bg, fc in keys)
calc = f'''<div style="position:absolute;left:590px;top:345px;width:420px;transform:rotate(-4deg)">
  <div style="background:var(--ink);border:6px solid var(--ink);border-radius:46px;padding:26px 26px 30px;box-shadow:16px 16px 0 var(--purple)">
    <div style="display:flex;justify-content:space-between;align-items:center;color:#fff;font-weight:700;font-size:18px;letter-spacing:.12em;padding:0 6px 12px">
      <span>MONTHLY BUDGET</span><span style="display:flex;gap:6px"><i style="width:14px;height:14px;border-radius:50%;background:var(--pink)"></i><i style="width:14px;height:14px;border-radius:50%;background:var(--yellow)"></i><i style="width:14px;height:14px;border-radius:50%;background:var(--mint)"></i></span></div>
    <div style="background:#D9FBEF;border:4px solid #fff;border-radius:22px;padding:14px 22px 12px;text-align:right">
      <div style="font-size:20px;font-weight:700;color:var(--muted)">fees + ad spend</div>
      <div class="d" style="font-size:76px;letter-spacing:-.02em">₹ ? /mo</div></div>
    <div style="display:grid;grid-template-columns:1fr 1fr .7fr;gap:14px;margin-top:22px">{keypad}</div>
  </div></div>'''
g['digital-marketing-cost-in-india'] = (page(f'''
<svg style="position:absolute;left:0;top:0" width="1600" height="1000">{pattern}</svg>
<div style="position:absolute;left:70px;top:120px;transform:rotate(-12deg)">{coin(130)}</div>
<div style="position:absolute;left:150px;top:600px;transform:rotate(10deg)">{coin(96, 'var(--mint)')}</div>
<div style="position:absolute;right:80px;top:170px;transform:rotate(8deg)">{coin(110, 'var(--pink)')}</div>
<div style="position:absolute;right:120px;top:640px">{star(120, '#5B2EFF')}</div>
<div style="position:absolute;left:60px;top:870px">{star(64, '#FF4F9A')}</div>
<div style="position:absolute;right:50px;top:40px">{star(70, '#5B2EFF')}</div>
<div style="position:absolute;left:320px;top:44px;width:960px;text-align:center">
  <div class="tag" style="background:var(--ink);color:#fff;font-size:24px;letter-spacing:.08em;text-transform:uppercase">2027 budget guide</div>
  <div class="d" style="font-size:96px;margin-top:18px">Digital marketing</div>
  <div class="d" style="font-size:96px;margin-top:4px"><span class="hl">cost</span> in India</div>
</div>
{calc}
<div style="position:absolute;left:330px;top:430px;width:250px;transform:rotate(-5deg)">
  <div class="card" style="padding:18px 22px;border-radius:24px;box-shadow:8px 8px 0 var(--pink);font-size:26px;font-weight:700;line-height:1.2">Retainer, project, hourly or % of ad spend?</div></div>
<div style="position:absolute;left:1018px;top:560px;width:245px;transform:rotate(4deg)">
  <div class="card" style="padding:18px 22px;border-radius:24px;background:var(--yellow);font-size:26px;font-weight:700;line-height:1.2">What starter, growth and scale packages include</div></div>
<div style="position:absolute;left:340px;top:880px;background:#fff;border:4px solid var(--ink);border-radius:999px;padding:6px 24px">{LOGO}</div>
''', '#FFD3E6', 1000), 'jpg')

# ---------- 1. Direct answer: tier staircase ----------
tiers = [('Starter', '1 channel', '₹10,000 – 25,000', 'var(--mint)', INK, 300),
         ('Growth', '2–3 channels', '₹25,000 – 60,000', 'var(--yellow)', INK, 430),
         ('Scale', 'Full funnel', '₹60,000 – 1,20,000', 'var(--pink)', '#fff', 560),
         ('Dedicated team', 'Creative, attribution, automation', '₹1,20,000 – 2,50,000+', 'var(--purple)', '#fff', 690)]
bars = ''.join(f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end">
  <div style="height:{h}px;background:{c};color:{fc};border:5px solid var(--ink);border-radius:30px 30px 0 0;box-shadow:8px 0 0 var(--ink);padding:26px 24px;display:flex;flex-direction:column">
    <div style="font-weight:700;font-size:22px;letter-spacing:.08em;text-transform:uppercase;opacity:.85">{s}</div>
    <div class="d" style="font-size:46px;margin-top:8px">{t}</div>
    <div style="flex:1"></div>
    <div class="d" style="font-size:36px;line-height:1.05">{r}</div><div style="font-size:21px;margin-top:6px;font-weight:700">a month in fees</div></div></div>''' for t, s, r, c, fc, h in tiers)
g['digital-marketing-cost-in-india-2027'] = (page(f'''
<div class="pill">India · checked Dec 2026</div>
<div class="d" style="font-size:80px;margin-top:34px">How much does <span class="hl">digital marketing</span> cost in India?</div>
<div style="display:flex;gap:22px;margin-top:56px;align-items:flex-end;border-bottom:6px solid var(--ink)">{bars}</div>
<div style="display:flex;gap:18px;margin-top:34px;flex-wrap:wrap">
  <div class="tag" style="background:#fff;font-size:25px">+ ad spend paid to Google or Meta</div>
  <div class="tag" style="background:#fff;font-size:25px">+ 18% GST on most quotes</div>
  <div class="tag" style="background:var(--ink);color:#fff;font-size:25px">Small Delhi business, all in: ₹35,000 – 60,000</div></div>
<div style="margin-top:40px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Sources: upGrowth package tiers (updated 21 Dec 2026, market ranges); Singh Media Group, Delhi NCR (Sep 2026). Asking prices, not audited data.</div>{LOGO}</div>
''', 'var(--bg)'), 'png')

# ---------- 2. Pricing models ----------
models = [('Monthly retainer', 'SEO, social, content, ad management', 'Ask for numbered deliverables', 'var(--yellow)'),
          ('Project fee', 'Website, landing page, audit, automation set-up', 'e.g. 5–8 page WordPress site ₹35,000 – 90,000', 'var(--mint)'),
          ('Hourly / per task', 'Audits, consulting, small fixes', 'Agree a monthly cap on hours', '#fff'),
          ('% of ad spend', 'Google and Meta ads, often “% or minimum, whichever is higher”', 'Meta: 10–20% or ₹8,000 – 60,000+ flat', 'var(--pink)')]
mc = ''.join(f'''<div style="background:{c};border:5px solid var(--ink);border-radius:32px;padding:34px 36px;box-shadow:10px 10px 0 var(--ink)">
  <div class="d" style="width:72px;height:72px;border-radius:50%;background:#fff;border:4px solid var(--ink);display:flex;align-items:center;justify-content:center;font-size:40px">{i+1}</div>
  <div class="d" style="font-size:50px;margin-top:18px">{t}</div>
  <div style="font-size:27px;margin-top:12px;line-height:1.3"><b>Used for:</b> {u}</div>
  <div style="font-size:25px;margin-top:14px;line-height:1.3;background:rgba(255,255,255,.6);border:3px dashed var(--ink);border-radius:16px;padding:12px 16px">{n}</div></div>''' for i, (t, u, n, c) in enumerate(models))
g['digital-marketing-pricing-models-india'] = (page(f'''
<div class="pill" style="background:var(--yellow);color:var(--ink)">Pricing models</div>
<div class="d" style="font-size:80px;margin-top:34px;color:#fff">4 ways agencies <span class="hl" style="background:var(--pink)">charge</span> in India</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:34px;margin-top:54px">{mc}</div>
<div style="margin-top:40px;background:#fff;border:5px solid var(--ink);border-radius:24px;padding:18px 26px;font-size:28px;font-weight:700">Amatchless Meta ads: 15% of ad budget or ₹5,000, whichever is higher. On ₹1 lakh = ₹15,000.</div>
<div style="margin-top:36px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC};color:#E6E1FF">Sources: Singh Media Group (Sep 2026); VoidMatrix Technology (29 Sep 2026).</div><div style="background:#fff;border-radius:999px;padding:6px 20px">{LOGO}</div></div>
''', 'var(--purple)'), 'png')

# ---------- 3. Cost by channel ----------
chans = [('SEO', '₹15,000 – 45,000 /mo', 'Delhi local SEO', 'From ₹25,000', 'var(--mint)'),
         ('Google Ads mgmt', '₹15,000 – 35,000 /mo', '+ clicks ₹15 – 40 local, ₹100+ B2B', 'On scope', 'var(--yellow)'),
         ('Meta ads mgmt', '₹8,000 – 60,000+ /mo', 'or 10 – 20% of ad spend', '15% or ₹5,000 min', 'var(--pink)'),
         ('Content', '₹8,000 – 30,000 /mo', 'per-article pricing common', 'In SEO scope', '#fff'),
         ('Social media', '₹18,000 – 35,000 /mo', '2 platforms, 12 – 16 posts', 'From ₹20,000', '#C9BEFF'),
         ('Influencers', '₹8,000 – 80,000', 'per micro-creator post', 'On scope', 'var(--yellow)'),
         ('Email / WhatsApp', '₹5,000 – 25,000 /mo', 'basic email to WhatsApp automation', 'On scope', 'var(--mint)'),
         ('Website', '₹35,000 – 90,000', 'one-time, 5 – 8 page WordPress', 'From ₹15,000', '#fff')]
rows = ''.join(f'''<div style="display:grid;grid-template-columns:330px 1fr 290px;align-items:center;gap:22px;background:#fff;border:4px solid var(--ink);border-radius:24px;padding:14px 18px;box-shadow:6px 6px 0 var(--ink)">
  <div class="d" style="background:{c};border:3px solid var(--ink);border-radius:16px;padding:14px 18px;font-size:33px">{t}</div>
  <div><div class="d" style="font-size:38px;letter-spacing:-.02em">{r}</div><div style="font-size:22px;color:var(--muted);margin-top:4px">{n}</div></div>
  <div style="background:#F1EDFF;border:3px solid var(--purple);border-radius:16px;padding:10px 14px"><div style="font-weight:700;font-size:16px;letter-spacing:.08em;color:var(--purple)">AMATCHLESS</div><div style="font-weight:700;font-size:25px">{a}</div></div></div>''' for t, r, n, a, c in chans)
g['digital-marketing-cost-by-channel-india'] = (page(f'''
<div class="pill">Cost by channel · fees excl. ad spend</div>
<div class="d" style="font-size:76px;margin-top:34px">What each <span class="hl">channel</span> costs in India</div>
<div style="display:flex;flex-direction:column;gap:16px;margin-top:46px">{rows}</div>
<div style="margin-top:38px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Sources: Singh Media Group (Sep 2026), VoidMatrix (Sep 2026), upGrowth calculator and influencer pricing (Dec 2026), Mayank Digital Labs (Aug 2026). Most quotes exclude 18% GST.</div>{LOGO}</div>
''', '#E9E4FF'), 'png')

# ---------- 4. Budget by business stage ----------
stages = [('Local business', 'Clinic, salon, coaching, restaurant', ['Local SEO + Google Business Profile', 'Reviews', 'Optional small-radius ads'], '₹15,000 – 45,000', '₹20,000 – 40,000 if running Meta ads', 'var(--mint)', INK),
          ('D2C brand', 'Sells online, visual products', ['Meta ads + creative testing', 'Creators', 'E-commerce SEO, email, WhatsApp'], '₹35,000 – 80,000 SEO + ads mgmt', '₹40,000 – 1,00,000+ to start', 'var(--pink)', '#fff'),
          ('B2B / SaaS', 'Fewer, bigger deals', ['SEO + useful content', 'Google search ads', 'LinkedIn'], '₹40,000 – 1,00,000+ SEO', '₹50,000 – 1,20,000+ search ads', 'var(--purple)', '#fff')]
sc = ''.join(f'''<div class="card" style="flex:1;padding:0;overflow:hidden;display:flex;flex-direction:column">
  <div style="background:{c};color:{fc};padding:26px 30px;border-bottom:5px solid var(--ink)"><div class="d" style="font-size:50px">{t}</div><div style="font-size:23px;margin-top:6px;font-weight:700;opacity:.9">{s}</div></div>
  <div style="padding:24px 30px 30px;display:flex;flex-direction:column;gap:12px;flex:1">
    {''.join(f'<div style="display:flex;gap:12px;align-items:flex-start;font-size:25px;font-weight:500;line-height:1.25"><span style="width:16px;height:16px;flex:none;margin-top:8px;border-radius:50%;background:var(--ink)"></span>{x}</div>' for x in mix)}
    <div style="flex:1"></div>
    <div style="border-top:4px dashed var(--ink);padding-top:16px"><div style="font-weight:700;font-size:18px;letter-spacing:.08em;color:var(--muted)">FEES A MONTH</div><div class="d" style="font-size:32px;margin-top:4px">{f}</div></div>
    <div><div style="font-weight:700;font-size:18px;letter-spacing:.08em;color:var(--muted)">AD SPEND</div><div style="font-weight:700;font-size:25px;margin-top:4px">{a}</div></div>
  </div></div>''' for t, s, mix, f, a, c, fc in stages)
g['digital-marketing-budget-by-business-stage'] = (page(f'''
<div class="pill">Budget by stage</div>
<div class="d" style="font-size:78px;margin-top:34px">Your <span class="hl" style="background:var(--pink)">digital marketing budget</span> by business stage</div>
<div style="display:flex;gap:28px;margin-top:52px;align-items:stretch">{sc}</div>
<div style="margin-top:40px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Sources: Singh Media Group (Sep 2026); upGrowth SEO and PPC benchmarks; VoidMatrix (29 Sep 2026). Planning ranges, not quotes.</div>{LOGO}</div>
''', '#DFFAF0'), 'png')

# ---------- 5. ROAS worksheet ----------
steps = [('1', 'Break-even ROAS', '1 ÷ gross margin', '1 ÷ 0.60 = 1.67'),
         ('2', 'Sales target from ads', 'what you want ads to bring in', '₹3,00,000'),
         ('3', 'Expected ROAS', 'your data, or a cautious guess', '2.5 (assumption)'),
         ('4', 'Ad spend', 'sales target ÷ expected ROAS', '₹1,20,000'),
         ('5', 'Fees + extras', 'ads mgmt 15% + creative + SEO', '₹18,000 + ₹20,000 + ₹25,000'),
         ('6', 'Total budget', 'then check blended ROAS', '≈ ₹1,83,000 (ROAS ≈ 1.64)')]
st = ''.join(f'''<div style="display:grid;grid-template-columns:86px 1fr 470px;gap:24px;align-items:center;padding:18px 0;border-top:3px solid #E4DFF2">
  <div class="d" style="width:70px;height:70px;border-radius:50%;background:{'var(--yellow)' if n != '6' else 'var(--pink)'};border:4px solid var(--ink);display:flex;align-items:center;justify-content:center;font-size:38px;color:var(--ink)">{n}</div>
  <div><div class="d" style="font-size:38px">{t}</div><div style="font-size:23px;color:var(--muted);margin-top:4px">{f}</div></div>
  <div style="background:{'#F1EDFF' if n != '6' else 'var(--ink)'};color:{'var(--ink)' if n != '6' else '#fff'};border:4px solid var(--ink);border-radius:18px;padding:14px 20px;font-family:'Bricolage Grotesque';font-weight:800;font-size:30px;text-align:right">{v}</div></div>''' for n, t, f, v in steps)
g['digital-marketing-budget-worksheet-roas'] = (page(f'''
<div class="pill" style="background:var(--yellow);color:var(--ink)">Worksheet</div>
<div class="d" style="font-size:78px;margin-top:34px;color:#fff">Build your budget with <span class="hl" style="background:var(--pink)">ROAS maths</span></div>
<div class="card" style="margin-top:50px;padding:20px 40px 24px;box-shadow:12px 12px 0 var(--mint)">
  <div style="display:grid;grid-template-columns:86px 1fr 470px;gap:24px;padding:6px 0 12px;font-weight:700;font-size:20px;letter-spacing:.08em;color:var(--purple)"><span>STEP</span><span>WHAT TO WORK OUT</span><span style="text-align:right">EXAMPLE: D2C BRAND</span></div>
  {st}
</div>
<div style="margin-top:40px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC};color:#E6E1FF">Worked example with an assumed ROAS, not a promise. Fees: Amatchless Meta ads 15% and SEO from ₹25,000; creative mid-point of VoidMatrix's ₹10,000 – 30,000.</div><div style="background:#fff;border-radius:999px;padding:6px 20px">{LOGO}</div></div>
''', INK), 'png')

for name, (html, ext) in g.items():
    open(f'{name}.html', 'w').write(html)
print(' '.join(f'{n}:{e}' for n, (h, e) in g.items()))
