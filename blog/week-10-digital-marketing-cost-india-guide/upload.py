"""Upload week 10 to WordPress as a DRAFT via REST with the Application Password.
Credentials come only from env vars WP_USER and WP_APP_PASSWORD (never written to disk).
Writes wp.json (post id, media ids) next to this file. Usage: python3 upload.py"""
import json, os, subprocess, sys, urllib.parse
import requests

D = os.path.dirname(os.path.abspath(__file__))
API = 'https://amatchless.com/wp-json/wp/v2'
S = requests.Session()
S.headers['User-Agent'] = 'Mozilla/5.0 (blog-uploader)'
S.auth = (os.environ['WP_USER'], os.environ['WP_APP_PASSWORD'])

class HTTPErr(Exception): pass

def req(method, path, data=None, raw=None, headers=None, tries=8):
    import time
    for i in range(tries):
        r = S.request(method, API + path, json=data, data=raw, headers=headers or {}, timeout=120)
        if r.status_code >= 400:
            print(method, path, r.status_code, r.text[:500]); raise HTTPErr(r.status_code)
        try:
            return r.json()
        except ValueError:  # host sometimes returns a non-JSON page; retry
            print('non-JSON reply, retrying', method, path, r.status_code, r.text[:120].replace('\n', ' '))
            if method != 'GET' and path == '/media': raise
            time.sleep(3 * (i + 1))
    raise HTTPErr('non-json')

me = req('GET', '/users/me?context=edit')
print('logged in as', me['name'], me.get('roles'))

state_path = f'{D}/wp.json'
state = json.load(open(state_path)) if os.path.exists(state_path) else {}

COVER = 'digital-marketing-cost-in-india'
images = {
    COVER: ('Digital marketing cost in India 2027: a calculator adding up SEO, ads, social and content into one monthly budget',
            'Digital marketing cost in India (2027)'),
    'digital-marketing-cost-in-india-2027': ('Digital marketing cost in India 2027: starter, growth and scale monthly fee ranges, with ad spend and GST shown separately',
                                             'How much does digital marketing cost in India?'),
    'digital-marketing-pricing-models-india': ('Digital marketing pricing models in India: monthly retainer, one-off project, hourly, and percentage of ad spend or performance-linked, with when each fits',
                                               'Digital marketing pricing models in India'),
    'digital-marketing-cost-by-channel-india': ('Digital marketing cost by channel in India: SEO, Google Ads, Meta ads, content, social media, influencer, email and WhatsApp, and website monthly or one-time cost ranges',
                                                'Digital marketing cost by channel in India'),
    'digital-marketing-budget-by-business-stage': ('Digital marketing budget by business stage in India: local business, D2C brand and B2B company, with channel mix, monthly fees and ad spend ranges',
                                                   'Digital marketing budget by business stage'),
    'digital-marketing-budget-worksheet-roas': ('Digital marketing budget worksheet using ROAS maths: gross margin, break-even ROAS, sales target, ad spend, fees and total monthly budget, with a worked example',
                                                'Digital marketing budget worksheet (ROAS maths)'),
}

media = state.setdefault('media', {})
for name, (alt, title) in images.items():
    if name in media: continue
    ext = 'jpg' if name == COVER else 'webp'
    fn = f'{name}.{ext}'
    raw = open(f'{D}/images/{fn}', 'rb').read()
    m = req('POST', '/media', raw=raw, headers={'Content-Disposition': f'attachment; filename="{fn}"',
            'Content-Type': 'image/jpeg' if ext == 'jpg' else 'image/webp'})
    m = req('POST', f"/media/{m['id']}", {'alt_text': alt, 'title': title, 'caption': ''})
    media[name] = dict(id=m['id'], url=m['source_url'], alt=alt,
                       w=m['media_details'].get('width'), h=m['media_details'].get('height'))
    json.dump(state, open(state_path, 'w'), indent=1)
    print('uploaded', fn, m['id'])

mj = '/tmp/week10-media.json'
json.dump({k: v for k, v in media.items() if k != COVER}, open(mj, 'w'), ensure_ascii=False)
subprocess.check_call([sys.executable, f'{D}/build.py', mj])
content = open(f'{D}/post-wordpress.html').read()

def tag_id(name):
    for t in req('GET', f'/tags?search={urllib.parse.quote(name)}'):
        if t['name'].lower() == name.lower(): return t['id']
    try:
        return req('POST', '/tags', {'name': name})['id']
    except HTTPErr:
        print('could not create tag', name); return None
tags = [t for t in (tag_id(n) for n in ['India', 'Digital marketing', 'Pricing', 'Meta ads', 'SEO']) if t]

def cat_id(name, fallback=6):
    for c in req('GET', f'/categories?search={urllib.parse.quote(name)}'):
        if c['name'].lower() == name.lower(): return c['id']
    return fallback
cat = cat_id('Paid Ads')
print('category Paid Ads =', cat)

desc = ('Digital marketing cost in India for 2027: monthly budgets, pricing models, what packages include, ad spend vs fees, and a simple ROAS budget worksheet.')
assert len(desc) <= 155, len(desc)
post = {
    'title': 'Digital Marketing Cost in India: Monthly Budgets, Pricing Models and Package Inclusions (2027)',
    'slug': 'digital-marketing-cost-india-guide', 'status': 'draft', 'content': content, 'excerpt': desc,
    'categories': [cat], 'tags': tags, 'featured_media': media[COVER]['id'],
    'meta': {'_yoast_wpseo_title': 'Digital Marketing Cost in India (2027): Budgets & Packages',
             '_yoast_wpseo_metadesc': desc, '_yoast_wpseo_focuskw': 'digital marketing cost in india'},
}
if 'post_id' in state:
    p = req('POST', f"/posts/{state['post_id']}", post)
else:
    p = req('POST', '/posts', post); state['post_id'] = p['id']
state.update(status=p['status'], slug=p['slug'], preview=p['link'])
json.dump(state, open(state_path, 'w'), indent=1)
for name, m in media.items():
    try: req('POST', f"/media/{m['id']}", {'post': p['id']})
    except HTTPErr: pass
print('draft', p['id'], p['status'], p['link'])
chk = req('GET', f"/posts/{p['id']}?context=edit")
print('meta', {k: chk.get('meta', {}).get(k) for k in post['meta']})
print('tables', chk['content']['raw'].count('amx-table'), 'figures', chk['content']['raw'].count('<figure'),
      'len', len(chk['content']['raw']), 'sent', len(content))
