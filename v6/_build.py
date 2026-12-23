# CODEBODA v6 사이트 생성기. 데이터(사례·서비스·진행)는 v5/_build.py 를 그대로 가져온다.
# 실행: python _build.py  → index / services / company / contact / work/index / work/{slug}.html
import os, sys, importlib.util, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mocks import MOCK
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('v5', os.path.join(ROOT, '..', 'v5', '_build.py'))
v5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v5)
CASES, SERVICES, PRINCIPLES, REGISTRY, PROCESS = v5.CASES, v5.SERVICES, v5.PRINCIPLES, v5.REGISTRY, v5.PROCESS
KAKAO, EMAIL = v5.KAKAO, v5.EMAIL
CASE = {c['slug']: c for c in CASES}
# 12-17 카피 검수 반영: 가벼운 표현·중복 숫자 정리(사실은 그대로)
CASE['erp'].update(form='생산 예약·공정 관리 시스템', title='전화로 묻던 생산 진행 상황, 이제 고객사가 화면에서 직접 확인합니다',
  facts=[('고객사 직접 확인', '예약부터 공정 상태까지 화면에서'), ('용량 기준 자동 배정', '맞지 않으면 관리자가 수동 변경'), ('역할별 열람 제한', '거래처는 자기 예약만')])
CASE['ins'].update(form='문의 접수·담당자 배정 시스템', title='대표 한 사람에게 몰리던 문의를 접수 즉시 분류하고 담당자에게 배정합니다',
  facts=[('접수 즉시 자동 배정', '대표가 직접 읽고 나누던 일'), ('미응답 시 자동 재배정', '직전 담당을 빼고 다시 배정'), ('담당자별 열람 제한', '전체 문의는 관리자만')])
CASE['meat'].update(form='매입가 비교 자동화', title='두 도매 사이트를 오가던 매입가 비교를 실행 한 번으로 엑셀 표에',
  facts=[('도매처 2곳 자동 수집', '로그인부터 상품 수집까지'), ('선별 기준은 엑셀에서', '사장님이 직접 수정'), ('설치 없이 실행', '매장 PC에서 더블클릭')])
CASE['resale']['facts'] = [('1,322건', '매물 상태 일괄 점검')] + CASE['resale']['facts'][1:]
CASE['resale']['tech'] = [('대량 일괄 점검', '매물 페이지에 담긴 데이터를 읽어 판매 중·내려감·가격 변경을 판별합니다. 1,322건을 한 번에 돌려도 중간에 멈추지 않고 끝까지 확인합니다.') if t == '차단 없는 점검' else (t, d) for t, d in CASE['resale']['tech']]
for _k, _t in {"ins": "하루 약 100건의 문의를 접수 즉시 나누고 담당자에게 배정합니다", "meat": "두 도매 사이트의 매입가 비교, 실행 11분이면 엑셀 표로 나옵니다"}.items():
    CASE[_k]['title'] = _t
for _f in ('lead', 'before', 'after'):   # 12-21 '칠판' 표현 정리(실제는 손으로 적는 벽 달력)
    CASE['erp'][_f] = CASE['erp'][_f].replace('칠판 달력', '벽걸이 달력').replace('칠판에', '달력에 손으로')
NAV_SHORT = {k: d.split(',')[0].rstrip('.') for _, d, _, k in SERVICES}   # 메뉴용 짧은 설명은 기존 문구 앞부분
SVC_DESC = {
    'erp': '예약·생산·주문·고객 관리를 각 회사의 업무 방식에 맞춰 한 시스템에서 관리합니다.',
    'ins': '여러 채널로 들어온 문의를 유형별로 나누고, 담당자 배정과 고객 안내까지 처리합니다.',
    'meat': '사이트 확인, 엑셀 정리, 시트 입력처럼 매번 반복하는 일을 프로그램이 대신합니다.',
    'ad': '스크립트·이미지·영상 초안을 AI가 만들고, 담당자가 확인한 뒤 쓰도록 설계합니다.',
}
SERVICES = [(n, SVC_DESC[k], items, k) for n, _, items, k in SERVICES]
# 진행 4단계(12-17: '업무 듣기' 대신 컨설팅 용어로, 짧게). (제목, 한 줄 설명, 산출물, 아이콘)
PROCESS = [
    ('업무 진단', '현재 업무 흐름과 데이터를 분석해 자동화할 범위를 찾습니다.', '업무 흐름도', 'chat'),
    ('요구사항 정의', '기능 명세와 검수 기준을 정하고 비용과 일정을 확정합니다.', '기능 명세 · 견적서', 'sheet'),
    ('설계 · 개발', '기능 단위로 개발하고 중간 시연으로 확인받습니다.', '중간 시연 · 주간 보고', 'gear'),
    ('검수 · 인계', '검수표로 확인한 뒤 운영 계정과 안내서를 넘깁니다.', '검수 결과표 · 사용 안내서', 'window'),
]
REGISTRY = [r for r in REGISTRY if '나라장터' not in r[0]]   # 12-17: 공공조달 등록 문구 제외
PRINCIPLES = [('지금 업무부터 확인합니다', '누가 어떤 자료를 보고 무엇을 판단하는지 먼저 정리하고, 시스템에 맡길 일을 함께 정합니다. 범위와 비용은 이때 확정합니다.')] + list(PRINCIPLES[1:])

# 대표님 공개 승인(2026-12-17): 대표 실명, 설립 2025년 6월. 주소 미승인. 개인 강의 이력은 회사 연혁이 아니라서 뺌(12-17 지적).
CEO = '문현민'
FOUNDED = '2025년 6월'
# 프로젝트 수행 체계: 사람 수가 아니라 역할과 산출물로 적는다(인원 부풀리기 금지).
ROLES = [
    ('업무 진단', '지금 쓰는 엑셀, 메신저, 전화 문의 흐름을 직접 보고 시스템에 맡길 일과 사람이 남길 일을 나눕니다.', '업무 흐름도'),
    ('요구사항 정의', '기능마다 확인 방법을 적은 검수표를 만들고, 이 범위로 비용과 일정을 확정합니다.', '기능 명세 · 견적서'),
    ('설계 · 개발', '화면, 서버, 데이터베이스를 만들고 기능이 하나 완성될 때마다 직접 써 보시게 합니다.', '중간 시연 · 주간 보고'),
    ('검수 · 인계', '검수표 항목을 실제 데이터로 하나씩 확인한 뒤, 고객 명의 계정으로 서버와 데이터를 옮겨 넘깁니다.', '검수 결과표 · 사용 안내서'),
]
# 사례별 업무 흐름: 상담·진단 → 문제 정의 → 설계 → 구축 → 결과. v5 사례 데이터(before/after/tech/facts)에 있는 사실만 쓴다.
FLOW = {
    'erp': [
        ('상담·진단', '생산 일정이 벽걸이 달력 한 곳에만 있었고, 고객사는 진행 상황을 전화로 물어야 알 수 있었습니다.'),
        ('문제 정의', '추출기 세 종류의 용량과 예약을 사람이 직접 맞춰 배정하고 있었고, 그 결과를 고객사와 나눌 창구가 없었습니다.'),
        ('설계', '관리자, 작업자, 고객사 세 역할로 화면을 나누고, 원두 양과 추출기 용량을 비교해 배정하는 규칙을 정했습니다.'),
        ('구축', '온라인 예약, 용량 기준 자동 배정과 수동 변경, 역할별 열람 권한, 두 달치 예약 달력 자동 오픈을 만들었습니다.'),
        ('결과', '고객사가 직접 예약하고, 배정된 일정과 공정 상태를 화면에서 바로 확인합니다.'),
    ],
    'ins': [
        ('상담·진단', '전화, 문자, 카카오톡으로 들어오는 하루 약 100건의 문의가 모두 대표 한 사람에게 몰렸습니다.'),
        ('문제 정의', '문의를 읽고 유형을 나눈 뒤 맞는 설계사를 고르는 판단을 대표가 매번 직접 하고 있었습니다.'),
        ('설계', '문의를 5개 유형으로 나누고, 설계사 배정 점수 9개 항목의 가중치를 관리자가 정하게 했습니다. 응답이 없으면 다시 배정합니다.'),
        ('구축', '채널별 접수 통합과 중복 제거, 규칙 기반 자동 배정, 설계사별 열람 제한, 설계사·고객 양쪽 알림톡을 만들었습니다.'),
        ('결과', '접수 즉시 유형이 나뉘고 규칙대로 배정되며, 응답이 없으면 다른 설계사에게 자동으로 넘어갑니다.'),
    ],
    'ad': [
        ('상담·진단', '스크립트, 이미지, 영상, 자막을 각각 다른 도구에서 만들고 파일을 옮겨 붙이고 있었습니다.'),
        ('문제 정의', '단계 사이를 사람이 손으로 잇고 있었고, 규격이 바뀔 때마다 같은 작업을 다시 해야 했습니다.'),
        ('설계', '브리핑, 스크립트, 이미지, 영상·자막의 4단계로 나누고, 단계마다 담당자가 확인하고 고치게 했습니다.'),
        ('구축', '컷 단위 스크립트 생성, 규격별 이미지 생성, 영상 작업 대기열, 음성에 맞춘 자막 자동 생성을 만들었습니다.'),
        ('결과', '브리핑 하나로 단계별 결과물이 만들어지고, 확인을 마친 소재를 규격별로 한 번에 내려받습니다.'),
    ],
    'meat': [
        ('상담·진단', '두 도매 사이트를 번갈아 열어 부위별 등급과 kg당 가격을 눈으로 비교하고 있었습니다.'),
        ('문제 정의', '좋은 상품을 고르는 사장님의 기준(등급, 마블링, 성숙도 등)이 머릿속에만 있어 다른 사람에게 맡길 수 없었습니다.'),
        ('설계', '기준을 엑셀 파일로 꺼내 사장님이 직접 고칠 수 있게 하고, 통과한 상품만 kg당 단가순으로 보여 주기로 했습니다.'),
        ('구축', '두 도매처 상품 자동 수집, 로그인 정보 암호화 저장, 설치 없이 더블클릭으로 도는 실행 파일을 만들었습니다.'),
        ('결과', '프로그램을 실행하면 약 11분 만에 기준을 통과한 상품의 비교표가 엑셀로 만들어집니다.'),
    ],
    'resale': [
        ('상담·진단', '구글 시트에 적힌 매물 1,300여 건의 링크를 하나씩 열어 상태와 가격을 확인하고 있었습니다.'),
        ('문제 정의', '확인할 목록은 이미 시트에 정리되어 있었고, 사람이 하던 일은 열어 보고 적는 반복뿐이었습니다.'),
        ('설계', '쓰던 시트 양식은 그대로 두고, 확인 결과를 같은 시트에 색으로 표시하는 방식으로 정했습니다.'),
        ('구축', '구글 시트 직접 연동, 차단 없는 매물 점검, 더블클릭 실행을 만들었고, 거래 사이트 구조가 바뀌었을 때 수집 부분만 바꿔 복구했습니다.'),
        ('결과', '실행 한 번으로 1,322건의 상태와 가격 변동이 시트에 색으로 표시됩니다.'),
    ],
}
# 연결할 수 있는 범위: 지금 쓰는 도구 기준. 각 항목은 실제 사례로 뒷받침한다.
CAPS = [
    ('엑셀 · 구글 시트', '지금 쓰는 시트를 그대로 읽고, 결과를 같은 시트에 다시 써 넣습니다.', 'resale'),
    ('카카오톡 · 알림톡', '카카오톡 챗봇으로 문의를 받고, 담당자와 고객에게 알림톡을 보냅니다.', 'ins'),
    ('홈페이지 문의 · 신청서', '홈페이지 양식과 신청서로 들어온 내용을 한 곳에 모아 정리합니다.', 'ins'),
    ('웹 관리자 화면', '예약, 문의, 고객 관리를 브라우저에서 하고, 역할마다 볼 수 있는 범위를 나눕니다.', 'erp'),
    ('설치 없는 자동화 프로그램', '매장이나 사무실 PC에서 더블클릭으로 도는 프로그램을 만듭니다.', 'meat'),
    ('AI 초안 생성', '스크립트, 이미지, 영상, 자막 초안을 AI로 만들고 사람이 확인해 고칩니다.', 'ad'),
]
STACK = [('nextjs', 'Next.js'), ('typescript', 'TypeScript'), ('supabase', 'Supabase'), ('postgres', 'PostgreSQL'),
         ('python', 'Python'), ('google-sheets', 'Google Sheets'), ('appscript', 'Apps Script'), ('vercel', 'Vercel'),
         ('claude', 'Claude API'), ('gemini', 'Gemini')]
SVC_SHOT = {'erp': 'erp-booking.jpg', 'ins': 'ins-inquiries.jpg', 'meat': 'resale-sheet.jpg', 'ad': 'ad-cuts.jpg'}
SVC_ICON = {
    'erp': '<rect width="7" height="9" x="3" y="3" rx="1"/><rect width="7" height="5" x="14" y="3" rx="1"/><rect width="7" height="9" x="14" y="12" rx="1"/><rect width="7" height="5" x="3" y="16" rx="1"/>',
    'ins': '<polyline points="22 12 16 12 14 15 10 15 8 12 2 12"/><path d="M5.45 5.11 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"/>',
    'meat': '<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>',
    'ad': '<path d="M20.2 6 3 11l-.9-2.4c-.3-1.1.3-2.2 1.3-2.5l13.5-4c1.1-.3 2.2.3 2.5 1.3Z"/><path d="m6.2 5.3 3.1 3.9"/><path d="m12.4 3.4 3.1 4"/><path d="M3 11h18v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Z"/>',
}

# 12-21 크몽 공개 프로필(kmong.com/@코드보다)에서 확인한 실제 값. 후기 원문은 고치지 않는다.
KMONG = 'https://kmong.com/@%EC%BD%94%EB%93%9C%EB%B3%B4%EB%8B%A4'
KMONG_STAT = ('5.0', '후기 7개', '거래 8건', '2026년 12월 기준')
REVIEWS = [
    ('빠른 작업물과, 정확한 니즈를 파악하시고 처리해주셔서 감사합니다', '2026.10'),
    ('작업물 만족하고 수정도 바로 조치해주십니다!', '2026.09'),
    ('예정보다 빠른 업무처리로 빠르게 진행이 완료되었습니다! 강추해요~~!!', '2026.09'),
    ('작업물도 너무 좋고 설명도 친절하게 잘 해주셔서 너무 만족스럽니다. 다음에 또 이용하겠습니다.', '2026.06'),
]
# 사례 수치: 프로젝트 기록(BRIEF·LOG)에서 확인한 값만. 없으면 비워 둔다.
METRICS = {
    'erp': [('구현 기간', '약 4주'), ('화면', '34개'), ('사용자 역할', '3개')],
    'ins': [('하루 문의', '약 100건'), ('화면 응답', '2.3초→0.5초'), ('파일럿 개발', '2주')],
    'meat': [('개발 기간', '4일'), ('1회 실행', '약 11분'), ('납품 후 사용', '5주 이상')],
    'resale': [('한 번에 점검', '1,322건'), ('점검 시간', '33분'), ('개발 기간', '4일')],
    'ad': [('개발 기간', '약 8주'), ('화면', '7개'), ('사람 확인 단계', '4단계')],
}
# 업무 흐름도(납품 전 → 납품 후). FLOW 문장에 있는 사실만 단계로 옮겼다.
BEFORE_AFTER = {
    'erp': (['고객사 전화 예약', '벽걸이 달력에 손으로 기록', '추출기 용량 보고 직접 배정', '진행 상황은 전화로 문의'],
            ['고객사 온라인 예약', '원두 양·용량 기준 자동 배정', '작업자가 공정 상태 입력', '고객사가 화면에서 확인']),
    'ins': (['전화·문자·카카오톡 문의', '대표가 직접 읽고 분류', '맞는 설계사를 골라 전달', '응답이 없으면 다시 챙김'],
            ['채널별 문의 자동 접수·중복 제거', '5개 유형으로 자동 분류', '배정 점수 9개 항목으로 배정', '미응답 시 자동 재배정']),
    'meat': (['도매 사이트 A 열기', '도매 사이트 B 열기', '등급·kg당 가격 눈으로 비교', '머릿속 기준으로 고르기'],
             ['실행 파일 더블클릭', '두 도매처 상품 자동 수집', '엑셀 기준표로 선별', 'kg당 단가순 비교표 저장']),
    'resale': (['시트에서 매물 링크 열기', '판매 상태 확인', '가격 확인', '시트에 직접 기록 (1,300여 건 반복)'],
               ['실행 한 번', '시트의 링크 일괄 점검', '판매 중·내려감·가격 변경 판별', '같은 시트에 색으로 표시']),
    'ad': (['스크립트 따로 작성', '이미지 도구로 옮겨 생성', '영상 도구로 옮겨 편집', '자막 따로 작업'],
           ['브리핑 하나 입력', '컷별 스크립트 생성·확인', '규격별 이미지·영상 생성', '음성 맞춤 자막·일괄 내려받기']),
}
PROC_ICON = {
    'chat': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    'sheet': '<rect width="8" height="4" x="8" y="2" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M12 11h4"/><path d="M12 16h4"/><path d="M8 11h.01"/><path d="M8 16h.01"/>',
    'gear': '<path d="m18 16 4-4-4-4"/><path d="m6 8-4 4 4 4"/><path d="m14.5 4-5 16"/>',
    'window': '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
}
SVC_ID = {'erp': 'system', 'ins': 'inquiry', 'meat': 'automation', 'ad': 'ai'}
ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>'
KAKAO_ICON = '<svg class="kk" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 3C6.5 3 2 6.6 2 11c0 2.8 1.9 5.3 4.7 6.7l-1 3.6c-.1.3.3.6.6.4l4.3-2.8c.5.1.9.1 1.4.1 5.5 0 10-3.6 10-8S17.5 3 12 3z"/></svg>'
e = html.escape


def dims(f):
    return Image.open(os.path.join(ROOT, 'img', f)).size


def shot(p, f, alt, cls='shot', lazy=True):
    """스크린샷을 원본 비율 그대로, 원본보다 크게 늘리지 않고 보여 준다 (max-width = 원본 너비)."""
    w, h = dims(f)
    return (f'<figure class="{cls}" style="max-width:{w}px"><img src="{p}img/{f}" width="{w}" height="{h}" alt="{e(alt)}"'
            f'{" loading=\"lazy\"" if lazy else ""}></figure>')


def thumb(p, f, alt):
    """카드용: 고정 16:10 판 안에 화면 전체를 넣는다(잘라내거나 확대하지 않음)."""
    w, h = dims(f)
    return f'<div class="thumb"><img src="{p}img/{f}" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy"></div>'


def icon(p, k, name):
    return f'<li><img src="{p}assets/icons/{k}.svg" alt="" width="28" height="28"><span>{e(name)}</span></li>'


def head_block(p, title, desc, extra_css=''):
    return f'''<!doctype html>
<html lang="ko" data-type="service" data-radius="soft" data-buttons="block" data-motion>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="page-type" content="service"><meta name="site-kind" content="other">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website"><meta property="og:image" content="https://codeboda.com/share.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f6f7f9">
<meta name="google-site-verification" content="omi_F4nuqi-W9N4Gdx_z_LG-tmtxHrszE_13VmxKZZg">
<meta name="naver-site-verification" content="d433f50c0eb6d777f2a919a6c22adb0c7db0c3b9">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-54NRHB4RRF"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","G-54NRHB4RRF");</script>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="{p}assets/system.css">
<link rel="stylesheet" href="{p}assets/ui/cards.css">
<link rel="stylesheet" href="{p}assets/motion/motion.css">
<link rel="stylesheet" href="{p}assets/layout/layout.css">
<link rel="stylesheet" href="{p}assets/icons/icon.css">
{extra_css}<link rel="stylesheet" href="{p}ui.css">
<link rel="stylesheet" href="{p}site.css">
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700) // ui-craft-detect-ignore-rule: setTimeout-animation
</script>
<script>document.documentElement.classList.add('mo-js');setTimeout(()=>document.documentElement.classList.add('mo-safe'),2500) // ui-craft-detect-ignore-rule: setTimeout-animation
</script>
</head>
<body>
'''


def nav(p, active):
    def cur(k): return ' aria-current="page"' if k == active else ''
    svc = ''.join(f'<a href="{p}services.html#{SVC_ID[k]}">{e(n)}<span>{e(NAV_SHORT[k])}</span></a>' for n, d, _, k in SERVICES)
    return f'''<header class="nav nav--centre">
  <div class="wrap nav__bar">
    <a class="skip-link" href="#top">본문으로 건너뛰기</a>
    <a class="nav__logo wordmark" href="{p}index.html">CODEBODA</a>
    <nav class="nav__links" aria-label="주 메뉴">
      <div class="nav__item">
        <a class="nav__link" href="{p}services.html"{cur('services')}>서비스 <svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5l3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
        <div class="nav__menu"><div class="wrap grid">
          <div class="menu-col span-5"><p class="t-label">하는 일</p>{svc}</div>
          <div class="menu-col span-3"><p class="t-label">진행</p><a href="{p}services.html#process">진행 방식<span>진단 · 정의 · 개발 · 인계 네 단계</span></a><a href="{p}contact.html">상담 신청<span>초기 상담은 무료</span></a></div>
          <a class="menu-card span-3 start-10" href="{p}work/erp.html"><div class="panel"><img class="frame__img" src="{p}img/erp-admin.jpg" width="1199" height="900" alt="추출기별 생산 일정을 보여 주는 관리자 캘린더"></div><span class="t-card">생산 예약과 공정 관리</span><span class="t-small muted">제조사 납품 사례</span></a>
        </div></div>
      </div>
      <div class="nav__item"><a class="nav__link" href="{p}work/index.html"{cur('work')}>납품 사례</a></div>
      <div class="nav__item"><a class="nav__link" href="{p}company.html"{cur('company')}>회사 소개</a></div>
      <div class="nav__item"><a class="nav__link" href="{p}contact.html"{cur('contact')}>문의</a></div>
    </nav>
    <div class="nav__actions"><a class="btn btn--primary btn--accent" href="{p}contact.html">프로젝트 문의하기</a></div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="메뉴"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>
  </div>
</header>
'''


def footer(p, close=True):
    cta = f'''    <div class="cta-band">
      <div>
        <h2 id="close-h">업무 시스템 구축·자동화 상담</h2>
        <p class="cta-band__sub">개선이 필요한 업무를 남겨 주시면 평일 기준 24시간 안에 회신드립니다. 초기 상담은 무료입니다.</p>
      </div>
      <div class="cta-band__act">
        <a class="btn btn--primary btn--accent btn--lg" href="{p}contact.html">프로젝트 문의하기{ARROW}</a>
        <a class="btn btn--kakao btn--lg" href="{KAKAO}">{KAKAO_ICON}카카오톡으로 상담하기</a>
        <p class="cta-band__mail">이메일 <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
    </div>
''' if close else ''
    return f'''<footer class="footer closing ground-inverse" id="contact" aria-labelledby="{'close-h' if close else 'foot-h'}">
  <div class="wrap">
{cta}    <div class="closing__links">
      <div class="grid">
        <div class="span-4 stack-4">
          <a class="nav__logo wordmark" href="{p}index.html">CODEBODA</a>
          <p class="footer__lede"{'' if close else ' id="foot-h"'}>맞춤 업무 시스템 · 자동화 프로그램 개발</p>
        </div>
        <div class="span-2 footer__col"><h3>서비스</h3><ul><li><a href="{p}services.html">하는 일</a></li><li><a href="{p}services.html#process">진행 방식</a></li></ul></div>
        <div class="span-2 footer__col"><h3>납품 사례</h3><ul><li><a href="{p}work/index.html">전체 사례</a></li><li><a href="{p}work/erp.html">제조</a></li><li><a href="{p}work/ins.html">보험</a></li><li><a href="{p}work/meat.html">외식</a></li><li><a href="{p}work/ad.html">광고</a></li><li><a href="{p}work/resale.html">커머스</a></li></ul></div>
        <div class="span-2 footer__col"><h3>회사 소개</h3><ul><li><a href="{p}company.html">회사 소개</a></li><li><a href="{p}company.html#info">회사 정보</a></li></ul></div>
        <div class="span-2 footer__col"><h3>문의</h3><ul><li><a href="{p}contact.html">문의 양식</a></li><li><a href="{KAKAO}">카카오톡 채널</a></li></ul></div>
      </div>
      <div class="footer__legal">
        <span>상호 코드보다 · 대표 {CEO} · 사업자등록번호 473-11-03249 · {EMAIL}</span>
        <span><a href="{p}privacy.html"><b>개인정보처리방침</b></a> &nbsp; &copy; 2026 CODEBODA</span>
      </div>
    </div>
  </div>
</footer>
'''


def scripts(p, extra=''):
    return (f'<script type="module" src="{p}assets/system.js"></script>\n<script type="module" src="{p}assets/motion/motion.js"></script>\n'
            f'{extra}</body>\n</html>\n')


def page_head(title, lead, crumb=''):
    return f'''  <section class="page-head ground-inverse" data-enter aria-labelledby="page-h">
    <div class="wrap">
      {crumb}<h1 id="page-h">{e(title)}</h1>
      <p class="page-head__lead">{e(lead)}</p>
    </div>
  </section>
'''


def write(path, s):
    full = os.path.join(ROOT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(s); print('wrote', path)


THUMB = {'meat': 'meat-thumb.jpg', 'resale': 'resale-thumb.jpg'}   # 4:1 시트는 왼쪽 위만 원본 배율로 잘라 카드에 쓴다


def story(p, c, compact=False):
    """사례 = 문제 → 해결 → 결과. 홈(compact)은 제목과 결과 숫자만, 상세 흐름은 사례 페이지에."""
    f, d = c['shots'][0]
    f = THUMB.get(c['slug'], f)
    href = f'{p}work/{c["slug"]}.html'
    kpi = ''.join(f'<li><b>{e(v)}</b><span>{e(a)}</span></li>' for a, v in METRICS[c['slug']])
    return f'''<article class="story">
        <a class="story__media" href="{href}" tabindex="-1" aria-hidden="true">{MOCK[c["slug"]]()}</a>
        <div class="story__body">
          <p class="story__ind">{e(c["ind"])} · {e(c["form"])}</p>
          <h3><a href="{href}">{e(c["title"])}</a></h3>
          {"" if compact else f"""<dl class="story__pb">
            <div><dt>진단</dt><dd>{e(FLOW[c["slug"]][0][1])}</dd></div>
            <div><dt>원인</dt><dd>{e(FLOW[c["slug"]][1][1])}</dd></div>
            <div><dt>해결</dt><dd>{e(c["after"])}</dd></div>
          </dl>"""}
          <ul class="story__kpi" aria-label="프로젝트 수치">{kpi}</ul>
          {f'<a class="story__more" href="{href}">{e(c["ind"])} 사례 자세히 보기{ARROW}</a>' if compact else ""}
        </div>
      </article>'''


def flow(slug):
    return '<ol class="flow">' + ''.join(
        f'<li class="flow__step{" flow__step--end" if i == 5 else ""}"><span class="flow__n">{i:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>'
        for i, (t, d) in enumerate(FLOW[slug], 1)) + '</ol>'


# _tools/blender/key.py 로 렌더한 유리 질감 이미지(v6/img/r). 장식이라 alt 비움.
SVC_RENDER = {'erp': 'stack', 'ins': 'msgs', 'meat': 'flow', 'ad': 'ai'}


def render(p, name, cls='', eager=False):
    return (f'<img class="{cls}" src="{p}img/r/{name}-1200.webp" srcset="{p}img/r/{name}-720.webp 720w, {p}img/r/{name}-1200.webp 1200w" '
            f'sizes="(max-width: 1023px) 50vw, 25vw" alt="" width="1200" height="900"{"" if eager else " loading=\"lazy\""} decoding="async">')


def caps(p):
    return '<ul class="caps">' + ''.join(
        f'<li><h3>{e(t)}</h3><p>{e(d)}</p><a class="caps__case" href="{p}work/{k}.html">관련 사례 · {e(CASE[k]["ind"])}</a></li>'
        for t, d, k in CAPS) + '</ul>'


def checklist():
    return '''<div class="checklist" role="img" aria-label="기능별 검수표: 기능마다 확인 방법과 확인 상태를 적은 표">
          <div class="checklist__head"><b>기능별 검수표</b><span>생산 예약 시스템 예시 · 4개 중 2개 확인</span></div>
          <table><!-- ui-craft-detect-ignore -->
            <thead><tr><th>기능</th><th>확인 방법</th><th>상태</th></tr></thead>
            <tbody>
              <tr><td>고객사 예약</td><td>용량을 고르면 예약 가능한 날만 열린다</td><td><span class="st st--done">확인 완료</span></td></tr>
              <tr><td>자동 배정</td><td>원두 양에 맞는 추출기로 배정된다</td><td><span class="st st--done">확인 완료</span></td></tr>
              <tr><td>공정 상태</td><td>고객사 화면에 진행 단계가 보인다</td><td><span class="st st--now">확인 중</span></td></tr>
              <tr><td>역할별 권한</td><td>고객사는 자기 예약만 본다</td><td><span class="st">예정</span></td></tr>
            </tbody>
          </table>
        </div>'''


def ico(paths, cls):
    return f'<span class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24">{paths}</svg></span>'


def meta_line(slug):
    return ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in METRICS.get(slug, []))


def ba_diagram(slug):
    """업무 흐름도: 납품 전 → 납품 후 두 줄."""
    def row(label, steps, mod):
        li = ''.join(f'<li>{e(x)}</li>' for x in steps)
        return f'<div class="ba__row ba__row--{mod}"><p class="ba__label">{label}</p><ol class="ba__steps">{li}</ol></div>'
    bef, aft = BEFORE_AFTER[slug]
    return (f'<figure class="doc"><figcaption class="doc__head"><b>업무 흐름도</b><span>{e(CASE[slug]["form"])}</span></figcaption>'
            f'<div class="ba">{row("납품 전", bef, "before")}{row("납품 후", aft, "after")}</div></figure>')


def case_checklist(slug):
    rows = ''.join(f'<tr><td>{e(t)}</td><td>{e(d.split(". ")[0].rstrip("."))}</td><td><span class="st st--done">확인 완료</span></td></tr>'
                   for t, d in CASE[slug]['tech'])
    return (f'<figure class="doc"><figcaption class="doc__head"><b>기능별 검수표</b><span>{len(CASE[slug]["tech"])}개 기능</span></figcaption>'
            f'<table class="doc__table"><!-- ui-craft-detect-ignore --><thead><tr><th>기능</th><th>확인 방법</th><th>결과</th></tr></thead><tbody>{rows}</tbody></table></figure>')


def reviews(p):
    lis = ''.join(f'<li><blockquote>{e(t)}</blockquote><p>크몽 구매 후기 · {e(d)}</p></li>' for t, d in REVIEWS)
    num, cnt, deals, when = KMONG_STAT
    return f'''<section class="section ground-surface" id="reviews" aria-labelledby="rev-h">
    <div class="wrap reviews">
      <div class="reviews__score">
        <h2 id="rev-h">고객 후기</h2>
        <p class="reviews__num"><span aria-hidden="true">★</span>{num}</p>
        <p class="reviews__meta">크몽 {cnt} · {deals} · {when}</p>
        <a class="story__more about__more" href="{KMONG}" target="_blank" rel="noopener">크몽에서 후기 원문 보기{ARROW}</a>
      </div>
      <ul class="reviews__list">{lis}</ul>
    </div>
  </section>
'''


def process_flow(p):
    return '<ol class="pflow">' + ''.join(
        f'<li class="pflow__step">{ico(PROC_ICON[_], "pflow__icon")}<span class="pflow__n">{i:02d}</span>'
        f'<h3>{e(t)}</h3><p>{e(d)}</p><p class="pflow__out">{e(o)}</p></li>'
        for i, (t, d, o, _) in enumerate(PROCESS, 1)) + '</ol>'


def registry_rows():
    return ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span><a class="link" href="{u}">{e(c)}</a></li>' for a, b, c, u in REGISTRY)


# ---------------------------------------------------------------- 홈
def build_index():
    p = ''
    svc_cards = ''.join(
        f'<li><a class="svc-card" href="services.html#{SVC_ID[k]}">'
        f'<span class="svc-card__icon" aria-hidden="true"><svg viewBox="0 0 24 24">{SVC_ICON[k]}</svg></span>'
        f'<h3>{e(n)}</h3><p>{e(d)}</p><span class="svc-card__more">자세히 보기{ARROW}</span></a></li>' for n, d, _, k in SERVICES)
    cards = ''.join(story(p, CASE[k], compact=True) for k in ['erp', 'ins', 'meat'])   # 업종·규모가 다른 셋
    body = head_block(p, '코드보다: 중소기업 업무 시스템 맞춤 개발',
                      '엑셀과 메신저로 하던 중소기업의 예약·문의·매입 업무를 회사 방식 그대로 웹 시스템과 자동화 프로그램으로 만들어 납품합니다.',
                      '<link rel="stylesheet" href="assets/moments/word-highlight/moment.css">\n<link rel="modulepreload" href="assets/moments/moments.js"><link rel="modulepreload" href="assets/moments/lib.js"><link rel="modulepreload" href="assets/moments/word-highlight/moment.js">\n')
    body += nav(p, 'home')
    body += f'''<main id="top">
  <section class="hero hero--co ground-inverse" data-enter aria-labelledby="hero-h">
    <div class="wrap hero-co__in">
      <div class="hero-co__text">
        <p class="eyebrow">맞춤 업무 시스템 · 업무 자동화</p>
        <h1 id="hero-h">엑셀과 메신저로 흩어진 업무를 <br><span class="hl">하나의 시스템으로</span></h1>
        <p class="hero-co__lead">생산·예약·문의 관리 시스템과 반복 업무 자동화 프로그램을 만듭니다. <br>업무 진단, 개발, 검수, 인계를 대표가 직접 맡습니다.</p>
        <div class="btn-row"><a class="btn btn--primary btn--accent" href="contact.html">프로젝트 문의하기{ARROW}</a><a class="btn btn--secondary" href="work/index.html">납품 사례 보기{ARROW}</a></div>
        <p class="hero-rating"><span class="hero-rating__stars" aria-hidden="true">★★★★★</span><b>{KMONG_STAT[0]}</b><a href="{KMONG}" target="_blank" rel="noopener">크몽 구매 후기 7개</a></p>
      </div>
      <div class="hero-co__stack" aria-hidden="true">{MOCK['ins']()}{MOCK['meat']()}{MOCK['erp']()}</div>
    </div>
  </section>

  <section class="section" id="services" aria-labelledby="services-h">
    <div class="wrap">
      <div class="section-head"><h2 id="services-h">맡는 일은 네 가지입니다</h2></div>
      <ul class="svc-cards">{svc_cards}</ul>
    </div>
  </section>

  <section class="section ground-inverse" id="work" aria-labelledby="work-h">
    <div class="wrap">
      <div class="section-head section-head--row"><div><h2 id="work-h">업종별 납품 사례</h2></div>
        <a class="btn btn--secondary" href="work/index.html">납품 사례 모두 보기{ARROW}</a></div>
      <div class="stories">{cards}</div>
    </div>
  </section>

{reviews(p)}
  <section class="section" id="process" aria-labelledby="process-h">
    <div class="wrap">
      <div class="section-head"><h2 id="process-h">프로젝트는 네 단계로 진행합니다</h2><p class="sub">단계마다 확인하실 문서를 드립니다.</p></div>
      {process_flow(p)}
    </div>
  </section>

  <section class="section" id="about" aria-labelledby="about-h">
    <div class="wrap"><div class="about-grid">
      <div>
        <h2 id="about-h" class="mo-wh__text">수작업 업무를 시스템으로 옮기는 <br>업무 시스템 개발 파트너</h2>
        <p class="about__sub">웹 시스템, 윈도우 프로그램, 구글 시트 연동까지 각 회사의 업무 환경에 맞는 방식으로 개발합니다.</p>
        <a class="story__more about__more" href="company.html">회사 소개 자세히 보기{ARROW}</a>
      </div>
      <div class="co-card">
        <h3>회사 개요</h3>
        <dl class="co-facts">
          <div><dt>회사명</dt><dd>코드보다 (CODEBODA)</dd></div>
          <div><dt>대표</dt><dd>문현민</dd></div>
          <div><dt>설립</dt><dd>2025년 6월</dd></div>
          <div><dt>개발 분야</dt><dd>맞춤 업무 시스템 · 업무 자동화 · AI 업무 도구</dd></div>
          <div><dt>납품 분야</dt><dd>제조 · 보험 · 외식 · 광고 · 커머스</dd></div>
          <div><dt>운영 원칙</dt><dd>서버·데이터는 고객 명의 계정에 구축 <br>인계 후 유지보수 대응</dd></div>
        </dl>
      </div>
    </div></div>
  </section>
</main>
'''
    body += footer(p) + scripts(p, '<script type="module" src="assets/layout/layout.js"></script>\n')
    write('index.html', body)


# ---------------------------------------------------------------- 서비스
def build_services():
    p = ''
    blocks = ''
    for i, (n, d, items, k) in enumerate(SERVICES):
        c = CASE[k]
        lis = ''.join(f'<li>{e(x)}</li>' for x in items)
        flip = ' svc--flip' if i % 2 else ''
        blocks += f'''  <section class="section svc{flip}" id="{SVC_ID[k]}" aria-labelledby="svc-{k}">
    <div class="wrap svc__grid">
      <div class="svc__text">
        <h2 id="svc-{k}">{e(n)}</h2>
        <p class="lead">{e(d)}</p>
        <ul class="ticks">{lis}</ul>
        <p class="svc__case">관련 사례 · <a class="link" href="work/{k}.html">{e(c['title'])}</a></p>
      </div>
      <div class="svc__shot">{MOCK[k]()}</div>
    </div>
  </section>
'''
    body = head_block(p, '서비스: 코드보다', '맞춤 업무 시스템, 문의·알림 자동화, 반복 업무 자동화, AI 업무 도구를 개발합니다.')
    body += nav(p, 'services') + '<main id="top">\n'
    body += page_head('서비스', '회사마다 다른 업무 방식을 그대로 옮긴 시스템과 자동화 프로그램을 만듭니다.')
    body += blocks
    body += f'''  <section class="section ground-surface" id="process" aria-labelledby="process-h">
    <div class="wrap">
      <div class="section-head"><h2 id="process-h">진행 방식</h2></div>
      {process_flow(p)}
      <div class="pflow__check">{checklist()}</div>
    </div>
  </section>
  <section class="section" id="stack" aria-labelledby="stack-h">
    <div class="wrap">
      <div class="section-head"><h2 id="stack-h">연결할 수 있는 범위</h2><p class="sub">새 도구로 옮기라고 하지 않습니다. 지금 쓰시는 도구에 그대로 붙입니다.</p></div>
      {caps(p)}
    </div>
  </section>
</main>
'''
    write('services.html', body + footer(p) + scripts(p))


# ---------------------------------------------------------------- 사례 목록·상세
def build_work():
    p = '../'
    cards = ''.join(story(p, c) for c in CASES)
    body = head_block(p, '납품 사례: 코드보다', '제조, 보험, 광고, 외식, 커머스 업종에 납품한 업무 시스템과 자동화 프로그램 사례입니다.')
    body += nav(p, 'work') + '<main id="top">\n'
    body += page_head('납품 사례', '고객사 이름과 운영 데이터는 빼고, 납품한 시스템의 화면 구조를 예시 데이터로 보여 드립니다. 실제 캡처는 사례 상세에 있습니다.')
    body += f'''  <section class="section" aria-label="사례 목록">
    <div class="wrap"><div class="stories">{cards}</div></div>
  </section>
</main>
'''
    write('work/index.html', body + footer(p) + scripts(p))

    for i, c in enumerate(CASES):
        nxt = CASES[(i + 1) % len(CASES)]
        facts = ''.join(f'<div class="facts__kpi"><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in c['facts'])
        shots = ''.join(f'<div class="case-shot"><p class="case-shot__note"><b>{e(d.split(" · ")[0])}</b>{e(d.split(" · ", 1)[1]) if " · " in d else ""}</p>{shot(p, f, d.split(" · ")[0] + " 화면")}</div>' for f, d in c['shots'])
        tech = ''.join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in c['tech'])
        stack = ''.join(f'<li>{e(s)}</li>' for s in c['stack'])
        note = f'<p class="note">{e(c["shot_note"])}</p>' if c.get('shot_note') else ''
        crumb = f'<p class="crumb"><a href="index.html">납품 사례</a> / {e(c["ind"])}</p>'
        body = head_block(p, f'{c["short"]}: 코드보다 납품 사례', c['lead'])
        body += nav(p, 'work') + '<main id="top">\n'
        body += page_head(c['title'], c['lead'], crumb)
        body += f'''  <section class="section" aria-labelledby="ov-h">
    <div class="wrap">
      <h2 id="ov-h" class="visually-hidden">개요</h2>
      <dl class="facts facts--case"><div><dt>업종</dt><dd>{e(c["ind"])}</dd></div><div><dt>형태</dt><dd>{e(c["form"])}</dd></div>{meta_line(c["slug"])}</dl>
      <div class="section-head section-head--gap"><h2 id="flow-h">문제와 해결 과정</h2></div>
      {flow(c["slug"])}
      <div class="ov"><div class="ov__ui">{MOCK[c["slug"]]()}</div></div>
    </div>
  </section>
  <section class="section ground-surface" aria-labelledby="docs-h">
    <div class="wrap">
      <div class="section-head"><h2 id="docs-h">프로젝트 산출물</h2><p class="sub">진행 중에 드리는 문서 형식 그대로, 고객 정보를 빼고 다시 정리했습니다.</p></div>
      <div class="docs">{ba_diagram(c["slug"])}{case_checklist(c["slug"])}</div>
    </div>
  </section>
  <section class="section" aria-labelledby="shots-h">
    <div class="wrap">
      <div class="section-head"><h2 id="shots-h">실제 납품 화면</h2><p class="sub">위 화면은 구조를 예시 데이터로 다시 그린 것이고, 아래는 실제 납품한 화면의 캡처입니다.</p>{note}</div>
      {shots}
    </div>
  </section>
  <section class="section ground-surface" aria-labelledby="tech-h">
    <div class="wrap">
      <div class="section-head"><h2 id="tech-h">어떻게 만들었나</h2></div>
      <ul class="tech">{tech}</ul>
      <ul class="chips" aria-label="사용 기술">{stack}</ul>
      <p class="next"><a class="link" href="index.html">목록으로</a><span>다음 사례 · <a class="link" href="{nxt["slug"]}.html">{e(nxt["title"])}</a></span></p>
    </div>
  </section>
</main>
'''
        write(f'work/{c["slug"]}.html', body + footer(p) + scripts(p))


# ---------------------------------------------------------------- 회사
def build_company():
    p = ''
    roles = ''.join(f'<li>{ico(PROC_ICON[PROCESS[i-1][3]], "pflow__icon")}<span class="step">{i:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p><p class="roles__out"><span>산출물</span>{e(o)}</p></li>'
                    for i, (t, d, o) in enumerate(ROLES, 1))
    record = ''.join(f'<tr><td>{e(c["ind"])}</td><td><a class="link" href="work/{c["slug"]}.html">{e(c["title"])}</a></td><td>{e(c["form"])}</td>'
                     f'<td>{e(" · ".join(b for _, b in METRICS.get(c["slug"], [])) or (c["facts"][0][0] + " · " + c["facts"][0][1]))}</td></tr>' for c in CASES)
    prin = ''.join(f'<li><span class="step">{i}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for i, (t, d) in enumerate(PRINCIPLES, 1))
    body = head_block(p, '회사 소개: 코드보다', f'코드보다는 {FOUNDED}에 설립한 중소기업 업무 시스템 맞춤 개발사입니다.')
    body += nav(p, 'company') + '<main id="top">\n'
    body += page_head('회사 소개', '중소기업 업무를 맞춤 시스템으로 만듭니다.')
    body += f'''  <section class="section" id="greeting" aria-labelledby="greet-h">
    <div class="wrap grid grid--top">
      <div class="span-4"><h2 id="greet-h">인사말</h2><img class="greet__img" src="img/greet-960.jpg" srcset="img/greet-960.jpg 960w, img/greet-1280.jpg 1280w" sizes="(max-width: 1023px) 100vw, 400px" width="1280" height="853" alt="" loading="lazy" decoding="async"></div>
      <div class="span-7 start-6 greet">
        <p class="lead">개발 전에 지금 일하는 방식부터 보고, <br>업무 흐름도를 먼저 드립니다.</p>
        <p>누가 어떤 자료를 보고 무엇을 판단하는지 정리한 뒤, 시스템이 맡을 일과 사람이 남길 일을 나눕니다. 만든 시스템은 고객 명의 계정으로 넘기고, 인계 뒤에도 수정 요청에 대응합니다.</p>
        <p class="sign">코드보다 대표 <b>{CEO}</b></p>
      </div>
    </div>
  </section>
  <section class="section ground-surface" id="info" aria-labelledby="info-h">
    <div class="wrap grid grid--top">
      <div class="span-4"><h2 id="info-h">회사 정보</h2></div>
      <div class="span-7 start-6">
        <dl class="info">
          <div><dt>상호</dt><dd>코드보다 (CODEBODA)</dd></div>
          <div><dt>대표</dt><dd>{CEO}</dd></div>
          <div><dt>설립</dt><dd>{FOUNDED}</dd></div>
          <div><dt>업종</dt><dd>정보통신업 · 응용 소프트웨어 개발 및 공급</dd></div>
          <div><dt>사업자등록번호</dt><dd>473-11-03249</dd></div>
          <div><dt>주요 사업</dt><dd>업무 시스템 맞춤 개발, 문의·알림 자동화, 반복 업무 자동화, AI 업무 도구</dd></div>
          <div><dt>문의</dt><dd><a class="link" href="mailto:{EMAIL}">{EMAIL}</a> · <a class="link" href="{KAKAO}">카카오톡 채널</a></dd></div>
        </dl>
      </div>
    </div>
  </section>
  <section class="section" id="roles" aria-labelledby="roles-h">
    <div class="wrap">
      <div class="section-head"><h2 id="roles-h">프로젝트 수행 체계</h2></div>
      <ol class="roles">{roles}</ol>
    </div>
  </section>
  <section class="section ground-surface" id="record" aria-labelledby="record-h">
    <div class="wrap">
      <div class="section-head"><h2 id="record-h">주요 실적</h2><p class="sub">고객사 이름은 계약에 따라 밝히지 않습니다.</p></div>
      <div class="record"><table><!-- ui-craft-detect-ignore -->
        <thead><tr><th>업종</th><th>프로젝트</th><th>형태</th><th>핵심 결과</th></tr></thead>
        <tbody>{record}</tbody>
      </table></div>
    </div>
  </section>
  <section class="section ground-inverse" id="principles" aria-labelledby="prin-h">
    <div class="wrap">
      <div class="section-head"><h2 id="prin-h">일하는 원칙</h2></div>
      <ol class="principles">{prin}</ol>
    </div>
  </section>
  <section class="section" id="registry" aria-labelledby="reg-h">
    <div class="wrap grid grid--top">
      <div class="span-4"><h2 id="reg-h">등록 사항</h2><p class="sub">오른쪽 기관에서 직접 조회하실 수 있습니다.</p></div>
      <ul class="registry span-7 start-6">{registry_rows()}</ul>
    </div>
  </section>
</main>
'''
    write('company.html', body + footer(p) + scripts(p))


# ---------------------------------------------------------------- 문의
def build_contact():
    p = ''
    body = head_block(p, '문의: 코드보다', '바꾸고 싶은 업무 하나만 적어 주셔도 됩니다. 초기 상담은 무료이고, 평일 기준 24시간 안에 회신드립니다.')
    body += nav(p, 'contact') + '<main id="top">\n'
    body += page_head('프로젝트 문의', '바꾸고 싶은 업무 하나만 적어 주셔도 됩니다. 초기 상담은 무료입니다.')
    body += f'''  <section class="section" aria-labelledby="form-h">
    <div class="wrap grid grid--top">
      <div class="span-4 contact-side">
        <h2 id="form-h">문의 남기기</h2>
        <p class="sub">평일 기준 24시간 안에 적어 주신 연락처로 답장드립니다.</p>
        <a class="btn btn--kakao contact-kakao" href="{KAKAO}">{KAKAO_ICON}카카오톡으로 바로 상담하기</a>
        <dl class="info info--side">
          <div><dt>이메일</dt><dd><a class="link" href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
          <div><dt>상담 비용</dt><dd>무료</dd></div>
        </dl>
      </div>
      <form class="form cform span-7 start-6" id="contactForm" novalidate>
        <div class="field"><label for="fname">이름 또는 회사명</label><input id="fname" type="text" autocomplete="name" required aria-describedby="fname-err"><p class="field__error" id="fname-err" hidden>이름이나 회사명을 적어 주세요.</p></div>
        <div class="field"><label for="fcontact">연락처 (전화번호 또는 이메일)</label><input id="fcontact" type="text" autocomplete="email" required aria-describedby="fcontact-err"><p class="field__error" id="fcontact-err" hidden>답장받을 전화번호나 이메일을 적어 주세요.</p></div>
        <div class="field"><label for="fmsg">어떤 업무를 시스템으로 바꾸고 싶으신가요?</label><textarea id="fmsg" rows="6"></textarea><p class="hint">예: 매주 두 사이트에서 가격을 확인해 엑셀에 옮기고 있어요.</p></div>
        <div class="field consent"><p class="hint">개인정보 수집·이용 안내 · 항목: 이름, 연락처 · 목적: 문의 답장 · 보관: 상담 종료 후 1년. 동의하지 않으시면 카카오톡 채널이나 이메일로 문의하실 수 있습니다. <a class="link" href="privacy.html">개인정보처리방침</a></p><label class="consent__box"><input id="fagree" type="checkbox" required aria-describedby="fagree-err"> 개인정보 수집·이용에 동의합니다 (필수)</label><p class="field__error" id="fagree-err" hidden>개인정보 수집·이용에 동의해 주세요.</p></div>
        <div class="btn-row"><button class="btn btn--primary" type="submit" id="fsub">문의 보내기</button></div>
        <p class="form__status" id="fstatus" role="status" aria-live="polite"></p>
      </form>
    </div>
  </section>
  <section class="section ground-surface" aria-labelledby="faq-h">
    <div class="wrap grid grid--top">
      <div class="span-4"><h2 id="faq-h">자주 묻는 질문</h2></div>
      <div class="faq span-7 start-6">
        <div class="faq__item"><h3>비용은 어떻게 정해지나요?</h3><p>업무를 듣고 기능별 검수표를 만든 뒤, 그 범위로 비용과 일정을 확정합니다. <br>확정 후에 범위가 늘어나면 따로 협의합니다.</p></div>
        <div class="faq__item"><h3>작은 업무 하나도 맡길 수 있나요?</h3><p>네. 엑셀 정리나 사이트 확인처럼 반복되는 일 하나도 프로그램으로 만듭니다. <br>도매가 비교와 매물 점검이 그런 사례입니다.</p></div>
        <div class="faq__item"><h3>만든 시스템은 누구 것인가요?</h3><p>운영 서버와 데이터베이스는 고객 명의 계정에 두고 넘겨드립니다. <br>저희가 없어도 고객사가 계속 쓸 수 있습니다.</p></div>
      </div>
    </div>
  </section>
</main>
'''
    extra = '<script src="https://cdn.jsdelivr.net/npm/@emailjs/browser@4/dist/email.min.js"></script>\n<script src="contact.js"></script>\n'
    write('contact.html', body + footer(p, close=False) + scripts(p, extra))


def build_privacy():
    p = ''
    rows = [
        ('수집 항목', '이름 또는 회사명, 연락처(전화번호 또는 이메일), 문의 내용'),
        ('수집 목적', '문의에 대한 답장과 상담 진행'),
        ('보유 기간', '상담 종료 후 1년. 기간이 지나면 지체 없이 파기합니다.'),
        ('처리 위탁', '문의 양식 내용은 이메일 발송 서비스(EmailJS)를 거쳐 회사 메일로 전달됩니다.'),
        ('방문 통계', '사이트 이용 통계를 위해 Google Analytics를 사용하며, 이 과정에서 쿠키가 쓰입니다. 브라우저 설정으로 쿠키 저장을 거부할 수 있습니다.'),
        ('제3자 제공', '법령에 따른 경우를 제외하고 수집한 정보를 제3자에게 제공하지 않습니다.'),
        ('정보주체의 권리', '본인 정보의 열람·정정·삭제·처리 정지를 아래 이메일로 요청하실 수 있으며, 지체 없이 처리합니다.'),
        ('개인정보 보호책임자', f'대표 {CEO} · {EMAIL}'),
        ('시행일', '2026년 12월 18일'),
    ]
    dl = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in rows)
    body = head_block(p, '개인정보처리방침: 코드보다', '코드보다 홈페이지 문의 양식의 개인정보 처리 방침입니다.')
    body += nav(p, '') + '<main id="top">\n'
    body += page_head('개인정보처리방침', '코드보다는 문의 양식으로 받은 개인정보를 아래 기준에 따라 처리합니다.')
    body += f'''  <section class="section" aria-labelledby="pv-h">
    <div class="wrap">
      <h2 id="pv-h" class="visually-hidden">처리 기준</h2>
      <dl class="co-facts privacy">{dl}</dl>
    </div>
  </section>
</main>
'''
    write('privacy.html', body + footer(p, close=False) + scripts(p))


if __name__ == '__main__':
    build_index(); build_services(); build_work(); build_company(); build_contact(); build_privacy()
