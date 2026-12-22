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
print(f'copied {len(PAGES)} pages, {len(imgs)} images')
