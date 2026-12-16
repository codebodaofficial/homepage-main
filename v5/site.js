// 사례 필터 (work/)
var chips = document.querySelectorAll('.chipf');
chips.forEach(function (b) {
  b.addEventListener('click', function () {
    chips.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
    var f = b.dataset.f;
    document.querySelectorAll('#cgrid .ccard').forEach(function (c) {
      c.hidden = f !== 'all' && !c.getAttribute('href').endsWith(f + '.html');
    });
    gtag('event', 'case_filter', { case: f });
  });
});

// GA: data-ev 링크
document.querySelectorAll('[data-ev]').forEach(function (a) {
  a.addEventListener('click', function () { gtag('event', a.dataset.ev); });
});

// 문의 양식 (contact.html)
var form = document.getElementById('contactForm');
if (form) {
  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var n = document.getElementById('fname'), c = document.getElementById('fcontact'), m = document.getElementById('fmsg');
    var err = document.getElementById('ferr'), btn = document.getElementById('fsub');
    n.setAttribute('aria-invalid', !n.value.trim()); c.setAttribute('aria-invalid', !c.value.trim());
    if (!n.value.trim() || !c.value.trim()) { err.textContent = '이름과 연락처를 적어주세요.'; (n.value.trim() ? c : n).focus(); return; }
    err.textContent = ''; btn.textContent = '보내는 중…'; btn.disabled = true;
    gtag('event', 'form_submit');
    emailjs.init('k70ETTZ5JBo0ObAxN');
    emailjs.send('service_hu5r1iw', 'template_91nvw1f', { name: n.value.trim(), contact: c.value.trim(), message: m.value.trim() || '(내용 없음)' }).then(function () {
      document.getElementById('formSuccess').classList.add('show');
      gtag('event', 'form_success');
      btn.textContent = '문의 보내기'; btn.disabled = false;
    }, function () {
      err.textContent = '전송에 실패했습니다. 카카오톡이나 이메일로 문의해 주세요.';
      btn.textContent = '문의 보내기'; btn.disabled = false;
    });
  });
  document.getElementById('fagain').addEventListener('click', function () {
    document.getElementById('formSuccess').classList.remove('show');
    form.reset();
  });
}
