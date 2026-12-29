# vcreate.co.kr

VCREATE 시리즈 소개 사이트와 설치 앱(VCREATE HUB)이 읽는 목록 파일(`catalog.json`).

- 사이트: 정적 HTML, GitHub Pages로 배포. 페이지(첫 화면·pdf·viewer·photo-studio·download·company)는 `python tools/make-pages.py`로 만듦 — HTML을 직접 고치지 말고 이 파일을 고친 뒤 다시 실행.
- 소개하는 제품은 공개 가능한 것만(PDF·VIEWER·PHOTO STUDIO·설치 앱). ILLUST·PHOTO는 넣지 않음. 가격은 쓰지 않음.
- 설치 파일: 이 저장소의 GitHub Releases (`apps-<날짜>`, `hub-<버전>`).
- 새 버전 올리기: 릴리스에 파일 올림 → `python tools/make-catalog.py <설치파일 폴더> <허브 exe> <앱 태그> <허브 태그>` → 커밋·푸시.
- 홍보 문구: `tools/promos.json`을 고친 뒤 위 명령으로 다시 만듦.
- 방문 기록·광고 추적 도구를 쓰지 않음.

© 브이커뮤니케이션
