# API 명세 (초안)

[`openapi.yaml`](openapi.yaml) — 세터핏 앱 화면 기준으로 프론트가 필요한 API를 정리한 **초안**이에요. 서버 구현은 개발팀이 정하고, 경로·필드는 협의하면서 바꿔요. [Swagger Editor](https://editor.swagger.io)에 붙여 넣으면 문서로 볼 수 있어요.

## 공통 규칙

- JSON, 필드 camelCase, 날짜·시각 ISO 8601(KST), 금액은 원 단위 정수
- 인증 `Authorization: Bearer <accessToken>` — 401이면 앱이 `/auth/refresh` 후 한 번 재시도
- 목록은 `cursor` + `limit`(기본 20), `nextCursor`가 null이면 끝
- 오류는 `{ code, message }` — 화면 문구는 앱이 `code`로 정해요
- 서버 없이 기기에만 저장: 최근 확인한 매장(최대 5), 최근 검색어(최대 15), 권한 안내 노출 여부

## 화면 ↔ API

| 화면 | API |
| --- | --- |
| 01-1 약관 동의 | `GET /terms` |
| 01-1 문자(MO) 인증 | `POST /auth/mo` → `GET /auth/mo/{requestId}` (폴링, 최대 3분) |
| 01-1-11 재로그인 | `POST /auth/login` |
| 01-2 닉네임·생년월일 | `GET /nicknames/random` · `GET /nicknames/availability` · `POST /users` |
| 02-1 카드 등록 | `GET /cards/bin/{bin}` · `GET /issuers` · `GET /card-products` · `POST /me/cards` |
| 03-2 카드 정보 다시 입력 | `POST /me/cards/{id}/reregister` |
| 04 홈 | `GET /home` · `PATCH /me/cards/{id}` (실적·한도) |
| 05 카드 혜택 | `GET /me/cards/{id}/benefits` |
| 06 혜택 매장·검색 | `GET /categories` · `GET /stores` · `GET /search/popular` · `GET /search/suggestions` · `GET /search/stores` |
| 07-1 마이페이지 | `GET /me` · `PATCH /me` (닉네임) |
| 07-3 카드 관리 | `GET /me/cards` · `PUT /me/cards/order` · `PATCH /me/cards/{id}` (실적 기준일) · `DELETE /me/cards/{id}` |
| 07-4 알림 설정 | `GET·PUT /me/notification-settings` · `PUT /me/push-tokens` |
| 07-5 로그아웃 · 07-6 탈퇴 | `POST /auth/logout` · `DELETE /me` |
| 07-7 고객센터 | `GET /faqs` · `GET·POST /inquiries` · `GET /inquiries/{id}` |

## 개발팀과 정할 것

- 토큰 방식(JWT 가정)과 만료 시간
- MO 인증 결과를 폴링으로 받을지(초안), 푸시·웹소켓으로 받을지
- 카드 혜택 상세(`CardBenefitDetail`)의 표 구조가 혜택 DB 구조와 맞는지
- 검색에서 웹 검색으로 넘어갈 때 예상 응답 시간
