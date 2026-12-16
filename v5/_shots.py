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


def run():
    os.makedirs(OUT, exist_ok=True)
    for name, src, box, blurs in JOBS:
        im = Image.open(src).convert('RGB')
        for b in blurs:
            im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(14)), b[:2])
        im = im.crop(box)
        im.thumbnail((1600, 1600))
        im.save(os.path.join(OUT, name + '.jpg'), quality=82, optimize=True)
        print(name, im.size)


if __name__ == '__main__':
    run()
