# v6 빌드 결과를 저장소 루트(= codeboda.com 배포 위치)로 복사한다.
# 실행: python _build.py && python _publish.py
import re, shutil
from pathlib import Path

SRC = Path(__file__).parent
DST = SRC.parent
PAGES = ['index.html', 'services.html', 'company.html', 'contact.html', 'privacy.html'] + \
        [f'work/{p.name}' for p in (SRC / 'work').glob('*.html')]
FILES = ['site.css', 'ui.css', 'contact.js', 'favicon.svg', 'share.jpg']

imgs = set()
for page in PAGES:
    text = (SRC / page).read_text(encoding='utf-8')
    imgs |= set(re.findall(r'img/[\w./-]+\.(?:jpg|png|webp|svg)', text))

for rel in PAGES + FILES + sorted(imgs):
    (DST / rel).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC / rel, DST / rel)
shutil.copytree(SRC / 'assets', DST / 'assets', dirs_exist_ok=True,
                ignore=shutil.ignore_patterns('hero3d.js', '_demo', '*.md'))
SITE = 'https://www.codeboda.com/'
urls = ''.join(f'<url><loc>{SITE}{"" if p == "index.html" else p}</loc></url>' for p in PAGES if p != 'privacy.html')
(DST / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                 + urls + '</urlset>\n', encoding='utf-8')
(DST / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n', encoding='utf-8')
print(f'copied {len(PAGES)} pages, {len(imgs)} images, wrote sitemap.xml robots.txt')
