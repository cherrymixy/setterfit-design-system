# 세터핏 프론트엔드 결정 (제안)

백엔드(서버·DB·호스팅)를 뺀 앱 쪽 결정 전부예요. **굵은 항목**은 개발팀 컨펌이 필요해요.

![세터핏 프론트엔드 스택](../architecture/setterfit-frontend-stack.png)

## 1. 기반

| 항목 | 결정 | 이유 |
| --- | --- | --- |
| 프레임워크 | Flutter 3 (stable) · Dart 3 | iOS·안드로이드 한 코드 |
| **최소 지원** | iOS 15+ · Android 8.0 (API 26)+ | 국내 사용자 대부분 포함, Firebase 최소 요구 충족 |
| 화면 | 세로 고정 · 라이트 모드만 · 기준 402×874 | 디자인 기준과 같게 |
| 문구 | 한국어만, `flutter gen_l10n`(.arb)에 모아 둠 | 문구 수정이 코드 수정이 안 되게 |

## 2. 구조

| 항목 | 결정 | 이유 |
| --- | --- | --- |
| 폴더 | 기능별(feature-first): `presentation / application / data` | 디자인·개발이 같은 폴더를 보고 일함 |
| **상태 관리** | Riverpod (+ riverpod_generator) | 가짜 데이터 → API 교체가 provider 한 줄 |
| **라우팅** | go_router | 푸시 딥링크(혜택 등록 → 05-1-1, 문의 답변 → 07-7-8, 카드 재확인 → 03-2-5) |
| 로딩·오류 | Riverpod `AsyncValue` → 공통 로딩·오류·빈 상태 위젯(EmptyState, Toast) | 화면마다 처리 방식이 달라지지 않게 |

## 3. 데이터·API

| 항목 | 결정 | 이유 |
| --- | --- | --- |
| **API 계약** | OpenAPI 3.1 명세 → [`docs/api/openapi.yaml`](../api/openapi.yaml) | 프론트·백엔드가 같은 문서로 작업 |
| 네트워크 | dio + 인터셉터(토큰 첨부, 401이면 refresh 후 1회 재시도, 로깅) | 인증·오류를 한곳에서 |
| 클라이언트·모델 | retrofit + freezed + json_serializable (build_runner) | 명세 그대로 타입 있는 코드 |
| 토큰 저장 | flutter_secure_storage | 키체인·키스토어 암호화 |
| 기기 저장 | shared_preferences: 최근 확인한 매장(최대 5), 최근 검색어(최대 15), 권한 안내 노출 여부 | 서버 없이 기기에만 |
| 문자 인증 | url_launcher로 문자 앱 열기(수신 1688-5135, 문구 자동 입력) + 3초 간격 폴링(최대 3분) | MO 인증 정책 그대로 |
| 사진 첨부 | image_picker (JPEG·PNG·HEIC, 최대 3장) | 1:1 문의 |

## 4. UI

| 항목 | 결정 |
| --- | --- |
| 디자인시스템 | `setterfit_design_system` 패키지(이 저장소 `flutter/`) — `sf_tokens.dart` 자동 생성 + Sf 위젯 59개 |
| 카탈로그 | Widgetbook (위젯을 상태별로 보고 리뷰) |
| 이미지 | flutter_svg(로고·일러스트), cached_network_image(카드 이미지·카드사 로고) |
| 폰트 | Pretendard(국문), Google Sans Flex(영문·숫자) |

## 5. 알림·측정

| 항목 | 결정 |
| --- | --- |
| **푸시** | Firebase Cloud Messaging (firebase_messaging) + flutter_local_notifications(앱 켜져 있을 때) · 발송 시간 제한(08–21시)은 서버 |
| **오류 수집** | Firebase Crashlytics |
| **사용자 분석** | Firebase Analytics · 이벤트 명세는 마케터와 따로 정리 |

## 6. 환경·배포

| 항목 | 결정 |
| --- | --- |
| **환경** | flavor `dev` / `prod` — `--dart-define-from-file`로 서버 주소·앱 이름·번들 ID 분리 |
| CI | GitHub Actions: PR마다 `dart format` · `flutter analyze` · 테스트 |
| **배포** | fastlane → TestFlight · Google Play 내부 테스트, 팀 QA는 Firebase App Distribution |
| 버전 | `1.0.0+빌드번호` (semver) |

## 7. 품질

| 항목 | 결정 |
| --- | --- |
| 테스트 | 단위(provider·repository) · 위젯 + 골든(디자인시스템 위젯) · 통합(가입 → 카드 등록) |
| 접근성 | 버튼·아이콘에 Semantics 라벨, 글자 크기 1.3배까지 레이아웃 유지, 터치 영역 44pt 이상 |
| 린트 | flutter_lints |

## 8. 협업

| 항목 | 결정 |
| --- | --- |
| **저장소** | `setterfit-app` 새로 만들기 (이 디자인시스템 저장소는 그대로) |
| 브랜치 | GitHub Flow: `main` + `feat/…` `fix/…`, PR 1명 승인 후 머지 |
| 커밋 | Conventional Commits (`feat:` `fix:` `docs:` …) |
| 화면 작업 | 화면 하나 = PR 하나, 가짜 데이터로 먼저 → 개발팀이 Repository를 API로 교체 |
