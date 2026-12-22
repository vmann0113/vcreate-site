# 사이트의 catalog.json을 만든다 (설치 앱과 사이트가 같이 읽는 목록).
# 사용: python tools/make-catalog.py <설치파일 폴더> <허브 exe> <앱 릴리스 태그> <허브 릴리스 태그>
# 설치 파일은 GitHub Releases(vmann0113/vcreate-site)에 올린 것과 같은 파일이어야 한다(지문을 여기서 잼).
import hashlib, json, os, re, sys, datetime
src, hub, apps_tag, hub_tag = sys.argv[1:5]
REL = 'https://github.com/vmann0113/vcreate-site/releases/download/'
SITE = 'https://vmann0113.github.io/vcreate-site/'
KEYS = {'VCreatePDF': 'pdf', 'VCreateIllust': 'illust', 'VCreatePhoto': 'photo', 'VCreateViewer': 'viewer', 'VCreatePhotoStudio': 'studio'}
# 유료 앱(PHOTO·ILLUST)은 대표 지시(2026-12-08)로 공개 목록에 넣지 않는다. PHOTO STUDIO는 구독 잠금이 들어가 다시 공개(2026-12-23 대표 지시)
PRIVATE = {'photo', 'illust'}
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
products = []
for f in sorted(os.listdir(src)):
    m = re.match(r'^(VCreate[A-Za-z]+)-(Package|Setup)-([0-9.]+)\.exe$', f)
    if not m or m.group(1) not in KEYS or KEYS[m.group(1)] in PRIVATE: continue
    p = os.path.join(src, f)
    products.append({'key': KEYS[m.group(1)], 'version': m.group(3), 'file': REL + apps_tag + '/' + f, 'sha256': sha(p), 'size': os.path.getsize(p), 'notes': ''})
hv = hub_tag.split('-', 1)[1]
doc = {
  'format': 1, 'updated': datetime.date.today().isoformat(),
  'hub': {'version': hv, 'file': REL + hub_tag + '/VCreateHub-' + hv + '.exe', 'sha256': sha(hub), 'size': os.path.getsize(hub)},
  'products': products,
  'promos': json.load(open(os.path.join(os.path.dirname(__file__), 'promos.json'), encoding='utf-8')),
}
for p in doc['promos']:
    if p.get('image') and not p['image'].startswith('https://'): p['image'] = SITE + p['image']
out = os.path.join(os.path.dirname(__file__), '..', 'catalog.json')
json.dump(doc, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('저장:', out, len(products), '개 앱')
