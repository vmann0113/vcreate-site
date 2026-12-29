// catalog.json(설치 앱과 같은 목록)에서 버전·설치 앱 주소·홍보를 채운다. 바깥 요청 없음(같은 사이트 파일만 읽음).
(function () {
  var root = document.body.getAttribute('data-root') || '';
  function mb(n) { return n ? Math.round(n / 1048576) + 'MB' : ''; }
  fetch(root + 'catalog.json', { cache: 'no-cache' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
    if (!d || d.format !== 1) return;
    if (d.hub && d.hub.file && /^https:\/\//.test(d.hub.file)) {
      document.querySelectorAll('.js-hub-link').forEach(function (a) { a.href = d.hub.file; });
      document.querySelectorAll('.js-hub-ver').forEach(function (s) { s.textContent = d.hub.version ? '· ' + d.hub.version : ''; });
      document.querySelectorAll('.js-hub-size').forEach(function (s) { s.textContent = mb(d.hub.size); });
      document.querySelectorAll('.js-hub-sha').forEach(function (s) { s.textContent = d.hub.sha256 || ''; });
    }
    (d.products || []).forEach(function (p) {
      document.querySelectorAll('.ver[data-key="' + p.key + '"]').forEach(function (el) { if (p.version) el.textContent = '공개 버전 ' + p.version; });
    });
    var host = document.getElementById('promos');
    if (!host) return;
    var promos = (d.promos || []).filter(function (p) { return p.title && (p.section === 'soon' || p.section === 'company'); });
    if (!promos.length) return;
    host.textContent = '';
    promos.forEach(function (p) {
      var art = document.createElement('article'); art.className = 'promo panel';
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
