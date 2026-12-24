"""Upload week 9 to WordPress as a DRAFT via REST with the Application Password.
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

COVER = 'seo-marketing-vs-digital-marketing'
images = {
    COVER: ('SEO marketing vs digital marketing: SEO is one channel under the digital marketing umbrella, with ads, social, content and email',
            'SEO marketing vs digital marketing'),
    'seo-marketing-vs-digital-marketing-difference': ('SEO marketing vs digital marketing difference: SEO is one channel inside digital marketing, next to paid ads, social media, content, email, influencers and your website',
                                                      'SEO marketing vs digital marketing: the difference'),
    'seo-marketing-agency-monthly-work': ('What an SEO marketing agency does month to month: week 1 data review, week 2 technical fixes, week 3 pages and content, week 4 links, mentions and the monthly report',
                                          'What an SEO marketing agency does each month'),
    'seo-or-seo-plus-ads-decision-tree': ('SEO only or SEO plus ads decision tree: do people search for what you sell, do you need leads within 90 days, do you sell visually, and which mix fits',
                                          'SEO alone or SEO plus ads: decision tree'),
    'seo-and-digital-marketing-cost-india-2026': ('SEO and digital marketing cost in India 2026: SEO only, SEO plus Meta ads, and SEO plus ads plus social, with monthly fee and ad spend ranges',
                                                  'SEO and digital marketing cost in India 2026'),
    'how-seo-and-paid-ads-work-together': ('How SEO and paid ads work together: ads test messages fast, winners become SEO pages, SEO pages improve ad landing pages, site visitors are retargeted, and brand searches grow',
                                           'How SEO and paid ads work together'),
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

mj = '/tmp/week09-media.json'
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
tags = [t for t in (tag_id(n) for n in ['India', 'SEO', 'SEO services', 'Digital marketing', 'Meta ads']) if t]

desc = ('SEO marketing vs digital marketing: what an SEO marketing agency does each month, when SEO alone is enough, and what SEO plus ads costs in India.')
assert len(desc) <= 155, len(desc)
post = {
    'title': 'SEO Marketing vs Digital Marketing: What an SEO Marketing Agency Does and When You Need More',
    'slug': 'seo-marketing-vs-digital-marketing', 'status': 'draft', 'content': content, 'excerpt': desc,
    'categories': [6], 'tags': tags, 'featured_media': media[COVER]['id'],
    'meta': {'_yoast_wpseo_title': 'SEO Marketing vs Digital Marketing: What You Need in 2026',
             '_yoast_wpseo_metadesc': desc, '_yoast_wpseo_focuskw': 'seo marketing agency'},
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
