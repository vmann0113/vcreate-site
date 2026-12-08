// catalog.json(설치 앱과 같은 목록)에서 버전·설치 앱 주소·홍보를 채운다. 바깥 요청 없음(같은 사이트 파일만 읽음).
(function () {
  fetch('catalog.json', { cache: 'no-cache' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
    if (!d || d.format !== 1) return;
    if (d.hub && d.hub.file && /^https:\/\//.test(d.hub.file)) {
      document.querySelectorAll('.js-hub-link').forEach(function (a) { a.href = d.hub.file; });
      document.querySelectorAll('.js-hub-ver').forEach(function (s) { s.textContent = d.hub.version ? '· ' + d.hub.version : ''; });
    }
    (d.products || []).forEach(function (p) {
      var el = document.querySelector('.ver[data-key="' + p.key + '"]');
      if (el && p.version) el.textContent = '버전 ' + p.version;
    });
    // 공개 목록에 없는 앱(유료 앱 등)은 '출시 준비 중'
    document.querySelectorAll('.ver').forEach(function (el) { if (!el.textContent) { el.textContent = '출시 준비 중'; el.classList.add('soon'); } });
    var promos = (d.promos || []).filter(function (p) { return p.title && (p.section === 'soon' || p.section === 'company'); });
    if (!promos.length) return;
    var host = document.getElementById('promos');
    host.textContent = '';
    promos.forEach(function (p) {
      var art = document.createElement('article'); art.className = 'promo';
      if (p.image) { var img = document.createElement('img'); img.src = p.image; img.alt = ''; img.loading = 'lazy'; art.appendChild(img); }
      var box = document.createElement('div');
      var badge = document.createElement('span'); badge.className = 'badge' + (p.section === 'soon' ? ' soon' : '');
      badge.textContent = p.badge || (p.section === 'soon' ? '출시 예정' : '브이커뮤니케이션');
      var h = document.createElement('h3'); h.textContent = p.title;
      var t = document.createElement('p'); t.textContent = p.text || '';
      box.appendChild(badge); box.appendChild(h); box.appendChild(t);
      if (p.link && /^https:\/\//.test(p.link)) { var a = document.createElement('a'); a.className = 'more'; a.href = p.link; a.rel = 'noopener'; a.textContent = '자세히 보기 →'; box.appendChild(a); }
      art.appendChild(box); host.appendChild(art);
    });
  }).catch(function () {});
})();
