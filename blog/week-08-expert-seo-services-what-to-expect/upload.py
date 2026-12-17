"""Upload week 8 to WordPress as a DRAFT via REST with the Application Password.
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

def req(method, path, data=None, raw=None, headers=None, tries=4):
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

COVER = 'expert-seo-services-what-to-expect'
images = {
    COVER: ("Expert SEO services: what a professional SEO retainer should include in 2026, for rankings and AI answers",
            'Expert SEO services: what a 2026 SEO retainer should include'),
    'expert-seo-services-core-deliverables': ('Expert SEO services core deliverables: technical SEO, on-page SEO, content, authority and reporting, with what each should produce',
                                              'Expert SEO services: five core deliverables'),
    'seo-for-ai-answers-checklist': ('SEO for AI answers checklist: indexable pages, crawler access, entity clarity, honest structured data, citations and tracking in Search Console',
                                     'SEO for AI answers: six-point checklist'),
    'expert-seo-services-month-by-month-checklist': ('Expert SEO services month-by-month checklist: month 1 audit and access, months 2-3 pages and content, months 4-6 authority and AI visibility',
                                                     'Expert SEO services: month-by-month checklist'),
    'professional-seo-services-india-red-flags': ('How to judge professional SEO services in India: green flags and red flags for proof, reporting, access, links and promises',
                                                  'Professional SEO services in India: green vs red flags'),
    'seo-retainer-cost-india-2026': ('SEO retainer cost in India 2026: published Delhi price ranges for basic local, standard and advanced SEO, excluding GST',
                                     'SEO retainer cost in India 2026'),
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

mj = '/tmp/week08-media.json'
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
tags = [t for t in (tag_id(n) for n in ['India', 'SEO', 'SEO services', 'AEO', 'GEO', 'AI search']) if t]

desc = ('What expert SEO services should include in 2026: monthly deliverables, AI answer visibility, reporting, red flags and India prices, month by month.')
assert len(desc) <= 155, len(desc)
post = {
    'title': 'Expert SEO Services: What a Professional SEO Retainer Should Include in 2026 (Rankings and AI Answers)',
    'slug': 'expert-seo-services-what-to-expect', 'status': 'draft', 'content': content, 'excerpt': desc,
    'categories': [6], 'tags': tags, 'featured_media': media[COVER]['id'],
    'meta': {'_yoast_wpseo_title': 'Expert SEO Services: What a 2026 SEO Retainer Should Include',
             '_yoast_wpseo_metadesc': desc, '_yoast_wpseo_focuskw': 'expert seo services'},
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
