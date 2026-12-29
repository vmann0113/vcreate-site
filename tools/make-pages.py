# 사이트의 HTML 페이지를 만든다 (위 막대·바닥을 한곳에서 고치려고).
# 사용: python tools/make-pages.py   → index.html, pdf/, viewer/, photo-studio/, download/, company/ 의 index.html
# 소개하는 제품은 공개 가능한 것만: PDF · VIEWER · PHOTO STUDIO · 설치 앱(HUB). ILLUST·PHOTO(유료)는 넣지 않는다.
# 가격은 쓰지 않는다(요금은 개발이 끝난 뒤 정함).
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

# 선 그림(직접 그린 단순한 선, 24칸 기준)
ICONS = {
  'eye': '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
  'stamp': '<path d="M9 3h6v5l-1 3h4a2 2 0 0 1 2 2v3H4v-3a2 2 0 0 1 2-2h4L9 8z"/><path d="M5 20h14"/>',
  'pages': '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
  'pen': '<path d="M4 20l1-4L16 5l3 3L8 19z"/><path d="M14 7l3 3"/>',
  'form': '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h4"/>',
  'image': '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 17l-5-5-9 8"/>',
  'lock': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
  'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
  'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
  'arrows': '<path d="M15 6l6 6-6 6M9 6l-6 6 6 6"/>',
  'zoom': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4M11 8v6M8 11h6"/>',
  'rotate': '<path d="M20 12a8 8 0 1 1-2.3-5.7"/><path d="M20 4v5h-5"/>',
  'play': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M10 9l5 3-5 3z"/>',
  'trash': '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
  'camera': '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
  'frame': '<rect x="7" y="2" width="10" height="20" rx="1.5"/><path d="M9 5h6v4H9zM9 11h6v4H9z"/>',
  'filter': '<circle cx="9" cy="10" r="5"/><circle cx="15" cy="10" r="5"/><circle cx="12" cy="15" r="5"/>',
  'qr': '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM18 18h3v3M14 21h1"/>',
  'print': '<path d="M7 9V3h10v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>',
  'chart': '<path d="M4 20V4M4 20h16"/><path d="M8 16v-4M12 16V8M16 16v-6"/>',
  'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
  'gift': '<rect x="3" y="9" width="18" height="12" rx="1.5"/><path d="M12 9v12M3 13h18M12 9c-2-4-6-4-6-1s6 1 6 1zm0 0c2-4 6-4 6-1s-6 1-6 1z"/>',
  'download': '<path d="M12 3v12M7 10l5 5 5-5"/><path d="M4 19h16"/>',
  'refresh': '<path d="M20 12a8 8 0 0 1-14 5.3M4 12A8 8 0 0 1 18 6.7"/><path d="M18 3v4h-4M6 21v-4h4"/>',
  'check': '<path d="M5 12l5 5 9-10"/>',
  'right': '<path d="M9 6l6 6-6 6"/>',
  'building': '<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2"/>',
  'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
  'phone': '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
}
def ic(name, cls='ic'):
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, ICONS[name])

NAV = [('pdf/', 'PDF'), ('viewer/', 'VIEWER'), ('photo-studio/', 'PHOTO STUDIO'), ('download/', '내려받기'), ('company/', '회사 소개')]

def page(path, title, desc, body):
    depth = path.count('/')
    r = '../' * depth
    nav = ''.join('<a href="%s%s"%s>%s</a>' % (r, href, ' aria-current="page"' if path == href + 'index.html' else '', label) for href, label in NAV)
    html = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{r}assets/img/favicon.png">
<link rel="stylesheet" href="{r}assets/site.css">
</head>
<body data-root="{r}">
<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="{r}index.html"><img src="{r}assets/img/logo.png" alt="" width="30" height="23"><span>VCREATE</span></a>
    <nav class="nav" aria-label="주 메뉴">{nav}</nav>
    <a class="btn btn-dark btn-sm" href="{r}download/index.html">{ic('download', 'ic ic-sm')}내려받기</a>
  </div>
</header>
<main>
{body.replace('{r}', r)}
</main>
<footer class="foot">
  <div class="wrap foot-in">
    <div>
      <a class="brand" href="{r}index.html"><img src="{r}assets/img/logo.png" alt="" width="28" height="21"><span>VCREATE</span></a>
      <p>(주)브이커뮤니케이션 · 대표 김정태 · 사업자등록번호 744-87-02865<br>통신판매업 신고 제2026-부산해운대-1620호<br>부산광역시 해운대구 좌동순환로 308, 12층 (좌동, 송강빌딩) · 051-711-3722</p>
      <p class="copy">© 2026 V Communication Co., Ltd. · 이 사이트는 방문 기록·광고 추적 도구를 쓰지 않아요.<br>글꼴 Pretendard (<a href="{r}assets/fonts/Pretendard-LICENSE.txt">SIL OFL 1.1</a>)</p>
    </div>
    <div><h4>제품</h4><ul><li><a href="{r}pdf/index.html">VCREATE PDF</a></li><li><a href="{r}viewer/index.html">VCREATE VIEWER</a></li><li><a href="{r}photo-studio/index.html">VCREATE PHOTO STUDIO</a></li><li><a href="{r}download/index.html">설치 앱 · 내려받기</a></li></ul></div>
    <div><h4>회사</h4><ul><li><a href="{r}company/index.html">회사 소개</a></li><li><a href="https://v-comm.kr">소프트웨어 · v-comm.kr</a></li><li><a href="https://v-comm.co.kr">행사 사업 · v-comm.co.kr</a></li><li><a href="mailto:app@v-comm.co.kr">app@v-comm.co.kr</a></li></ul></div>
  </div>
</footer>
<script src="{r}assets/site.js"></script>
</body>
</html>
'''
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write(html)
    print('저장:', path)

def feats(items, accent):
    return '<div class="feats" style="--accent:%s">%s</div>' % (accent, ''.join(
        '<div class="feat panel">%s<h3>%s</h3><p>%s</p></div>' % (ic(i), h, t) for i, h, t in items))

# ───────── 첫 화면
page('index.html', 'VCREATE — 문서·사진 프로그램 시리즈 | (주)브이커뮤니케이션',
  'VCREATE PDF, VIEWER, PHOTO STUDIO. 설치 앱 하나로 골라서 설치하고 업데이트하세요. (주)브이커뮤니케이션',
f'''<section class="hero">
  <div class="wrap">
    <img class="logo" src="{{r}}assets/img/logo.png" alt="" width="72" height="54">
    <p class="eyebrow">VCREATE SERIES</p>
    <h1>매일 쓰는 프로그램을<br>한국 회사가 직접 만듭니다</h1>
    <p class="lead">PDF 정리, 사진 보기, 행사 포토부스까지.<br>설치 앱 하나로 필요한 것만 골라 설치하고, 새 버전도 거기서 받아요.</p>
    <div class="cta">
      <a class="btn btn-dark" href="{{r}}download/index.html">{ic('download','ic ic-sm')}설치 앱 받기</a>
      <a class="btn btn-line" href="#products">제품 둘러보기</a>
    </div>
    <p class="fine">Windows 10 · 11</p>
  </div>
</section>

<section class="sec" id="products">
  <div class="wrap">
    <h2 class="sec-title">제품</h2>
    <p class="sec-sub">하나씩 골라 설치할 수 있어요.</p>
    <div class="cards">
      <a class="card panel" href="{{r}}pdf/index.html">
        <div class="card-shot"><img src="{{r}}assets/img/pdf-view.jpg" alt="VCREATE PDF 화면 — 왼쪽 도구 줄과 두 쪽 보기" loading="lazy"></div>
        <div class="card-body">
          <div class="card-head"><img src="{{r}}assets/img/icon-pdf.png" alt="" width="44" height="44"><div><h3>VCREATE PDF</h3><span class="tag free">무료</span></div></div>
          <p>PDF 보기, 도장·서명, 페이지 정리, 메모와 서식 채우기</p>
          <span class="more" style="color:var(--pdf)">자세히 {ic('right','ic ic-sm')}</span>
        </div>
      </a>
      <a class="card panel" href="{{r}}viewer/index.html">
        <div class="card-shot"><img src="{{r}}assets/img/screen-viewer.jpg" alt="VCREATE VIEWER 시작 화면" loading="lazy"></div>
        <div class="card-body">
          <div class="card-head"><img src="{{r}}assets/img/icon-viewer.png" alt="" width="44" height="44"><div><h3>VCREATE VIEWER</h3><span class="ver" data-key="viewer"></span></div></div>
          <p>폴더 안 사진을 빠르게 넘겨 보는 사진 보기 프로그램</p>
          <span class="more" style="color:var(--viewer)">자세히 {ic('right','ic ic-sm')}</span>
        </div>
      </a>
      <a class="card panel" href="{{r}}photo-studio/index.html">
        <div class="card-shot"><img src="{{r}}assets/img/studio-guest.jpg" alt="VCREATE PHOTO STUDIO 손님 첫 화면" loading="lazy"></div>
        <div class="card-body">
          <div class="card-head"><img src="{{r}}assets/img/icon-studio.png" alt="" width="44" height="44"><div><h3>VCREATE PHOTO STUDIO</h3><span class="tag sub">구독</span> <span class="ver" data-key="studio"></span></div></div>
          <p>행사 포토부스 촬영·사진 틀·인쇄·QR 받기</p>
          <span class="more" style="color:var(--studio)">자세히 {ic('right','ic ic-sm')}</span>
        </div>
      </a>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="band panel">
      <div>
        <h2 class="sec-title">설치 앱 하나면 돼요</h2>
        <p class="sec-sub" style="margin-bottom:22px">VCREATE 설치 앱에서 제품을 고르고, 설치하고, 업데이트해요.</p>
        <a class="btn btn-dark" href="{{r}}download/index.html">{ic('download','ic ic-sm')}설치 앱 받기 <span class="js-hub-ver"></span></a>
      </div>
      <ol class="steps">
        <li><b>설치 앱을 받아 실행</b><span>설치 과정 없이 바로 켜져요.</span></li>
        <li><b>필요한 제품을 골라 [선택한 앱 설치]</b><span>여러 개를 골라도 Windows 확인 창은 한 번만 떠요.</span></li>
        <li><b>새 버전이 나오면 [업데이트]</b><span>받은 파일은 크기와 지문을 확인한 뒤에만 설치해요.</span></li>
      </ol>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <h2 class="sec-title">브이커뮤니케이션의 다른 프로그램</h2>
    <p class="sec-sub">행사 현장에서 쓰는 도구도 만들고 있어요.</p>
    <div class="promos" id="promos">
      <article class="promo panel"><img src="{{r}}assets/img/promo-3d-venue.jpg" alt="" loading="lazy"><div><span class="badge soon">출시 예정</span><h3>3D 행사장 시안 프로그램(가칭)</h3><p>PDF 평면도에서 행사장 조감도·조명 연출 실사 시안까지</p></div></article>
      <article class="promo panel"><img src="{{r}}assets/img/promo-easystamp.jpg" alt="" loading="lazy"><div><span class="badge">준비 중</span><h3>이지스탬프 체크인</h3><p>행사 현장 등록·출입 확인 데스크</p></div></article>
    </div>
  </div>
</section>''')

# ───────── PDF
page('pdf/index.html', 'VCREATE PDF — 무료 PDF 프로그램 | VCREATE',
  'PDF 보기, 도장·서명, 페이지 합치기·나누기, 메모와 서식 채우기. 로그인·워터마크 없는 무료 PDF 프로그램.',
f'''<section class="wrap p-hero">
  <div>
    <div class="name"><img src="{{r}}assets/img/icon-pdf.png" alt="" width="64" height="64"><div><small>VCREATE</small><strong>PDF</strong></div></div>
    <h1>도장 찍고, 합치고,<br>바로 보내세요</h1>
    <p class="lead">PDF 보기부터 도장·서명, 페이지 정리, 신청서 채우기까지. 로그인도, 워터마크도 없는 무료 PDF 프로그램이에요.</p>
    <div class="cta" style="justify-content:flex-start">
      <a class="btn btn-dark" href="{{r}}download/index.html">{ic('download','ic ic-sm')}내려받기</a>
      <span class="tag free" style="align-self:center">무료</span> <span class="ver" data-key="pdf" style="align-self:center"></span>
    </div>
  </div>
  <figure class="shot panel" style="margin:0"><img src="{{r}}assets/img/pdf-view.jpg" alt="VCREATE PDF 화면 — 미리보기 목록과 두 쪽 보기" width="1280" height="820"></figure>
</section>
<section class="sec">
  <div class="wrap">
    <h2 class="sec-title">이런 일을 해요</h2>
    <p class="sec-sub">회사에서 PDF로 자주 하는 일을 한 프로그램에 모았어요.</p>
    {feats([
      ('eye', 'PDF 보기', '여러 파일을 탭으로 열고, 한글로 찾고, 확대·회전·두 쪽 보기·목차로 읽어요.'),
      ('stamp', '도장·서명', '도장 사진을 올리면 배경을 자동으로 지워요. 손 서명, 여러 쪽에 한 번에 찍기(간인)도 돼요.'),
      ('pages', '페이지 정리', 'PDF·그림 여러 개 합치기, 끌어서 순서 바꾸기, 돌리기·지우기, 몇 쪽씩 나누기.'),
      ('pen', '메모', '형광펜·펜·글상자(한글 글꼴)·지우개. 다른 PDF 프로그램에서도 보이는 표준 메모로 저장해요.'),
      ('form', '서식 채우기', 'PDF 신청서의 글자·체크·목록 칸을 바로 채워요.'),
      ('image', '이미지로 저장', 'PDF를 JPG·PNG로, 휴대폰 사진을 PDF로 바꿔요. 사진 방향도 바로잡아요.'),
      ('lock', '암호 PDF', '암호 걸린 PDF도 열고, 도장·메모를 넣은 뒤 같은 암호로 다시 저장해요.'),
      ('chat', '다른 프로그램의 메모 읽기', '다른 PDF 프로그램에서 남긴 메모·답글·처리 상태를 목록으로 보여 줘요.'),
      ('shield', '문서는 내 PC에만', '로그인·기능 잠금·워터마크가 없고, 문서를 바깥으로 보내지 않아요.'),
    ], 'var(--pdf)')}
  </div>
</section>
<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="panel"><table class="spec">
      <tr><th>운영체제</th><td>Windows 10 · 11</td></tr>
      <tr><th>값</th><td>무료</td></tr>
      <tr><th>설치</th><td>VCREATE 설치 앱에서 골라 설치 · 업데이트</td></tr>
      <tr><th>새 버전 확인</th><td>설정에서 끌 수 있어요. 끄면 인터넷에 연결하지 않아요.</td></tr>
    </table></div>
  </div>
</section>''')

# ───────── VIEWER
page('viewer/index.html', 'VCREATE VIEWER — 사진 보기 프로그램 | VCREATE',
  '폴더 안 사진을 빠르게 넘겨 보는 사진 보기 프로그램. JPG·PNG·WebP·BMP·GIF.',
f'''<section class="wrap p-hero">
  <div>
    <div class="name"><img src="{{r}}assets/img/icon-viewer.png" alt="" width="64" height="64"><div><small>VCREATE</small><strong>VIEWER</strong></div></div>
    <h1>사진을 빠르고<br>가볍게 보세요</h1>
    <p class="lead">사진 하나를 열면 같은 폴더의 사진을 키보드 화살표로 넘겨 봐요. 확대, 회전, 슬라이드 쇼까지 간단하게.</p>
    <div class="cta" style="justify-content:flex-start">
      <a class="btn btn-dark" href="{{r}}download/index.html">{ic('download','ic ic-sm')}내려받기</a>
      <span class="ver" data-key="viewer" style="align-self:center"></span>
    </div>
  </div>
  <figure class="shot panel" style="margin:0"><img src="{{r}}assets/img/screen-viewer.jpg" alt="VCREATE VIEWER 시작 화면" width="1200" height="800"></figure>
</section>
<section class="sec">
  <div class="wrap">
    <h2 class="sec-title">이런 일을 해요</h2>
    <p class="sec-sub">보기에만 집중한 작은 프로그램이에요.</p>
    {feats([
      ('arrows', '폴더 사진 넘겨 보기', '같은 폴더 사진을 이름 순(숫자 순서대로)으로 ←/→ 키로 넘겨요. 끝에서 처음으로 돌아가요.'),
      ('zoom', '확대·옮기기', '화면 맞춤, 100%, 마우스 휠 확대, 끌어서 옮기기.'),
      ('rotate', '회전', '옆으로 누운 사진을 돌려 봐요.'),
      ('play', '슬라이드 쇼·전체 화면', 'F5로 슬라이드 쇼(3초마다), F11로 전체 화면.'),
      ('trash', '복사·지우기', 'Ctrl+C로 사진 복사, 지울 때는 한 번 묻고 휴지통으로 보내요.'),
      ('shield', '인터넷 연결 없음', '열린 폴더의 사진만 읽고, 바깥으로 아무것도 보내지 않아요.'),
    ], 'var(--viewer)')}
  </div>
</section>
<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="panel"><table class="spec">
      <tr><th>운영체제</th><td>Windows 10 · 11</td></tr>
      <tr><th>여는 파일</th><td>JPG · JPEG · PNG · WebP · BMP · GIF</td></tr>
      <tr><th>설치</th><td>VCREATE 설치 앱에서 골라 설치 · 업데이트. 설치할 때 연결할 파일 형식을 고를 수 있어요.</td></tr>
    </table></div>
  </div>
</section>''')

# ───────── PHOTO STUDIO
page('photo-studio/index.html', 'VCREATE PHOTO STUDIO — 행사 포토부스 프로그램 | VCREATE',
  '행사 포토부스 촬영·사진 틀·보정·배경 바꾸기·인쇄·QR 받기. 구독으로 제공합니다.',
f'''<section class="wrap p-hero">
  <div>
    <div class="name"><img src="{{r}}assets/img/icon-studio.png" alt="" width="64" height="64"><div><small>VCREATE</small><strong>PHOTO STUDIO</strong></div></div>
    <h1>행사장 포토부스를<br>PC 한 대로 운영하세요</h1>
    <p class="lead">카메라 촬영, 사진 틀, 보정, 인쇄, 휴대폰으로 받기까지. 행사 현장을 16년 운영해 온 회사가 현장에 맞춰 만들었어요.</p>
    <div class="cta" style="justify-content:flex-start">
      <a class="btn btn-dark" href="mailto:app@v-comm.co.kr?subject=VCREATE%20PHOTO%20STUDIO%20%EA%B5%AC%EB%8F%85%20%EB%AC%B8%EC%9D%98">{ic('mail','ic ic-sm')}구독 문의</a>
      <a class="btn btn-line" href="{{r}}download/index.html">{ic('download','ic ic-sm')}내려받기</a>
      <span class="tag sub" style="align-self:center">구독</span> <span class="ver" data-key="studio" style="align-self:center"></span>
    </div>
  </div>
  <figure class="shot panel" style="margin:0"><img src="{{r}}assets/img/studio-guest.jpg" alt="손님이 보는 첫 화면" width="654" height="406"><figcaption>손님 첫 화면</figcaption></figure>
</section>
<section class="sec">
  <div class="wrap">
    <h2 class="sec-title">이런 일을 해요</h2>
    <p class="sec-sub">손님은 화면을 누르기만 하고, 운영자는 미리 정해 두기만 하면 돼요.</p>
    {feats([
      ('camera', '카메라 촬영', '캐논 DSLR 라이브뷰 촬영, 카메라가 없으면 웹캠으로도. 카메라가 빠져도 다시 연결해요.'),
      ('frame', '사진 틀 보관함', '디자이너가 만든 PNG를 올려 세로·가로·띠 사진 틀로 써요. 손님이 틀을 골라요.'),
      ('filter', '보정·배경 바꾸기', '뽀얀 피부·필름·흑백 등 보정, 배경 흐리게·없애기·그림으로 바꾸기.'),
      ('print', '인쇄', '4×6 인화지, 2인치 띠 두 줄 인쇄. 손님이 장수를 고르게 할 수도 있어요.'),
      ('qr', 'QR로 휴대폰에 받기', '완성 사진을 QR로 받아요. 촬영 영상도 QR로 줄 수 있어요(설정에서 켬).'),
      ('gift', '행사 꾸러미', '어린이·돌생일·웨딩·기업·크리스마스·연말새해·교회 7종 틀과 화면을 바로 적용.'),
      ('globe', '영어 손님 화면', '첫 화면의 English를 누르면 영어로, 손님이 끝나면 한국어로 돌아와요.'),
      ('chart', '날짜별 통계', '오늘 손님 수·인쇄 장수·QR 받기, 최근 30일, 인기 틀·필터. 엑셀(CSV) 저장.'),
      ('refresh', '무인 운영', '켜면 저절로 시작, 화면별 자동 처음으로, 화면이 멈추면 스스로 복구해요.'),
    ], 'var(--studio)')}
  </div>
</section>
<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="duo">
      <figure class="shot panel" style="margin:0"><img src="{{r}}assets/img/studio-operate.jpg" alt="운영 화면 — 왼쪽 점검표와 오른쪽 사진 틀 설정" loading="lazy" width="654" height="406"><figcaption>운영 화면 — 왼쪽 점검표를 따라 하나씩 준비해요</figcaption></figure>
      <div class="panel"><table class="spec">
        <tr><th>운영체제</th><td>Windows 10 · 11</td></tr>
        <tr><th>제공 방식</th><td>구독 (라이트 · 프로 · 프리미엄)</td></tr>
        <tr><th>설치</th><td>VCREATE 설치 앱에서 골라 설치 · 업데이트</td></tr>
        <tr><th>사용</th><td>구독하시면 라이선스 번호를 드려요. 번호를 넣으면 등급에 맞는 기능이 열려요.</td></tr>
        <tr><th>문의</th><td><a href="mailto:app@v-comm.co.kr">app@v-comm.co.kr</a><br>051-711-3722</td></tr>
      </table></div>
    </div>
  </div>
</section>''')

# ───────── 내려받기
page('download/index.html', '내려받기 — VCREATE 설치 앱 | VCREATE',
  'VCREATE 설치 앱을 받아 PDF·VIEWER·PHOTO STUDIO를 골라 설치하고 업데이트하세요.',
f'''<section class="hero" style="padding-bottom:36px">
  <div class="wrap">
    <p class="eyebrow">DOWNLOAD</p>
    <h1>설치 앱 하나로<br>골라서 설치해요</h1>
    <p class="lead">VCREATE 설치 앱을 받아 실행한 뒤, 쓰고 싶은 제품을 골라 [선택한 앱 설치]를 누르세요.</p>
  </div>
</section>
<section class="sec" style="padding-top:0">
  <div class="wrap dl">
    <div class="dl-main panel">
      <img src="{{r}}assets/img/icon-hub.png" alt="" width="88" height="88" style="border-radius:20px">
      <div class="txt">
        <h2>VCREATE 설치 앱 <span class="js-hub-ver" style="font-size:16px"></span></h2>
        <p class="note">Windows 10 · 11 · <span class="js-hub-size">약 6MB</span> · 설치 과정 없이 바로 실행</p>
      </div>
      <a class="btn btn-dark js-hub-link" href="#">{ic('download','ic ic-sm')}설치 앱 받기</a>
    </div>
    <div class="dl-item panel"><img src="{{r}}assets/img/icon-pdf.png" alt="" width="48" height="48"><div><h3>VCREATE PDF</h3><p>설치 앱에서 골라 설치 · 무료</p><span class="ver" data-key="pdf"></span></div></div>
    <div class="dl-item panel"><img src="{{r}}assets/img/icon-viewer.png" alt="" width="48" height="48"><div><h3>VCREATE VIEWER</h3><p>설치 앱에서 골라 설치</p><span class="ver" data-key="viewer"></span></div></div>
    <div class="dl-item panel" style="grid-column:1/-1"><img src="{{r}}assets/img/icon-studio.png" alt="" width="48" height="48"><div><h3>VCREATE PHOTO STUDIO</h3><p>설치 앱에서 골라 설치 · 구독 라이선스 번호가 있어야 쓸 수 있어요. 구독 문의 <a href="mailto:app@v-comm.co.kr">app@v-comm.co.kr</a> · 051-711-3722</p><span class="ver" data-key="studio"></span></div></div>
  </div>
</section>
<section class="sec" style="padding-top:0">
  <div class="wrap">
    <h2 class="sec-title">설치 순서</h2>
    <ol class="steps" style="margin-top:18px">
      <li><b>[설치 앱 받기]를 눌러 파일을 받아요</b><span>받은 VCreateHub 파일을 두 번 눌러 실행해요.</span></li>
      <li><b>Windows가 "PC 보호" 창을 띄우면 [추가 정보] → [실행]</b><span>아직 코드 서명 인증서가 없어서 나오는 창이에요.</span></li>
      <li><b>제품을 골라 [선택한 앱 설치]</b><span>여러 개를 골라도 Windows 확인 창은 한 번만 떠요. 받은 파일은 크기와 지문을 확인한 뒤에만 설치해요.</span></li>
      <li><b>새 버전이 나오면 설치 앱에서 [업데이트]</b><span>설치 앱이 알려 줘요. 지우기도 설치 앱에서 할 수 있어요.</span></li>
    </ol>
    <div class="panel note-box" style="margin-top:18px"><b>파일 지문(SHA-256)</b> — 받은 설치 앱이 맞는지 확인할 때 써요.<br><span class="mono js-hub-sha">목록을 불러오지 못했어요.</span></div>
  </div>
</section>''')

# ───────── 회사 소개
page('company/index.html', '회사 소개 — (주)브이커뮤니케이션 | VCREATE',
  'VCREATE를 만드는 (주)브이커뮤니케이션. 부산 해운대구 좌동순환로 308, 12층.',
f'''<section class="hero" style="padding-bottom:36px">
  <div class="wrap">
    <p class="eyebrow">COMPANY</p>
    <h1>VCREATE를 만드는<br>브이커뮤니케이션</h1>
    <p class="lead">행사·MICE 현장에서 16년 동안 쌓은 경험으로, 현장과 사무실에서 매일 쓰는 프로그램을 직접 기획하고 만듭니다.</p>
  </div>
</section>
<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="panel"><table class="spec">
      <tr><th>상호</th><td>(주)브이커뮤니케이션 · V Communication Co., Ltd.</td></tr>
      <tr><th>대표자</th><td>김정태</td></tr>
      <tr><th>사업자등록번호</th><td>744-87-02865</td></tr>
      <tr><th>통신판매업 신고</th><td>제2026-부산해운대-1620호</td></tr>
      <tr><th>업종</th><td>소프트웨어 개발·공급, 행사 기획·운영</td></tr>
      <tr><th>주소</th><td>부산광역시 해운대구 좌동순환로 308, 12층 (좌동, 송강빌딩)</td></tr>
      <tr><th>전화</th><td>051-711-3722</td></tr>
      <tr><th>제품 문의</th><td><a href="mailto:app@v-comm.co.kr">app@v-comm.co.kr</a></td></tr>
    </table></div>
  </div>
</section>
<section class="sec" style="padding-top:0">
  <div class="wrap">
    <h2 class="sec-title">브이커뮤니케이션의 다른 사이트</h2>
    <div class="cards" style="grid-template-columns:1fr 1fr;margin-top:18px">
      <a class="card panel" href="https://v-comm.kr"><div class="card-body"><div class="card-head">{ic('building')}<h3>소프트웨어 · v-comm.kr</h3></div><p>앱 개발 서비스와 우리가 만든 앱</p></div></a>
      <a class="card panel" href="https://v-comm.co.kr"><div class="card-body"><div class="card-head">{ic('globe')}<h3>행사 사업 · v-comm.co.kr</h3></div><p>행사·MICE 기획과 운영</p></div></a>
    </div>
  </div>
</section>''')
