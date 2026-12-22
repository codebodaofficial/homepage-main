"""사례 화면 캡처 가공: 고객사 로고·브랜드가 있는 상단/사이드바를 잘라내고, 실명 칸은 흐리게.
원본은 각 프로젝트의 사용 안내서용 캡처(시연용 데이터). 실행: python _shots.py
"""
import os
from PIL import Image, ImageFilter

K = r'C:\codeboda\workspaces\01_external\projects\kmong\projects'
INS = os.path.join(K, r'1_진행중\insurance-dashboard\05_개발\img')
AD = os.path.join(K, r'2_완료\ai-ad-maker\05_후속조치\문서원본\screenshots\guide')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img')

# (출력이름, 원본, 자를 영역 (x0,y0,x1,y1) 원본 좌표, 흐릴 영역들 원본 좌표)
JOBS = [
    ('ins-inquiries', os.path.join(INS, 'inquiries.png'), (312, 72, 1920, 1140), [(1430, 605, 1625, 1140)]),
    ('ins-rules', os.path.join(INS, 'rules.png'), (312, 72, 1920, 1140), []),
    ('ad-cuts', os.path.join(AD, 'g_cuts.png'), (0, 115, 2800, 2000), []),
    ('ad-video', os.path.join(AD, 'g_video.png'), (0, 115, 2800, 1300), []),
    ('ad-subtitle', os.path.join(AD, 'g_subtitle.png'), (0, 99, 2400, 1500), []),
]
# 연락처 마스킹 통일: 가려진 칸(2행)을 가려지지 않은 행 위에 복사 (원본 y 중심)
MASK_SRC = (565, 670, 740, 700)
MASK_ROWS = {'ins-inquiries': [631, 963, 1019, 1074, 1129]}
# 잘라낼 가로 띠 (원본 y0, y1): 규칙 화면의 '발주자 확정 전 제안 초안' 안내 배너 — 개발 중 화면 문구라 납품 사례와 어긋남
CUT_ROWS = {'ins-rules': (221, 314)}


def run():
    os.makedirs(OUT, exist_ok=True)
    for name, src, box, blurs in JOBS:
        im = Image.open(src).convert('RGB')
        for b in blurs:
            im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(14)), b[:2])
        if name in MASK_ROWS:
            cell = im.crop(MASK_SRC)
            for cy in MASK_ROWS[name]:
                im.paste(cell, (MASK_SRC[0], cy - 15))
        if name in CUT_ROWS:
            y0, y1 = CUT_ROWS[name]
            top, rest = im.crop((0, 0, im.width, y0)), im.crop((0, y1, im.width, im.height))
            im = Image.new('RGB', (im.width, top.height + rest.height)); im.paste(top, (0, 0)); im.paste(rest, (0, y0))
            box = (box[0], box[1], box[2], min(box[3], im.height))
        im = im.crop(box)
        im.thumbnail((1600, 1600))
        im.save(os.path.join(OUT, name + '.jpg'), quality=82, optimize=True)
        print(name, im.size)


if __name__ == '__main__':
    run()
