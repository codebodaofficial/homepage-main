// 문의 양식: 제출 때만 검사, 오류는 각 칸 아래, 실제 전송(EmailJS)이 성공했을 때만 접수 문구를 띄운다.
(function () {
  var form = document.getElementById('contactForm');
  if (!form) return;
  var st = document.getElementById('fstatus'), btn = document.getElementById('fsub');
  var ev = function (n) { if (window.gtag) gtag('event', n); };
  function check(id) {
    var el = document.getElementById(id), err = document.getElementById(id + '-err'), bad = !el.value.trim();
    el.setAttribute('aria-invalid', bad ? 'true' : 'false'); err.hidden = !bad; return bad ? el : null;
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var ag = document.getElementById('fagree'), agErr = document.getElementById('fagree-err');
    agErr.hidden = ag.checked; ag.setAttribute('aria-invalid', ag.checked ? 'false' : 'true');
    var bad = [check('fname'), check('fcontact'), ag.checked ? null : ag].filter(Boolean);
    st.className = 'form__status';
    if (bad.length) { st.textContent = '빠진 항목 ' + bad.length + '개를 채워 주세요.'; st.classList.add('is-err'); bad[0].focus(); return; }
    st.textContent = '보내는 중입니다.'; btn.disabled = true; ev('form_submit');
    var v = function (id) { return document.getElementById(id).value.trim(); };
    emailjs.init('k70ETTZ5JBo0ObAxN');
    emailjs.send('service_hu5r1iw', 'template_91nvw1f', { name: v('fname'), contact: v('fcontact'), message: v('fmsg') || '(내용 없음)' })
      .then(function () {
        st.textContent = '문의가 접수되었습니다. 평일 기준 24시간 안에 답장드립니다.'; st.classList.add('is-ok');
        form.reset(); btn.disabled = false; ev('form_success');
      }, function () {
        st.textContent = '보내지 못했습니다. 적으신 내용은 그대로 있으니 다시 보내 주시거나 카카오톡·이메일로 문의해 주세요.'; st.classList.add('is-err');
        btn.disabled = false;
      });
  });
})();
