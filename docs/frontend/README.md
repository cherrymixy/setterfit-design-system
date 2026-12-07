# 세터핏 프론트엔드 결정

앱(`setterfit/mobile`) 쪽 결정을 한곳에 모았어요. 2026-12-07에 실제 레포·Confluence와 맞췄어요.

- **확정** — 개발팀이 이미 정했어요. 근거는 `setterfit/mobile`의 `docs/adr/`(ADR 0001~0012)와 `docs/implementation-status.md`예요.
- **제안** — 아직 정해지지 않아서 디자인 쪽에서 제안해요. 개발팀 컨펌이 필요해요.
- **미정** — 개발팀 결정 대기 목록(DECISION-00x)에 있어요.

![세터핏 프론트엔드 스택](../architecture/setterfit-frontend-stack.png)

## 1. 기반

| 항목 | 결정 | 상태 |
| --- | --- | --- |
| 프레임워크 | Flutter 3.44.6 (FVM으로 고정) · Dart ^3.12.2 | 확정 |
| 화면 크기 | flutter_screenutil, 디자인 기준 크기로 반응형 (ADR 0001) | 확정 |
| 플랫폼 UI | 공통 브랜드 UI + 필요한 곳만 Material/Cupertino (ADR 0009) | 확정 |
| 최소 지원 OS | iOS 15+ · Android 8.0 (API 26)+ | 제안 |
| 화면 방향·테마 | 세로 고정 · 라이트 모드만 | 제안 (ADR에서 dark theme는 범위 밖) |
| 문구 | 한국어만, `.arb`(gen_l10n)에 모아 둠 | 제안 |

## 2. 구조

| 항목 | 결정 | 상태 |
| --- | --- | --- |
| 폴더 | `app / core / features` 기능별 Clean Architecture (ADR 0003) | 확정 |
| 상태관리·DI | Riverpod 3.3.2 + riverpod_generator, 별도 DI 없음 (ADR 0002·0006) | 확정 |
| 라우팅 | go_router 17 + 로그인·온보딩 guard + 경로 오류 화면 (ADR 0004) | 확정 |
| 오류 처리 | Exception → Failure → Result → AsyncValue (ADR 0007) | 확정 |
| 로딩·빈 상태·오류 화면 | core 공통 위젯 (CORE-UI-001) | 확정 |
| import 경계 | architecture 테스트로 자동 검사 (ADR 0011) | 확정 |

## 3. 데이터·API

| 항목 | 결정 | 상태 |
| --- | --- | --- |
| 서버 | FastAPI + MySQL, AWS. `dev-api.setterfit.com` · `api.setterfit.com` | 확정 (백엔드) |
| API 명세 | 회원가입·카드 등록은 백엔드 정의, 나머지는 [`docs/api/openapi.yaml`](../api/openapi.yaml)로 제안 | 일부 확정 |
| 네트워크 | dio + retrofit + json_serializable, 오류는 공통 변환 (ADR 0005) | 확정 |
| 생성 코드 | `.g.dart`를 커밋하고 CI에서 재생성 diff 검사 (ADR 0012) | 확정 |
| 모델 불변 객체 | freezed | 제안 |
| 토큰 저장 | flutter_secure_storage | 미정 (DECISION-002) |
| 기기 저장 | shared_preferences: 최근 확인한 매장(최대 5), 최근 검색어(최대 15), 권한 안내 노출 여부 | 제안 |
| 문자 인증 | url_launcher로 문자 앱 열기(서버가 준 `sms_msg` 자동 입력) + 인증 상태 폴링 | 제안 (API는 확정) |
| 사진 첨부 | image_picker → presigned URL로 S3에 직접 업로드 (JPEG·PNG·HEIC, 최대 3장) | 제안 (업로드 방식은 확정) |

## 4. UI

| 항목 | 결정 | 상태 |
| --- | --- | --- |
| 브랜드 색·테마 | `#3C5CFF` 토큰 + Material/Cupertino 공통 테마 (DESIGN-001) | 확정 |
| 디자인 토큰 | PR #3(`feature/#2-design-system`)에서 색상·타이포·radius·Pretendard 작업 중 | 진행 중 |
| 토큰 원본 | 이 저장소 `generated/flutter/sf_tokens.dart`(Figma에서 자동 생성)를 앱이 그대로 쓰기 | 제안 — PR #3과 맞춰야 해요 |
| Sf 위젯 | 디자인시스템 59개 컴포넌트를 Flutter 위젯으로 | 제안 |
| 카탈로그 | Widgetbook (위젯을 상태별로 보고 리뷰) | 제안 |
| 이미지 | flutter_svg(로고·일러스트), cached_network_image(`media.setterfit.com`의 카드 이미지·카드사 로고) | 제안 |
| 스플래시 | 공식 로고 + `#3C5CFF` + 700ms 모션 (STARTUP-001) | 확정 |
| 앱 아이콘 | 배경·safe area 시안 필요 | 미정 (DECISION-006, 디자인 작업) |

## 5. 알림·측정

| 항목 | 결정 | 상태 |
| --- | --- | --- |
| 푸시 | 가입 때 FCM(안드로이드)·APN(아이폰) 토큰을 서버에 보냄 → firebase_messaging + flutter_local_notifications | 토큰 수집은 확정, 패키지는 제안 |
| 오류 수집 | AppLogger → ErrorReporter 구조만 있음. Crashlytics 제안 | 미정 (DECISION-003) |
| 사용자 분석 | Firebase Analytics 제안, 이벤트 목록은 마케터와 | 미정 (DECISION-004) |

## 6. 환경·배포

| 항목 | 결정 | 상태 |
| --- | --- | --- |
| 환경 | flavor `local` / `dev` / `staging` / `prod`, 미지정이면 local (CONFIG-001~004) | 확정 |
| 버전 | `1.0.0+빌드번호` | 확정 |
| CI | 검사 항목은 정해짐: format · analyze · test · build_runner 재생성 diff. 아직 workflow 없음 (CI-001) | 제안: GitHub Actions로 PR마다 |
| CD | 아직 없음. 랜딩만 GitHub Actions로 자동 배포 중 | 제안: fastlane → TestFlight · Play 내부 테스트, 팀 QA는 Firebase App Distribution |
| 서명·배포 점검 | RELEASE-001, RELEASE-QA-001 | 예정 |

## 7. 품질

| 항목 | 결정 | 상태 |
| --- | --- | --- |
| 완료 기준 | 관련 테스트 + `fvm flutter analyze` + `fvm flutter test` + 필요하면 실제 기기 확인 | 확정 |
| 테스트 | 단위 · Provider · 위젯 (현재 69개) | 확정 |
| 골든 테스트 | Sf 위젯 스크린샷 비교 | 제안 |
| 접근성 | Semantics 라벨, 글자 크기 1.3배, 터치 44pt (A11Y-001) | 예정 |

## 8. 협업

| 항목 | 결정 | 상태 |
| --- | --- | --- |
| 저장소 | `setterfit/mobile` (이 디자인시스템 저장소는 별도) | 확정 |
| 브랜치 | `main` · `develop` · `feature/#이슈번호-이름` | 확정 (레포 기준) |
| 작업 규칙 | `AGENTS.md` + 구현 현황의 고정 ID(DESIGN-001 등)로 추적 | 확정 |
| 화면 작업 | 화면 하나 = 고정 ID 하나 = PR 하나. 가짜 데이터로 먼저, API가 나오면 Repository 교체 | 제안 |
