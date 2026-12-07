# API 명세 (초안)

[`openapi.yaml`](openapi.yaml) — 세터핏 앱이 쓰는 API 37개를 한 파일에 모았어요. [Swagger Editor](https://editor.swagger.io)에 붙여 넣으면 문서로 볼 수 있어요.

| `x-status` | 개수 | 뜻 |
| --- | --- | --- |
| `backend` | 10 | 백엔드가 이미 정한 API. Confluence [회원 가입 API 목록](https://setterfit.atlassian.net/wiki/spaces/~712020cdf0b6aed6ee4f13a745119835560926/pages/3506289/API)과 mobile-server `docs/카드등록/카드등록API.txt`를 그대로 옮겼어요 |
| `proposal` | 27 | 화면에는 필요한데 아직 정의가 없는 API. 백엔드 규칙에 맞춰 프론트가 제안해요 |

## 공통 규칙 (백엔드 규칙)

- 서버: `https://dev-api.setterfit.com` · `https://api.setterfit.com` (FastAPI + MySQL)
- 경로 `/api/...`, JSON 필드 snake_case
- 응답은 HTTP 200 + `{ resp_code, reason, data }`. `"00"` 성공, `"99"` 알 수 없는 오류, 나머지 코드는 API마다 달라요. 화면 문구는 앱이 `resp_code`로 정해요
- 가입 중 인증은 `X-Auth-Token` 헤더
- 사진은 presigned URL로 S3에 직접 올려요 (서버를 거치지 않음)
- 기기에만 저장: 최근 확인한 매장(최대 5), 최근 검색어(최대 15), 권한 안내 노출 여부

## 화면 ↔ API

| 화면 | 백엔드 정의 | 프론트 제안 |
| --- | --- | --- |
| 01-1 휴대폰 인증 | `POST·GET·PUT /api/user/join/auth` | |
| 01-1 약관 동의 | `PUT /api/user/join/term_agreement` | `GET /api/term` (제목·전문 링크) |
| 01-2 닉네임·생년월일 | `PUT /api/user/join/nickname/dup` · `PUT /api/user/join/info` | `GET /api/user/join/nickname/random` |
| 비밀번호 설정 | | `PUT /api/user/join/password` |
| 01-1-11 재로그인 | | `POST /api/user/login` |
| 02-1 카드 등록 | `GET /api/cardbin/{cardbin}` · `GET /api/issuer` · `GET /api/issuer/{issuer_code}/cardbin` · `PUT /api/user/{cardbin}` | 신규 카드빈 등록 때 보낼 본문 |
| 04 홈 | | `GET /api/home` · `GET /api/user/card` · `PATCH /api/user/card/{card_seq}` |
| 05 카드 혜택 | | `GET /api/user/card/{card_seq}/benefit` |
| 06 혜택 매장·검색 | | `GET /api/store/category` · `GET /api/store` · `GET /api/search/popular·suggestion·store` |
| 07-1·07-2 마이페이지 | | `GET /api/user/me` · `PUT /api/user/me/nickname` |
| 07-3 카드 관리 | | `GET /api/user/card` · `PUT /api/user/card/order` · `PATCH·DELETE /api/user/card/{card_seq}` |
| 07-4 알림 설정 | | `GET·PUT /api/user/notification` · `PUT /api/user/me/term_agreement` · `PUT /api/user/app_token` |
| 07-6 탈퇴 | | `DELETE /api/user/me` |
| 07-7 고객센터 | | `GET /api/support/faq` · `POST /api/upload/presigned` · `GET·POST /api/support/inquiry` · `GET /api/support/inquiry/{inquiry_seq}` |

## 백엔드와 정할 것

1. **가입 이후 로그인 인증** — 가입 중에는 `X-Auth-Token`인데, 가입 뒤 API를 부를 토큰과 재로그인 방식이 아직 없어요.
2. **비밀번호** — 유즈케이스 마지막에 비밀번호 설정이 있는데 API와 화면 설계에는 없어요. 형식(자리수, 숫자만인지)과 쓰는 곳(재로그인?)을 정해야 해요.
3. **카드빈 자리수** — 유즈케이스는 8자리, DB `m_card.bin_no`는 `CHAR(6)`이에요.
4. **신규 카드빈 등록 본문** — `PUT /api/user/{cardbin}`은 입력이 카드빈뿐이에요. 사용자가 고른 금융사·신용/체크·카드명을 같이 보내야 해요.
5. **응답 HTTP 상태** — 오류도 HTTP 200 + `resp_code`로 주는지, 401 같은 상태도 쓰는지 (앱의 토큰 만료 처리에 필요해요).
6. **사소한 확인** — 약관 예시의 `OP02`는 `OT02` 오타인지, `/api/user/join/info` 설명의 '입력: 휴대폰 번호'는 본문에 없어도 되는지.
7. **혜택·매장 데이터** — 카드 혜택 상세(`CardBenefitDetail`)와 매장 검색 응답이 수집 데이터 구조(card-collector)와 맞는지.
