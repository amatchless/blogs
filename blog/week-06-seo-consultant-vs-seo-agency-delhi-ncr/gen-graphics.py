"""Week 6 graphics. Run from a copy of templates/graphics (needs base.css, gen.py, logo.py, render.js):
python3 gen-graphics.py  -> writes <name>.html files and prints the render.js arguments."""
import sys
sys.path.insert(0, '.')
from logo import LOGO, STAR
from gen import page, CHECK

g = {}
SCHK = CHECK.replace('width="40" height="40"', 'width="34" height="34" style="flex:none"')
SRC = 'font-size:22px;color:var(--muted);width:1080px;line-height:1.35'


def person(s=90, body='#FFE14D', head='#fff'):
    """Simple avatar: head + shoulders, ink outline."""
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 60 60" style="flex:none">'
            f'<path d="M8 58 C8 42 18 35 30 35 C42 35 52 42 52 58 Z" fill="{body}" stroke="#0E0B1F" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<circle cx="30" cy="20" r="12" fill="{head}" stroke="#0E0B1F" stroke-width="3.5"/></svg>')


def big_star(s, col):
    return STAR.replace('width="46" height="46"', f'width="{s}" height="{s}"').replace('#5B2EFF', col)


# ---------- Featured image: "one expert vs a whole team" (diagonal yellow / purple split; text centre-safe x 320..1280) ----------
team = ''.join(f'<div style="margin-left:{-22 if i else 0}px">{person(100, c)}</div>'
               for i, c in enumerate(['#3DEBB0', '#FF4F9A', '#FFE14D', '#FFFFFF']))
g['seo-consultant-vs-seo-agency-delhi-ncr'] = (page(f'''
<svg style="position:absolute;left:0;top:0" width="1600" height="1000" viewBox="0 0 1600 1000">
  <polygon points="0,0 980,0 620,1000 0,1000" fill="#FFE14D"/>
  <polygon points="980,0 1600,0 1600,1000 620,1000" fill="#5B2EFF"/>
  <line x1="980" y1="0" x2="620" y2="1000" stroke="#0E0B1F" stroke-width="14"/>
  <g fill="#0E0B1F" opacity=".16">{''.join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x in range(40, 300, 44) for y in range(40, 1000, 44))}</g>
  <g fill="#fff" opacity=".18">{''.join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x in range(1320, 1600, 44) for y in range(40, 1000, 44))}</g>
</svg>
<div class="d" style="position:absolute;left:96px;top:330px;font-size:300px;color:var(--ink);transform:rotate(-12deg)">?</div>
<div style="position:absolute;right:100px;top:150px;transform:rotate(14deg)">{big_star(120, '#FFE14D')}</div>
<div style="position:absolute;right:170px;top:760px">{big_star(80, '#3DEBB0')}</div>
<div class="card" style="position:absolute;left:330px;top:70px;width:940px;padding:34px 40px 40px;text-align:center;transform:rotate(-1deg)">
  <div class="pill" style="font-size:22px;padding:10px 26px">Delhi NCR · hiring guide 2026</div>
  <div class="d" style="font-size:80px;margin-top:20px">SEO consultant or <span class="hl" style="background:var(--pink)">SEO agency?</span></div>
</div>
<div style="position:absolute;left:330px;top:440px;width:940px;display:flex;justify-content:space-between;align-items:flex-start">
  <div class="card" style="width:400px;padding:30px 26px;text-align:center;transform:rotate(-3deg);background:#fff">
    <div style="display:flex;justify-content:center">{person(150, '#5B2EFF')}</div>
    <div class="d" style="font-size:52px;margin-top:14px">Consultant</div>
    <div style="font-size:27px;font-weight:700;margin-top:10px">One senior expert</div>
    <div class="tag" style="margin-top:16px;background:var(--yellow)">Advice + direction</div>
  </div>
  <div class="card" style="width:400px;padding:30px 26px;text-align:center;transform:rotate(3deg);background:#fff">
    <div style="display:flex;justify-content:center;padding-top:16px">{team}</div>
    <div class="d" style="font-size:52px;margin-top:14px">Agency</div>
    <div style="font-size:27px;font-weight:700;margin-top:10px">A whole team</div>
    <div class="tag" style="margin-top:16px;background:var(--mint)">Advice + the work</div>
  </div>
</div>
<div style="position:absolute;left:715px;top:560px;width:170px;height:170px;border-radius:50%;background:var(--pink);border:7px solid var(--ink);box-shadow:9px 9px 0 var(--ink);display:flex;align-items:center;justify-content:center;transform:rotate(-8deg)"><div class="d" style="font-size:82px;color:#fff">VS</div></div>
<div style="position:absolute;left:320px;top:900px;width:960px;display:flex;justify-content:center"><div style="display:inline-block;background:#fff;border:4px solid var(--ink);border-radius:999px;padding:6px 22px">{LOGO}</div></div>
''', '#FFE14D', 1000), 'jpg')

# ---------- 1. Consultant vs agency vs in-house ----------
rows = [('Monthly cost', ['₹8k – 25k', '₹25k – 60k (small) · ₹1L+ (large)', '₹40k – 80k salary + tools']),
        ('Speed to start', ['Days', '1 – 2 weeks', 'Weeks to months']),
        ('Skills', ['One person, deep', 'Several specialists', 'One hire, unless you add more']),
        ('Accountability', ['Direct, no backup', 'Team + contract', 'Full control, you manage']),
        ('Scale', ["One person's hours", 'Grows with retainer', 'Grows by hiring'])]
cols = [('Consultant', 'var(--yellow)', 'var(--ink)'), ('Agency', 'var(--purple)', '#fff'), ('In-house', 'var(--mint)', 'var(--ink)')]
head = '<div></div>' + ''.join(f'<div style="background:{bg};color:{fg};border:5px solid var(--ink);border-radius:26px 26px 0 0;padding:22px 24px;display:flex;align-items:center;gap:14px">{person(56, "#fff" if bg != "var(--yellow)" else "#FF4F9A")}<span class="d" style="font-size:44px">{t}</span></div>' for t, bg, fg in cols)
body = ''
for ri, (label, vals) in enumerate(rows):
    bg = '#fff' if ri % 2 == 0 else '#F6F3FF'
    last = ri == len(rows) - 1
    body += f'<div style="font-weight:700;font-size:28px;display:flex;align-items:center;padding:0 10px">{label}</div>'
    body += ''.join(f'<div style="background:{bg};border:5px solid var(--ink);border-top:0;{"border-radius:0 0 26px 26px;" if last else ""}padding:22px 24px;font-size:27px;font-weight:500;line-height:1.25">{v}</div>' for v in vals)
g['seo-consultant-vs-seo-agency-vs-in-house-comparison'] = (page(f'''
<div class="pill">Who should do your SEO?</div>
<div class="d" style="font-size:78px;margin-top:34px">Consultant vs agency vs <span class="hl">in-house</span></div>
<div style="display:grid;grid-template-columns:250px 1fr 1fr 1fr;column-gap:22px;margin-top:50px">{head}{body}</div>
<div style="margin-top:44px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Delhi NCR asking prices per month, 2026: Beyond DigitA (Sept 2026). Senior consultants charge more (upGrowth, 2026: ₹30k – 1.5L).</div>{LOGO}</div>
''', 'var(--bg)'), 'png')

# ---------- 2. By business stage (staircase) ----------
steps = [('Just starting', 'one location, small site', 'Consultant', 'audit + plan, you make changes', 'var(--yellow)', 'var(--ink)'),
         ('Growing locally', '1 – 3 locations, need leads', 'Small agency', 'or consultant + a writer', 'var(--mint)', 'var(--ink)'),
         ('Scaling', 'online store, many services, cities', 'Agency', 'too many jobs for one person', 'var(--pink)', 'var(--ink)'),
         ('Large team', 'steady SEO work every month', 'In-house lead + agency', 'strategy in, execution out', 'var(--purple)', '#fff')]
stairs = ''
for i, (st, sub, fit, why, bg, fg) in enumerate(steps):
    h = 250 + i * 110
    stairs += f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end">
  <div style="font-weight:700;font-size:24px;letter-spacing:.1em;text-transform:uppercase;color:var(--purple)">Stage {i+1}</div>
  <div class="d" style="font-size:40px;margin-top:6px">{st}</div>
  <div style="font-size:23px;color:var(--muted);margin-top:6px;min-height:58px">{sub}</div>
  <div style="height:{h}px;margin-top:16px;background:{bg};color:{fg};border:5px solid var(--ink);border-radius:28px 28px 0 0;border-bottom:0;padding:26px 24px">
    <div class="d" style="font-size:44px">{fit}</div><div style="font-size:24px;margin-top:12px;font-weight:500;line-height:1.3">{why}</div></div></div>'''
g['seo-consultant-or-agency-by-business-stage'] = (page(f'''
<div class="pill" style="background:var(--purple)">Business stage</div>
<div class="d" style="font-size:78px;margin-top:34px">Which model <span class="hl" style="background:var(--ink)">fits you now?</span></div>
<div style="display:flex;gap:22px;align-items:flex-end;margin-top:40px;border-bottom:8px solid var(--ink)">{stairs}</div>
<div style="margin-top:40px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">A rule of thumb from Amatchless. upGrowth (2026) gives a similar ladder by company revenue: freelancer, agency, hybrid, then in-house.</div>{LOGO}</div>
''', 'var(--bg)'), 'png')

# ---------- 3. Hybrid model ----------
def box(title, who, items, bg, fg='var(--ink)', w=600):
    li = ''.join(f'<div style="display:flex;gap:12px;align-items:flex-start;margin-top:12px">{SCHK}<span>{t}</span></div>' for t in items)
    return f'''<div class="card" style="width:{w}px;padding:0;overflow:hidden">
  <div style="background:{bg};color:{fg};padding:24px 30px;border-bottom:5px solid var(--ink)"><div style="font-weight:700;font-size:22px;letter-spacing:.12em;text-transform:uppercase">{who}</div><div class="d" style="font-size:52px;margin-top:6px">{title}</div></div>
  <div style="padding:16px 30px 28px;font-size:27px;line-height:1.3;font-weight:500">{li}</div></div>'''
ARROW = '<svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30 H128" stroke="#0E0B1F" stroke-width="8" stroke-linecap="round"/><path d="M110 10 L140 30 L110 50" fill="none" stroke="#0E0B1F" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
g['hybrid-seo-model-consultant-and-agency'] = (page(f'''
<div class="pill">The hybrid model</div>
<div class="d" style="font-size:78px;margin-top:34px">Strategy from one, <span class="hl" style="background:var(--pink)">work from many</span></div>
<div style="display:flex;align-items:center;justify-content:space-between;margin-top:50px">
{box('Strategy', 'Consultant or in-house lead', ['Goals and priorities', 'Keyword strategy', 'Checks work and reports'], 'var(--yellow)')}
<div style="text-align:center"><div style="font-weight:700;font-size:22px">briefs</div>{ARROW}<div style="transform:scaleX(-1)">{ARROW}</div><div style="font-weight:700;font-size:22px">reports</div></div>
{box('Execution', 'Agency', ['Technical fixes', 'Content and local SEO', 'Outreach and links'], 'var(--purple)', '#fff')}
</div>
<div class="card" style="margin-top:40px;background:var(--mint);padding:26px 34px;display:flex;align-items:center;gap:26px">{person(90, '#fff')}<div><div class="d" style="font-size:44px">You own the accounts</div><div style="font-size:27px;font-weight:500;margin-top:8px">Search Console, Analytics and Google Business Profile stay in your name. Write down who owns what.</div></div></div>
<div style="margin-top:40px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Wildnet (Nov 2026) recommends one in-house lead with outsourced execution for most growing brands.</div>{LOGO}</div>
''', 'var(--bg)'), 'png')

# ---------- 4. 10 questions ----------
qs = [('Can you show me previous work?', 1), ('Experience in my industry and city?', 1), ('Will you share every change, and why?', 1),
      ('What results, in what timeframe?', 1), ('Do you follow Google Search Essentials?', 1), ('How will we communicate?', 1),
      ('Who does the work each month?', 0), ("What's in the monthly fee?", 0), ('How will you get links?', 0), ('What do I keep if we stop?', 0)]
def q(i, t, goog):
    badge = '<span style="margin-left:auto;flex:none;background:var(--ink);color:#fff;border-radius:999px;padding:4px 14px;font-size:18px;font-weight:700;letter-spacing:.06em">GOOGLE</span>' if goog else ''
    return f'''<div style="display:flex;align-items:center;gap:18px;background:#fff;border:4px solid var(--ink);border-radius:22px;padding:16px 20px;box-shadow:6px 6px 0 var(--ink)">
  <div class="d" style="width:56px;height:56px;flex:none;border-radius:50%;border:4px solid var(--ink);background:{'var(--yellow)' if goog else 'var(--pink)'};display:flex;align-items:center;justify-content:center;font-size:30px">{i+1}</div>
  <div style="font-size:28px;font-weight:700;line-height:1.15">{t}</div>{badge}</div>'''
g['questions-to-ask-seo-consultant-in-delhi'] = (page(f'''
<div class="pill">Before you hire</div>
<div class="d" style="font-size:78px;margin-top:34px">10 questions for any <span class="hl">SEO consultant</span></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px 30px;margin-top:50px">{''.join(q(i, t, gg) for i, (t, gg) in enumerate(qs))}</div>
<div class="card" style="margin-top:40px;padding:24px 32px;background:var(--ink);color:#fff;display:flex;align-items:center;gap:24px"><div class="d" style="font-size:44px;white-space:nowrap;color:var(--yellow)">Walk away if</div><div style="font-size:29px;font-weight:500">they guarantee a #1 ranking. Google: “No one can guarantee a #1 ranking.”</div></div>
<div style="margin-top:40px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Questions marked GOOGLE are from Google Search Central, "Do you need an SEO?".</div>{LOGO}</div>
''', 'var(--mint)'), 'png')

# ---------- 5. Verify experience ----------
FOLDER = '<svg width="110" height="110" viewBox="0 0 60 60"><path d="M6 16 a4 4 0 0 1 4 -4 h14 l5 6 h21 a4 4 0 0 1 4 4 v26 a4 4 0 0 1 -4 4 h-40 a4 4 0 0 1 -4 -4z" fill="#FFE14D" stroke="#0E0B1F" stroke-width="3.5" stroke-linejoin="round"/><path d="M18 36 l7 -7 6 5 10 -10" fill="none" stroke="#5B2EFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
KEY = '<svg width="110" height="110" viewBox="0 0 60 60"><circle cx="20" cy="30" r="12" fill="#3DEBB0" stroke="#0E0B1F" stroke-width="3.5"/><circle cx="20" cy="30" r="4" fill="#fff" stroke="#0E0B1F" stroke-width="3"/><path d="M32 30 H54 M46 30 v8 M52 30 v6" fill="none" stroke="#0E0B1F" stroke-width="4" stroke-linecap="round"/></svg>'
PHONE = '<svg width="110" height="110" viewBox="0 0 60 60"><rect x="17" y="6" width="26" height="48" rx="6" fill="#FF4F9A" stroke="#0E0B1F" stroke-width="3.5"/><rect x="21" y="12" width="18" height="30" rx="2" fill="#fff" stroke="#0E0B1F" stroke-width="2.5"/><circle cx="30" cy="48" r="2.5" fill="#0E0B1F"/></svg>'
def check(icon, title, lines, rot):
    li = ''.join(f'<div style="display:flex;gap:12px;align-items:flex-start;margin-top:14px">{SCHK}<span>{t}</span></div>' for t in lines)
    return f'''<div class="card" style="flex:1;padding:34px 30px;transform:rotate({rot}deg)">
  <div>{icon}</div><div class="d" style="font-size:46px;margin-top:14px">{title}</div>
  <div style="font-size:26px;line-height:1.3;font-weight:500;margin-top:6px">{li}</div></div>'''
g['verify-seo-consultant-experience'] = (page(f'''
<div class="pill" style="background:var(--pink)">Trust, then verify</div>
<div class="d" style="font-size:78px;margin-top:34px">Three checks <span class="hl">before you sign</span></div>
<div style="display:flex;gap:34px;margin-top:56px;align-items:stretch">
{check(FOLDER, 'Case studies', ['One like your business', 'Problem, work done, what changed', 'Not rankings for keywords no one searches'], -1.5)}
{check(KEY, 'Search Console access', ['You stay the owner', 'Add them as full or restricted user', 'Ask them to walk you through it'], 1)}
{check(PHONE, 'References', ['Two recent clients you can call', 'Ask: "What did they do each month?"', 'Read the bad reviews too'], -1)}
</div>
<div style="margin-top:50px;display:flex;justify-content:space-between;align-items:center"><div style="{SRC}">Access levels: Google Search Console Help, "Managing owners, users, and permissions".</div>{LOGO}</div>
''', 'var(--yellow)'), 'png')

for name, (html, ext) in g.items():
    open(f'{name}.html', 'w').write(html)
print(' '.join(f'{n}:{e}' for n, (h, e) in g.items()))
