# 결혼·부부 논쟁 (marriage-debate)

앱팩(AppFac) 스낵 웹앱. 돈·생활비, 시댁·처가·명절, 가사·육아·일상, 이성·친구·사생활,
결혼준비·가치관에서 부부의 의견이 반으로 갈리는 사연 105개를 읽고 A/B 찬반 투표하는 정적 사이트.

- 라이브: https://marriage-debate.pages.dev/
- 호스팅: Cloudflare Pages (앱팩 공용 계정 `c65ecfe8b05ecf42274bc883750e1a9c`, 프로젝트 `marriage-debate`)
- 애드센스: 운영자 계정 `ca-pub-1889583966867923` (스크립트 + 슬롯 2개 + `ads.txt`)
- 앱팩 포탈: https://appfac.pages.dev/ (이 작업에서는 포탈을 건드리지 않음)

## 파일

| 파일 | 설명 |
|---|---|
| `index.html` | 화면·SEO·OG·JSON-LD(WebApplication/Breadcrumb/FAQ), 사연 전체 목록(접힘) |
| `styles.css` | 모바일 우선(390px), 고대비 카드형 |
| `app.js` | 셔플 큐·중복 방지·이전/다음·투표·공유·`?q=ID` 딥링크. 저장 키 `ap_marriage_debate_v1`, `ap_marriage_debate_votes_v1` |
| `data.js` | 사연 105개 (빌드 산출물) |
| `tools/items_a.py`, `tools/items_b.py`, `tools/content.py` | 사연 원본 |
| `tools/build.py` | `data.js`와 `index.html`의 사연 목록·개수 생성 |
| `tools/validate.py` | 문항 수·갈래별 개수·중복 ID·중복 질문·금지어 검증 |
| `tools/render_check.py` | 390px 렌더·상호작용 검증(Playwright) |
| `tools/make_og.py` | `og.png` 생성 |
| `privacy/`, `terms/` | 개인정보처리방침·이용약관 (운영자 표기: 앱팩 / 사업자등록번호만) |

## 빌드·검증

```bash
cd apps/marriage-debate
python3 tools/validate.py               # 문항 검증
python3 tools/build.py                  # data.js + index.html 목록 갱신
python3 tools/make_og.py                # og.png
LD_LIBRARY_PATH=/workspace/lib/usr/lib/x86_64-linux-gnu python3 tools/render_check.py
```

## 배포 zip

`index.html`, `styles.css`, `app.js`, `data.js`, `ads.txt`, `robots.txt`, `sitemap.xml`,
`og.png`, `privacy/index.html`, `terms/index.html`만 zip에 담는다.

- 최초: 대시보드 → Workers & Pages → `pages/new/upload` → zip 업로드 → Deploy site
- 갱신: 프로젝트 → **Create deployment** → zip 업로드 → Save and deploy

## 배포 이력 · 분석

- 2026-12-14 21:25 KST 최초 배포(Cloudflare Pages `marriage-debate`, `pages.new/upload` zip) → 21:28 Web Analytics 비콘 추가 재배포
- Cloudflare Web Analytics 사이트 등록(JS Snippet), 토큰 `43c0401ac45e4599ba749fb2e5e543e6` — `index.html`의 `</body>` 앞 비콘
- 광고 슬롯이 채워지지 않으면(`data-ad-status="unfilled"`) `.ad`가 접혀 빈 공간이 남지 않는다
- 애드센스: `comsensei147@gmail.com` / `pub-1889583966867923`에 사이트 등록 → AdSense 코드 스니펫으로 소유권 확인 → 검토 요청 완료(2026-12-14 21:29 KST, `준비 중`·`리뷰가 요청됨`)
- 라이브 검증(`tools/live_check.py`): 105개 로드·105개 고유 사연 완주·투표·딥링크·정적 파일 200·가로 오버플로 0

## 원칙

- 개인정보 없음: 회원가입·결제·서버 전송 없음. 기록은 브라우저 localStorage에만.
- 실명·전화번호·개인 메일·계정 ID를 화면·소스·메타에 넣지 않는다. 운영자 표기는 앱팩 사업자 정보만.
- 사연은 온라인 커뮤니티에서 화제가 된 유형을 익명으로 재구성한 것. 실제 게시글을 그대로 옮기지 않는다.
- 양쪽 모두 그럴듯한 논리가 서는 팽팽한 딜레마만 넣는다. 한쪽이 명백한 가해자·범죄자인 사연은 뺀다.
