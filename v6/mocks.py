# 납품한 다섯 시스템의 대표 화면을 같은 양식(글꼴·색·해상도)으로 다시 그린 HTML. 데이터는 전부 예시값.
# 실제 캡처는 사례 상세의 '실제 납품 화면'에 그대로 둔다(증빙).


def _top(app, tabs, on=0, me='관리자'):
    t = ''.join(f'<i{" class=on" if i == on else ""}>{x}</i>' for i, x in enumerate(tabs))
    return f'<div class="ui__top"><b>{app}</b><span class="ui__tabs">{t}</span><span class="ui__me">{me}</span></div>'


def _pill(text, kind=''):
    return f'<span class="ui-pill{" ui-pill--" + kind if kind else ""}">{text}</span>'


def erp():
    ev = {3: ('소형', '20kg', 'done'), 4: ('대형', '50kg', 'done'), 8: ('중형', '30kg', 'done'), 10: ('소형', '10kg', 'done'),
          15: ('대형', '45kg', 'now'), 16: ('중형', '30kg', 'now'), 17: ('소형', '15kg', ''), 22: ('대형', '50kg', ''),
          23: ('중형', '25kg', ''), 29: ('소형', '20kg', '')}
    cells = ''
    for d in range(1, 36):
        day = d - 2 if 1 <= d - 2 <= 31 else ''   # 2026-12-01 = 화요일
        chip = ''
        if day in ev:
            m, kg, st = ev[day]
            chip = f'<span class="ui-ev ui-ev--{st or "wait"}">{m} {kg}</span>'
        cells += f'<div class="ui-cal__d{" is-today" if day == 16 else ""}"><em>{day}</em>{chip}</div>'
    head = ''.join(f'<div class="ui-cal__h">{x}</div>' for x in '일월화수목금토')
    return f'''<div class="ui" aria-hidden="true">{_top("생산 예약", ["캘린더", "예약 목록", "추출기"])}
  <div class="ui__body">
    <div class="ui__row"><b class="ui__h">2026년 12월</b><span class="ui__legend">{_pill("대기")}{_pill("생산 중", "now")}{_pill("완료", "ok")}</span></div>
    <div class="ui-cal">{head}{cells}</div>
  </div></div>'''


def ins():
    kpi = ''.join(f'<div class="ui-kpi"><span>{a}</span><b>{b}</b></div>' for a, b in [('오늘 접수', '23'), ('미배정', '2'), ('상담 중', '11'), ('완료', '9')])
    rows = [('09:12', '카카오톡', '실손', '김○○', ('상담 중', 'now')), ('09:40', '홈페이지', '자동차', '이○○', ('배정 완료', 'ok')),
            ('10:05', '전화', '종신', '박○○', ('상담 중', 'now')), ('10:31', '카카오톡', '연금', '최○○', ('배정 완료', 'ok')),
            ('11:02', '홈페이지', '실손', '정○○', ('미배정', '')), ('11:18', '카카오톡', '자동차', '김○○', ('완료', 'ok'))]
    tr = ''.join(f'<tr><td>{t}</td><td>{c}</td><td>{_pill(k, "tag")}</td><td>{p}</td><td>{_pill(*s)}</td></tr>' for t, c, k, p, s in rows)
    return f'''<div class="ui" aria-hidden="true">{_top("문의 통합 조회", ["오늘", "전체 문의", "설계사"])}
  <div class="ui__body">
    <div class="ui-kpis">{kpi}</div>
    <table class="ui-t"><thead><tr><th>접수</th><th>채널</th><th>유형</th><th>담당</th><th>상태</th></tr></thead><tbody>{tr}</tbody></table>
  </div></div>'''


def meat():
    # 납품 양식: 부위별 기준 통과 상품만 kg당 단가순, 선호 조건까지 맞으면 ★ (값은 예시)
    rows = [('등심', '도매처 B', '1+ · 마블링 7', 49800, False), ('등심', '도매처 A', '1++ · 마블링 8', 52400, True),
            ('채끝', '도매처 B', '1++ · 마블링 8', 57300, True), ('안심', '도매처 A', '1+ · 마블링 6', 71500, False),
            ('갈비', '도매처 A', '1+ · 마블링 7', 39800, True), ('우둔', '도매처 B', '1 · 마블링 5', 24100, False)]
    tr = ''.join(f'<tr><td>{p}</td><td>{s}</td><td>{g}</td><td class="num">{w:,}</td><td>{"★" if star else ""}</td></tr>'
                 for p, s, g, w, star in rows)
    return f'''<div class="ui" aria-hidden="true">{_top("매입비교_1216.xlsx", ["비교표", "기준"], me="엑셀")}
  <div class="ui__body">
    <div class="ui__row"><b class="ui__h">5개 부위 · 기준 통과 상품</b><span class="ui__muted">kg당 단가순</span></div>
    <table class="ui-t"><thead><tr><th>부위</th><th>도매처</th><th>등급·마블링</th><th class="num">원/kg</th><th>선호</th></tr></thead><tbody>{tr}</tbody></table>
  </div></div>'''


def resale():
    kpi = ''.join(f'<div class="ui-kpi"><span>{a}</span><b>{b}</b></div>' for a, b in [('전체 매물', '1,322'), ('판매 중', '1,180'), ('판매 완료', '131'), ('확인 필요', '11')])
    rows = [('4011', '무선 기계식 키보드', '42,000', ('판매 중', 'ok')), ('4012', '캠핑 체어 2개 세트', '30,000', ('판매 완료', '')),
            ('4013', '전동 드릴 18V', '51,000', ('판매 중', 'ok')), ('4014', '원목 사이드 테이블', '18,000', ('확인 필요', 'now')),
            ('4015', '블루투스 스피커', '27,000', ('판매 중', 'ok')), ('4016', '스탠드 조명 3단', '15,000', ('판매 완료', ''))]
    tr = ''.join(f'<tr><td>{n}</td><td>{t}</td><td class="num">{p}</td><td>{_pill(*s)}</td></tr>' for n, t, p, s in rows)
    return f'''<div class="ui" aria-hidden="true">{_top("매물 상태 점검", ["시트", "실행 기록"])}
  <div class="ui__body">
    <div class="ui-kpis">{kpi}</div>
    <table class="ui-t"><thead><tr><th>번호</th><th>상품명</th><th class="num">등록가</th><th>상태</th></tr></thead><tbody>{tr}</tbody></table>
  </div></div>'''


def ad():
    steps = ''.join(f'<li class="{c}"><span>{i}</span>{t}</li>' for i, (t, c) in enumerate([('브리핑', 'done'), ('스크립트', 'done'), ('이미지', 'now'), ('영상·자막', '')], 1))
    cuts = ''.join(f'<div class="ui-cut"><div class="ui-cut__img ui-cut__img--{i}"></div><b>컷 {i}</b><span>{t}</span>{_pill(s[0], s[1])}</div>'
                   for i, (t, s) in enumerate([('제품 소개', ('확인 완료', 'ok')), ('사용 장면', ('확인 완료', 'ok')), ('구매 안내', ('확인 대기', 'now'))], 1))
    return f'''<div class="ui" aria-hidden="true">{_top("광고 소재 제작", ["프로젝트", "결과물"])}
  <div class="ui__body">
    <ol class="ui-steps">{steps}</ol>
    <div class="ui__row"><b class="ui__h">이미지 단계 · 컷 3개</b><span class="ui__legend">{_pill("9:16", "tag")}{_pill("1:1", "tag")}{_pill("16:9", "tag")}</span></div>
    <div class="ui-cuts">{cuts}</div>
  </div></div>'''


MOCK = {'erp': erp, 'ins': ins, 'meat': meat, 'resale': resale, 'ad': ad}
