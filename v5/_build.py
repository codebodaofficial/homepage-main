"""v5 회사 사이트 생성기. 내용 수정은 여기서 하고 `python _build.py`로 다시 만든다.
ponytail: 문자열 템플릿 한 파일. 페이지가 20개를 넘으면 정적 사이트 생성기(Astro 등)로 옮길 것.
"""
import os
from html import escape

ROOT = os.path.dirname(os.path.abspath(__file__))
KAKAO = 'https://pf.kakao.com/_lxaxaTX/chat'
EMAIL = 'codeboda.official@gmail.com'

# 대표님 확인 전 값 — 확정되면 문자열만 바꾸면 된다.
TBD_CEO = None      # 예: '문현민'
TBD_ADDR = None     # 예: '경기도 안양시 동안구'
TBD_FOUNDED = None  # 예: '2026년 5월'

CASES = [
 dict(slug='erp', ind='제조', client='콜드브루 추출 제조사', form='웹 시스템', hue=55,
  shot_note='운영 데이터를 빼고 빈 상태로 찍었고, 고객사 로고가 있는 메뉴 영역은 잘라냈습니다.',
  shots=[('erp-booking.jpg', '고객사 예약 캘린더 · 생산할 용량을 고르면 그 용량을 처리할 수 있는 추출기가 남은 날만 예약할 수 있습니다'), ('erp-admin.jpg', '관리자 생산 캘린더 · 기기별로 걸러 보고, 대기·생산 중·완료·휴무 상태를 한 달 단위로 봅니다')],
  title='칠판 달력으로 돌리던 생산 일정을 하나의 시스템으로',
  short='생산 예약과 공정 관리',
  lead='고객사가 원두를 맡기면 소형·중형·대형 추출기에 나눠 생산합니다. 칠판에 적던 일정을 온라인 예약으로 받고, 추출기 용량에 맞춰 배정하고, 공정 상태를 고객사가 직접 확인하게 했습니다.',
  before='칠판 달력에 생산 일정을 적고, 진행 상황은 고객사가 전화로 물어야 알 수 있었습니다.',
  after='고객사가 온라인으로 예약하고, 용량에 맞춰 배정된 일정과 공정 상태를 화면에서 바로 확인합니다.',
  facts=[('추출기 3종', '용량 기준 자동 배정'), ('권한 3단계', '관리자·작업자·고객사'), ('2개월치', '예약 달력 자동 오픈')],
  stack=['Next.js', 'React', 'TypeScript', 'Supabase(PostgreSQL)', 'pg_cron'],
  tech=[
   ('풀스택 웹 시스템', '화면과 서버를 Next.js 하나로 만들고, 데이터는 PostgreSQL에 둡니다. 별도 프로그램 설치 없이 관리자·작업자·고객사가 브라우저로 씁니다.'),
   ('용량 기준 배정', '원두 양과 추출기별 용량을 비교해 들어갈 수 있는 빈 일정을 찾아 배정합니다. 자동 배정이 맞지 않으면 관리자가 수동으로 바꿀 수 있습니다.'),
   ('역할별 권한', '로그인할 때 역할을 확인해 고객사는 자기 예약만, 작업자는 담당 공정만 보도록 서버에서 데이터를 나눕니다.'),
   ('예약 작업 자동화', 'DB 예약 작업(pg_cron)이 정해진 시각에 공정 상태를 바꾸고, 앞으로 두 달치 예약 달력을 자동으로 엽니다.'),
  ]),
 dict(slug='ins', ind='보험', client='보험 상담 플랫폼', form='웹 대시보드 · 자동화', hue=250,
  shots=[('ins-inquiries.jpg', '문의 통합 조회 · 채널·상태·담당별로 걸러 보고 엑셀로 내려받습니다'), ('ins-rules.jpg', '자동 배정 규칙 · 항목별 가중치를 관리자가 직접 조정합니다')],
  title='하루 100건의 문의, 분류부터 설계사 배정까지',
  short='문의 분류와 설계사 배정',
  lead='전화, 문자, 카카오톡으로 대표 한 사람에게 몰리던 문의를 유형별로 자동 분류하고, 규칙에 따라 설계사에게 배정합니다. 설계사와 고객 모두에게 알림톡이 가고, 진행 상황은 대시보드에서 봅니다.',
  before='모든 문의가 대표 한 사람에게 몰려, 직접 읽고 분류해 설계사에게 다시 전달했습니다.',
  after='접수 즉시 유형이 나뉘고 규칙대로 배정되며, 응답이 없으면 다른 설계사에게 자동으로 넘어갑니다.',
  facts=[('하루 약 100건', '전 채널 문의 합계'), ('5개 유형', '문의 자동 분류'), ('9개 항목', '배정 점수 가중치')],
  stack=['Next.js', 'Supabase(RLS)', 'Google Apps Script', '카카오 i 오픈빌더', '알림톡 API', 'Vercel'],
  tech=[
   ('채널별 접수 통합', '카카오톡은 챗봇에서 문의 유형을 고르게 하고, 신청서는 Apps Script가 접수 API로 보냅니다. 같은 연락처가 1시간 안에 다시 넣은 문의는 중복으로 걸러냅니다.'),
   ('배정 규칙', '체결률·전문성·응답속도 같은 항목에 관리자가 가중치를 정하고, 지역·전문분야 조건을 맞춘 설계사 중 점수가 높은 사람에게 배정합니다. 정해진 시간 안에 응답이 없거나 거절하면 직전 담당을 빼고 다시 배정합니다.'),
   ('개인정보 접근 제한', 'DB 행 단위 보안(RLS)으로 설계사는 자기에게 배정된 문의만 볼 수 있습니다. 관리자만 전체를 봅니다.'),
   ('양방향 알림톡', '배정되는 순간 설계사와 고객 모두에게 알림톡을 보냅니다. 고정 IP 중계 서버를 거쳐 발송하고, 성공·실패를 모두 기록합니다.'),
  ]),
 dict(slug='ad', ind='광고', client='중소기업 광고팀', form='웹 앱', hue=20,
  shots=[('ad-cuts.jpg', '컷 이미지 단계 · 컷마다 이미지를 만들고, 한 컷만 골라 다시 만들 수 있습니다'), ('ad-video.jpg', '컷 영상 단계 · 이미지를 영상으로 바꾸고 컷별로 검수합니다'), ('ad-subtitle.jpg', '자막 단계 · 나레이션 타이밍으로 자막 파일을 만들고 직접 고칩니다')],
  title='브리핑 한 장으로 컷 단위 광고 소재까지',
  short='광고 영상 소재 제작',
  lead='제품 정보와 타깃을 입력하면 스크립트, 컷 이미지, 컷 영상, 나레이션과 자막이 차례로 만들어집니다. 단계마다 담당자가 확인하고 고칠 수 있게 설계해 결과물 품질은 팀이 직접 관리합니다.',
  before='스크립트, 이미지, 영상, 자막을 각각 다른 도구에서 만들고 파일을 옮겨 붙였습니다.',
  after='브리핑 하나로 단계별 결과물이 만들어지고, 확인을 마친 소재를 규격별로 한 번에 내려받습니다.',
  facts=[('4단계', '단계마다 사람이 확인'), ('3개 규격', '세로·정사각·가로'), ('일괄 저장', '영상·음성·자막 파일')],
  stack=['Next.js', 'Claude API', 'Gemini 이미지', 'Seedance 영상(fal.ai)', '음성 합성 API', 'Supabase Storage'],
  tech=[
   ('컷 단위 스크립트', 'Claude API가 브리핑을 컷마다 장면 설명·나레이션·이미지 지시문으로 나눈 구조화 데이터로 만듭니다. 컷 단위로 고치고 다시 만들 수 있습니다.'),
   ('규격별 이미지', '세로·정사각·가로 규격마다 이미지를 새로 생성합니다(잘라내기 아님). 실제 제품 사진을 올려 컷 이미지를 바꿀 수도 있습니다.'),
   ('비동기 영상 생성', '이미지를 영상으로 바꾸는 작업은 컷당 몇 분이 걸려 작업 대기열로 돌리고, 컷마다 진행 상태를 화면에 보여줍니다.'),
   ('나레이션과 자막', '음성 합성 결과의 타임스탬프로 자막 파일(SRT)을 자동으로 맞춥니다. 조사에서 줄이 끊기지 않게 나누고, 결과물은 컷 순서대로 묶어 내려받습니다.'),
  ]),
 dict(slug='meat', ind='외식', client='고깃집', form='윈도우 프로그램', hue=10,
  shot_tag='결과 양식', shots=[('meat-result.jpg', '결과 엑셀 · 부위별 기준을 통과한 상품만 kg당 단가 순으로 정리하고, 선호 조건까지 맞으면 ★를 붙입니다 (납품 양식 그대로, 값은 시연용)')],
  title='두 사이트를 오가던 한우 매입 비교를 엑셀 표 하나로',
  short='도매가 비교',
  lead='육류 도매 플랫폼 두 곳에 자동으로 로그인해 상품을 모으고, 사장님이 정한 부위별 기준(등급, 마블링, 성숙도 등)으로 추려 비교표 하나로 정리합니다.',
  before='두 도매 사이트를 번갈아 열어 부위별 등급과 kg당 가격을 눈으로 비교했습니다.',
  after='프로그램을 실행하면 기준을 통과한 상품만 kg당 단가순으로 정리된 엑셀이 만들어집니다.',
  facts=[('도매처 2곳', '상품 자동 수집'), ('5개 부위', '사장님 기준 선별'), ('약 11분', '비교표 완성까지')],
  stack=['Python', 'HTTP 수집', 'openpyxl', 'SQLite', 'Windows DPAPI', '단일 실행 파일(.exe)'],
  tech=[
   ('가벼운 수집 방식', '브라우저를 띄워 클릭하는 대신 도매 사이트가 주고받는 데이터 요청을 직접 불러옵니다. 부위 5개 기준 수천 건을 몇 분 안에 모읍니다.'),
   ('기준은 엑셀로', '등급·마블링·조직감·성숙도·등지방·월령 기준을 엑셀 파일에 적어두면 사장님이 직접 바꿀 수 있습니다. 통과한 상품만 kg당 단가순으로 정렬합니다.'),
   ('계정 보호', '도매처 로그인 정보는 윈도우 암호화(DPAPI)로 그 PC에서만 풀리게 저장합니다. 비밀번호 오류가 쌓여 계정이 잠기지 않도록 로그인은 재시도하지 않습니다.'),
   ('설치 없는 실행', '실행 파일 하나로 만들어 매장 PC에서 더블클릭으로 돌아갑니다. 문제가 생기면 오류 기록 파일이 남아 원인을 바로 찾습니다.'),
  ]),
 dict(slug='resale', ind='커머스', client='중고 거래 판매자', form='윈도우 프로그램 · 구글 시트', hue=140,
  shot_tag='결과 양식', shots=[('resale-sheet.jpg', '점검 후 시트 · J열 링크를 확인해 K열에 상태(내려감은 빨강), M열에 현재가(바뀌면 파랑)를 적습니다 (시트 양식 그대로, 상품은 시연용)')],
  title='1,300건 넘는 매물 상태를 시트에 자동으로',
  short='매물 상태 점검',
  lead='구글 시트에 정리된 매물 링크를 하나씩 확인해 판매 중인지, 내려갔는지, 가격이 바뀌었는지를 색으로 표시합니다. 거래 사이트 구조가 바뀌어 멈췄을 때도 원인을 찾아 복구했습니다.',
  before='시트에 적힌 매물 링크를 하나씩 열어 상태와 가격을 직접 확인했습니다.',
  after='실행 한 번으로 1,300건 넘는 매물의 상태와 가격 변동이 시트에 색으로 표시됩니다.',
  facts=[('1,322건', '차단 없이 점검'), ('더블클릭', '설치 없이 실행'), ('유지보수', '사이트 변경 대응')],
  stack=['Python', 'Google Sheets API', '서비스 계정', '배치 쓰기'],
  tech=[
   ('시트 직접 연동', '서비스 계정으로 구글 시트에 접근해 매물 링크를 읽고, 상태와 가격을 글자 색까지 한 번에 써 넣습니다(배치 쓰기).'),
   ('차단 없는 점검', '매물 페이지에 담긴 데이터를 읽어 판매 중·내려감·가격 변경을 판별합니다. 1,322건을 한 번에 돌려도 차단 없이 끝까지 확인합니다.'),
   ('구조 변경 대응', '거래 사이트가 페이지 구조를 바꿔 멈췄을 때, 원인을 실측으로 확인하고 수집 부분 파일 하나만 교체해 복구했습니다. 시트 양식과 실행 방법은 그대로입니다.'),
   ('비개발자용 실행', '더블클릭 한 번으로 실행하고, 시작할 행과 역순 여부만 물어봅니다. 설정 파일을 열 필요가 없습니다.'),
  ]),
]

SERVICES = [
 ('맞춤 업무 시스템', '예약, 생산, 주문, 고객 관리를 우리 회사 방식 그대로 한곳에서.', ['생산 예약·공정 관리', '역할별 권한', '관리자 화면'], 'erp'),
 ('문의·알림 자동화', '흩어진 문의를 모아 분류하고, 담당자 배정과 안내까지.', ['채널 통합 접수', '규칙 기반 배정', '알림톡 발송'], 'ins'),
 ('반복 업무 자동화', '사이트 확인, 엑셀 정리, 시트 기입을 프로그램이 대신.', ['데이터 수집·비교', '엑셀·구글 시트 연동', '설치 없는 실행 파일'], 'meat'),
 ('AI 업무 도구', '사람이 확인하는 단계를 남긴 채 AI로 결과물을 만드는 도구.', ['생성형 AI 연동', '단계별 검수 흐름', '결과물 일괄 관리'], 'ad'),
]

PRINCIPLES = [
 ('지금 방식부터 듣습니다', '엑셀 한 장, 칠판 한 면까지 실제로 일하는 방식을 먼저 보고, 무엇을 시스템에 맡길지 정합니다. 범위와 비용은 이때 확정합니다.'),
 ('단계마다 확인받습니다', '기능별 검수표를 미리 정하고, 만든 기능은 중간중간 직접 써보시게 합니다. 진행 상황은 매주 보고드립니다.'),
 ('계정과 데이터는 고객 명의로', '운영 서버와 데이터베이스는 고객 명의 계정에 두고 넘겨드립니다. 우리가 없어도 시스템은 고객의 것입니다.'),
 ('넘긴 뒤에도 챙깁니다', '사용 안내서와 함께 인계하고, 연결된 사이트가 바뀌어 멈추는 일까지 유지보수로 대응합니다.'),
]

# 확인 가능한 등록 사항 (2026-05 기준 보유, 대표님 게시 승인 필요)
REGISTRY = [
 ('사업자등록', '473-11-03249', '국세청 홈택스 사업자 상태 조회', 'https://hometax.go.kr'),
 ('소프트웨어사업자 신고', '컴퓨터관련서비스 · 패키지 소프트웨어 개발', '소프트웨어산업협회 사업자 조회', 'https://www.sw.or.kr'),
 ('나라장터 조달업체 등록', '공공기관 입찰 참가 자격', '조달청 나라장터', 'https://www.g2b.go.kr'),
 ('중소기업확인서', '소기업(소상공인)', '중소벤처기업부 중소기업현황정보시스템', 'https://sminfo.mss.go.kr'),
]


PROCESS = [
 ('업무 듣기', '지금 쓰는 엑셀, 칠판, 메신저를 직접 보고 시스템에 맡길 일과 사람이 할 일을 나눕니다.'),
 ('범위와 비용 확정', '기능별 검수표로 만들 것을 정하고, 그 범위로 비용과 일정을 확정합니다.'),
 ('개발과 중간 확인', '만든 기능은 중간중간 직접 써 보시게 하고, 진행 상황은 매주 보고드립니다.'),
 ('인계와 유지보수', '사용 안내서와 함께 고객 명의 계정으로 넘겨드리고, 멈추는 일까지 챙깁니다.'),
]


def menu():
    """헤더 하위 메뉴와 푸터 사이트맵이 함께 쓰는 메뉴 구조 (경로는 사이트 루트 기준)."""
    return [
        ('services', '서비스', 'services.html', [(n, f'services.html#svc-{i + 1}') for i, (n, *_) in enumerate(SERVICES)] + [('진행 방식', 'services.html#process')]),
        ('work', '납품 사례', 'work/', [(f'{c["ind"]} · {c["short"]}', f'work/{c["slug"]}.html') for c in CASES]),
        ('company', '회사', 'company.html', [('회사 소개', 'company.html#about'), ('일하는 원칙', 'company.html#principles'), ('회사 정보', 'company.html#info')]),
    ]


def sub_head(p, sec, title, desc, tabs=()):
    """서브페이지 공통 타이틀 밴드: 경로 + 제목 + 설명 + (같은 메뉴 안) 탭."""
    crumb = f'<a href="{p}index.html">홈</a><span aria-hidden="true">›</span>' + (f'<a href="{p}{sec[1]}">{sec[0]}</a>' if sec[0] != title else f'<span>{title}</span>')
    lnb = ''.join(f'<a href="{href}">{name}</a>' for name, href in tabs)
    lnb = f'<nav class="lnb" aria-label="{title} 하위 메뉴"><div class="wrap lnb-in">{lnb}</div></nav>' if tabs else ''
    return f'''<section class="sub-head"><div class="wrap">
  <p class="crumb">{crumb}</p>
  <h1>{title}</h1>
  <p class="sub-desc">{desc}</p>
</div>{lnb}</section>'''


def row(v, fmt):
    """값이 정해진 항목만 출력. 미확정(None)은 공개 페이지에서 줄째 숨긴다."""
    return fmt.format(escape(v)) if v else ''


def page(path, title, body, desc, active=''):
    depth = path.count('/')
    p = '../' * depth
    cur = ' aria-current="page"'
    nav = ''.join(
        f'<div class="nav-item"><a class="nav-top" href="{p}{href}"{cur if key == active else ""}>{name}</a>'
        f'<div class="nav-sub">{"".join(f'<a href="{p}{h}">{n}</a>' for n, h in subs)}</div></div>'
        for key, name, href, subs in menu())
    sitemap = ''.join(
        f'<div><a class="foot-h" href="{p}{href}">{name}</a>{"".join(f'<a href="{p}{h}">{n}</a>' for n, h in subs)}</div>'
        for _, name, href, subs in menu())
    html = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-54NRHB4RRF"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","G-54NRHB4RRF");</script>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="https://codeboda.com/og-image.png">
<meta property="og:type" content="website">
<link rel="icon" type="image/png" href="{p}../favicon.png">
<title>{escape(title)}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="{p}site.css">
</head>
<body>
<a class="skip" href="#main">본문 바로가기</a>
<header class="nav">
  <div class="wrap nav-in">
    <a class="wordmark" href="{p}index.html">CODEBODA</a>
    <nav class="nav-links" aria-label="주요">{nav}</nav>
    <a class="btn btn-ink btn-sm nav-cta" href="{p}contact.html">문의하기</a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-co">
      <p class="foot-word">CODEBODA</p>
      <dl class="foot-info">
        <div><dt>상호</dt><dd>코드보다</dd></div>
        {row(TBD_CEO, '<div><dt>대표</dt><dd>{}</dd></div>')}
        <div><dt>사업자등록번호</dt><dd>473-11-03249</dd></div>
        {row(TBD_ADDR, '<div><dt>주소</dt><dd>{}</dd></div>')}
        <div><dt>이메일</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
      </dl>
      </div>
      <nav class="foot-map" aria-label="사이트맵">{sitemap}<div><a class="foot-h" href="{p}contact.html">문의</a><a href="{p}contact.html">프로젝트 문의</a><a href="{KAKAO}" target="_blank" rel="noopener">카카오톡 상담</a></div></nav>
    </div>
    <p class="foot-copy">© 2026 CODEBODA</p>
  </div>
</footer>
<script src="{p}site.js"></script>
</body>
</html>
'''
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(html)


def case_card(c, p):
    if c.get('shots'):
        plate = f'<div class="ccard-plate ccard-shot"><img src="{p}img/{c["shots"][0][0]}" alt="{c["ind"]} 사례 {c.get("shot_tag", "실제 화면")}" loading="lazy"></div>'
    else:
        plate = f'<div class="ccard-plate"><span class="ccard-ind">{c["ind"]}</span><span class="ccard-form">{c["form"]}</span></div>'
    return f'''<a class="ccard" href="{p}work/{c["slug"]}.html" style="--h:{c["hue"]}">
  {plate}
  <div class="ccard-body"><p class="ccard-client"><b>{c["ind"]}</b> · {c["client"]}</p><h3>{c["title"]}</h3><p class="ccard-more">사례 보기</p></div>
</a>'''


def cta_band(p):
    return f'''<section class="band">
  <div class="wrap band-in">
    <h2>엑셀 붙잡고 있는 그 업무, 먼저 이야기해 주세요</h2>
    <div class="band-act"><a class="btn btn-paper" href="{p}contact.html">프로젝트 문의하기</a><p>초기 상담은 무료입니다. 평일 기준 24시간 안에 회신드립니다.</p></div>
  </div>
</section>'''


def build():
    # 홈
    crows = ''.join(
        f'<li><a class="crow" href="work/{c["slug"]}.html"><span class="crow-ind">{c["ind"]}</span><span class="crow-client">{c["client"]}</span>'
        f'<b class="crow-title">{c["title"]}</b><span class="crow-stack">{" · ".join(c["stack"][:3])}</span></a></li>' for c in CASES)
    proc = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in PROCESS)
    svc = ''.join(f'<li><h3>{n}</h3><p>{d}</p></li>' for n, d, _, _ in SERVICES)
    reg = ''.join(f'<li><span>{a}</span><b>{b}</b><a href="{u}" target="_blank" rel="noopener">{c}</a></li>' for a, b, c, u in REGISTRY)
    page('index.html', 'CODEBODA — 업무 시스템 개발', f'''
<section class="marquee">
  <div class="wrap">
    <h1>손으로 하던 일을<br>시스템으로 바꿉니다</h1>
    <p class="marquee-sub">코드보다는 생산 일정, 문의 배정, 가격 비교처럼 매일 반복되는 업무를 그 회사 방식대로 맞춤 시스템으로 만드는 소프트웨어 개발사입니다.</p>
    <div class="marquee-act"><a class="btn btn-paper" href="contact.html">프로젝트 문의하기</a><a class="btn btn-ghost" href="work/">납품 사례 보기</a></div>
  </div>
</section>
<section class="proof">
  <div class="wrap">
    <div class="proof-grid">
      <figure><img src="img/ins-inquiries.jpg" alt="보험 상담 문의 통합 조회 화면"><figcaption>보험 · 문의 통합 조회</figcaption></figure>
      <figure><img src="img/ins-rules.jpg" alt="보험 문의 자동 배정 규칙 설정 화면"><figcaption>보험 · 자동 배정 규칙</figcaption></figure>
    </div>
    <p class="proof-note">납품한 시스템의 실제 화면입니다. 시연용 데이터로 찍었고 고객사 로고는 가렸습니다.</p>
  </div>
</section>
<section class="intro">
  <div class="wrap intro-in">
    <p class="intro-lead">칠판 달력, 엑셀 장부, 하루 종일 울리는 문의. 지금 쓰는 방식을 먼저 듣고, 바꿀 부분만 만듭니다.</p>
    <div class="intro-side"><p>기획과 개발, 인계와 유지보수까지 직접 맡습니다. 운영 서버와 데이터는 처음부터 고객 명의 계정에 둡니다. 우리가 없어도 시스템은 고객의 것입니다.</p><a class="tlink" href="company.html">회사 소개</a></div>
  </div>
</section>
<section class="sec sec-tint">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">일하는 순서</p><h2>듣고, 정하고, 만들고, 넘깁니다</h2></div><a class="tlink" href="services.html#process">진행 방식 자세히</a></div>
    <ol class="proc">{proc}</ol>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">납품 사례</p><h2>업종마다, 그 회사 방식대로</h2></div><a class="tlink" href="work/">사례 {len(CASES)}건 전체 보기</a></div>
    <ul class="crows">{crows}</ul>
  </div>
</section>
<section class="sec sec-tint">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">사업 영역</p><h2>이런 일을 만듭니다</h2></div><a class="tlink" href="services.html">서비스 자세히</a></div>
    <ul class="svc-list">{svc}</ul>
  </div>
</section>
<section class="sec">
  <div class="wrap reg">
    <p class="eyebrow">등록 사항</p>
    <h2>확인할 수 있는 정보</h2>
    <p class="reg-note">코드보다의 등록 사항은 각 기관 사이트에서 직접 조회할 수 있습니다.</p>
    <ul class="reg-list">{reg}</ul>
  </div>
</section>
{cta_band('')}''', '중소기업과 소상공인의 반복 업무를 맞춤 시스템으로 바꾸는 소프트웨어 개발사, 코드보다.')

    # 서비스
    rows = ''
    for k, (n, d, items, slug) in enumerate(SERVICES, 1):
        c = next(x for x in CASES if x['slug'] == slug)
        li = ''.join(f'<li>{i}</li>' for i in items)
        rows += f'''<article class="srow" id="svc-{k}">
  <div><h2>{n}</h2><p>{d}</p></div>
  <ul class="srow-items">{li}</ul>
  <a class="srow-case" href="work/{slug}.html"><span>관련 사례 · {c["ind"]}</span>{c["title"]}</a>
</article>'''
    steps = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in PROCESS)
    svc_tabs = [(n, f'#svc-{i + 1}') for i, (n, *_) in enumerate(SERVICES)] + [('진행 방식', '#process')]
    page('services.html', '서비스 — CODEBODA', f'''
{sub_head('', ('서비스', 'services.html'), '서비스', '업무 하나를 정해 시스템으로 바꾸는 일을 합니다. 작은 자동화 프로그램부터 여러 사람이 함께 쓰는 웹 시스템까지 만듭니다.', svc_tabs)}
<section class="sec"><div class="wrap">{rows}</div></section>
<section class="sec sec-tint" id="process"><div class="wrap"><div class="sec-head"><h2>진행 방식</h2></div><ol class="proc">{steps}</ol></div></section>
{cta_band('')}''', '맞춤 업무 시스템, 문의·알림 자동화, 반복 업무 자동화, AI 업무 도구 개발.', 'services')

    # 사례 목록
    allcards = ''.join(case_card(c, '../') for c in CASES)
    filt = '<button type="button" class="chipf" aria-pressed="true" data-f="all">전체</button>' + ''.join(
        f'<button type="button" class="chipf" aria-pressed="false" data-f="{c["slug"]}">{c["ind"]}</button>' for c in CASES)
    page('work/index.html', '납품 사례 — CODEBODA', f'''
{sub_head('../', ('납품 사례', 'work/'), '납품 사례', f'{len(CASES)}개 업종, {len(CASES)}개 시스템. 고객사 이름은 계약상 밝히지 않고, 업종과 만든 방식은 그대로 공개합니다.')}
<section class="sec"><div class="wrap">
  <div class="filters" role="group" aria-label="업종 필터">{filt}</div>
  <div class="cgrid cgrid-all" id="cgrid">{allcards}<a class="ccard ccard-ask" href="../contact.html"><h3>우리 업무도 시스템이 될까요?</h3><p>지금 손으로 하는 일을 적어 보내 주시면, 시스템으로 바꿀 수 있는지부터 답해 드립니다.</p><p class="ccard-more">문의하기</p></a></div>
</div></section>
{cta_band('../')}''', '제조, 보험, 광고, 외식, 커머스 업종에 납품한 업무 시스템 사례.', 'work')

    # 사례 상세
    for i, c in enumerate(CASES):
        nxt = CASES[(i + 1) % len(CASES)]
        facts = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in c['facts'])
        shots = ''.join(f'<figure class="shot"><a href="../img/{f}" target="_blank" rel="noopener"><img src="../img/{f}" alt="{escape(cap)}" loading="lazy"></a><figcaption>{cap}</figcaption></figure>' for f, cap in c.get('shots', []))
        if shots:
            h, note = (('납품한 프로그램의 결과 양식', '고객 자료 대신 시연용 값을 넣어, 프로그램이 만들어 내는 표를 같은 양식으로 출력했습니다.')
                       if c.get('shot_tag') else ('납품한 시스템의 실제 화면', c.get('shot_note', '고객 데이터가 아닌 시연용 데이터로 찍었고, 고객사를 알 수 있는 로고와 일부 이름은 가렸습니다.')))
            shots = f'<h2 class="shots-h">{h}</h2><p class="shots-note">{note}</p>' + shots
        tech = ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in c['tech'])
        stack = ''.join(f'<li>{s}</li>' for s in c['stack'])
        page(f'work/{c["slug"]}.html', f'{c["ind"]} 사례 · {c["short"]} — CODEBODA', f'''
<article>
<section class="chead" style="--h:{c["hue"]}">
  <div class="wrap">
    <p class="crumb"><a href="../index.html">홈</a><span aria-hidden="true">›</span><a href="./">납품 사례</a><span aria-hidden="true">›</span><span>{c["ind"]}</span></p>
    <h1>{c["title"]}</h1>
    <dl class="cmeta">
      <div><dt>업종</dt><dd>{c["client"]}</dd></div>
      <div><dt>형태</dt><dd>{c["form"]}</dd></div>
      <div><dt>상태</dt><dd>납품 완료 · 2026</dd></div>
    </dl>
  </div>
</section>
<section class="sec"><div class="wrap cbody">
  <p class="clead">{c["lead"]}</p>
  <div class="ba">
    <div><h2>이전</h2><p>{c["before"]}</p></div>
    <div><h2>이후</h2><p>{c["after"]}</p></div>
  </div>
  <ul class="cfacts">{facts}</ul>
  {shots}
</div></section>
<section class="sec sec-tint"><div class="wrap">
  <div class="sec-head"><h2>구현 방식</h2></div>
  <div class="tech">{tech}</div>
  <h3 class="stack-h">사용 기술</h3>
  <ul class="stack">{stack}</ul>
</div></section>
<section class="sec sec-next"><div class="wrap">
  <a class="next" href="{nxt["slug"]}.html"><span>다음 사례 · {nxt["ind"]}</span>{nxt["title"]}</a>
</div></section>
</article>
{cta_band('../')}''', f'{c["ind"]} 업종 납품 사례: {c["title"]}', 'work')

    # 회사 소개
    pr = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in PRINCIPLES)
    regrows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td><a href="{u}" target="_blank" rel="noopener">{c}</a></td></tr>' for a, b, c, u in REGISTRY)
    page('company.html', '회사 소개 — CODEBODA', f'''
{sub_head('', ('회사', 'company.html'), '회사 소개', '코드보다는 반복되는 업무를 그 회사에 맞는 시스템으로 바꾸는 소프트웨어 개발사입니다.', [('회사 소개', '#about'), ('일하는 원칙', '#principles'), ('회사 정보', '#info')])}
<section class="sec" id="about"><div class="wrap intro-in">
  <p class="intro-lead">기성 솔루션에 업무를 맞추는 대신, 지금 일하는 방식에 맞춰 필요한 만큼만 만듭니다.</p>
  <div class="intro-side"><p>제조 공장의 생산 일정, 보험 상담 문의 배정, 고깃집의 도매가 비교처럼 업종도 규모도 다른 일을 맡아 왔습니다. 공통점은 하나입니다. 사람이 매일 손으로 하던 일을, 사람이 확인만 하면 되는 일로 바꾸는 것입니다.</p></div>
</div></section>
<section class="sec sec-tint" id="principles"><div class="wrap">
  <div class="sec-head"><h2>일하는 원칙</h2></div>
  <ul class="principles">{pr}</ul>
</div></section>
<section class="sec" id="info"><div class="wrap">
  <div class="sec-head"><h2>회사 정보</h2></div>
  <table class="info"><!-- ui-craft-detect-ignore -->
    <tbody>
      <tr><th scope="row">상호</th><td colspan="2">코드보다 (CODEBODA)</td></tr>
      {row(TBD_CEO, '<tr><th scope="row">대표</th><td colspan="2">{}</td></tr>')}
      {row(TBD_FOUNDED, '<tr><th scope="row">설립</th><td colspan="2">{}</td></tr>')}
      {row(TBD_ADDR, '<tr><th scope="row">소재지</th><td colspan="2">{}</td></tr>')}
      {regrows}
    </tbody>
  </table>
  <p class="reg-note">등록 사항 오른쪽 칸은 직접 조회할 수 있는 곳입니다.</p>
</div></section>
{cta_band('')}''', '코드보다 회사 소개: 일하는 원칙과 회사 정보.', 'company')

    # 문의
    page('contact.html', '문의 — CODEBODA', f'''
{sub_head('', ('문의', 'contact.html'), '문의', '어떤 업무를 바꾸고 싶은지만 적어 주셔도 됩니다. 초기 상담은 무료이고, 평일 기준 24시간 안에 회신드립니다.')}
<section class="sec"><div class="wrap contact">
  <div class="ways">
    <a class="way" href="{KAKAO}" target="_blank" rel="noopener" data-ev="kakao_chat_contact"><span>카카오톡 채널</span><b>코드보다 상담하기</b></a>
    <a class="way" href="mailto:{EMAIL}"><span>이메일</span><b>{EMAIL}</b></a>
    <div class="way"><span>상담 비용</span><b>무료</b></div>
  </div>
  <form class="form" id="contactForm" novalidate>
    <div class="sent" id="formSuccess" role="status" aria-live="polite">
      <h2>문의가 접수되었습니다</h2>
      <p>평일 기준 24시간 안에 연락드리겠습니다.</p>
      <button type="button" class="btn btn-line" id="fagain">추가 문의하기</button>
    </div>
    <div class="fg"><label for="fname">이름 또는 회사명<span class="req" aria-hidden="true">*</span></label><input type="text" id="fname" autocomplete="name" required></div>
    <div class="fg"><label for="fcontact">연락처<span class="req" aria-hidden="true">*</span></label><input type="text" id="fcontact" placeholder="전화번호 또는 이메일" autocomplete="tel" required></div>
    <div class="fg"><label for="fmsg">어떤 업무를 시스템으로 바꾸고 싶으신가요?</label><textarea id="fmsg" placeholder="예: 매주 두 사이트에서 가격을 확인해 엑셀에 옮기고 있어요."></textarea></div>
    <p class="f-note">개인정보 수집·이용 안내 · 항목: 이름, 연락처 · 목적: 문의 회신 · 보관: 상담 종료 후 1년. 동의하지 않으시면 카카오톡 채널이나 이메일로 문의하실 수 있습니다.</p>
    <p class="f-err" id="ferr" role="alert"></p>
    <button type="submit" class="btn btn-ink" id="fsub">문의 보내기</button>
  </form>
</div></section>
<script src="https://cdn.jsdelivr.net/npm/@emailjs/browser@4/dist/email.min.js"></script>''', '코드보다 프로젝트 문의: 카카오톡, 이메일, 문의 양식.')


if __name__ == '__main__':
    build()
    print('built')
