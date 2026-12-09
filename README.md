# SetterFit Design System

> **이 저장소는 [setterfit/design-system](https://github.com/setterfit/design-system)으로 옮겼어요 (2026-12-09).** 여기는 더 이상 갱신하지 않아요.

세터핏(카드 혜택 안내 앱)의 디자인시스템 저장소예요. **Figma가 원본**, 이 저장소가 **md·토큰의 기준**, Claude 디자인이 **초안 작업대**예요.

```text
Figma (Setterfit Design System)
   │  ① 매주 월 09:00  Figma 변경 확인 (GitHub Actions → 'figma-sync' 이슈)
   │  ② 동기화        Claude가 토큰·컴포넌트 md·에셋을 갱신해 PR
   ▼
GitHub: design-system/  ──③ main 머지 시 자동──▶  generated/ (tokens.css · tokens.ts · tokens.md · components.md)
   │
   │  ④ main 기준으로 Claude가 반영
   ▼
Claude 디자인: SetterFit 디자인시스템  →  "SetterFit 디자인시스템으로 ○○ 화면 초안 만들어줘"
```

## 폴더

- [`design-system/`](design-system/) — 브랜드북([README](design-system/README.md)), [워크플로우](design-system/workflow.md), `tokens.json`, 컴포넌트 59개의 문서(`components/<이름>/README.md`), 에셋, 폰트
- [`generated/`](generated/) — 자동 생성: [토큰 표](generated/tokens.md), [컴포넌트 목록](generated/components.md), `tokens.css`, `tokens.ts`, `flutter/sf_tokens.dart`
- [`docs/frontend/`](docs/frontend/) — 프론트엔드 결정(스택·구조·배포·협업) · [그림](docs/architecture/)
- [`docs/api/`](docs/api/) — API 명세 초안(OpenAPI 3.1)
- [`docs/policy/`](docs/policy/) — 기획이 확정한 정책 md
- [`docs/screens/`](docs/screens/) — 화면 디스크립션 md ([템플릿](docs/screens/_template.md))
- [`scripts/`](scripts/) — 빌드·검사·Figma 동기화 스크립트
- [`CLAUDE.md`](CLAUDE.md) — Claude가 이 저장소에서 일하는 방법(동기화 절차 포함)

## 프론트엔드에서 쓰기

```css
@import "generated/tokens.css";
.button { background: var(--action-primary-default); border-radius: var(--radius-12); }
```

```ts
import { color, spacing, typography } from "./generated/tokens";
color.textPrimary; // '#131313'
```

```dart
import 'sf_tokens.dart'; // generated/flutter/sf_tokens.dart
Container(color: SfColor.surfaceSecondarySubtle, padding: EdgeInsets.all(SfSpacing.s16),
  child: Text('혜택 확인하기', style: SfText.body16Medium.copyWith(color: SfColor.textPrimary)));
```

## 자동 반영

| 무엇이 | 언제 | 어떻게 |
| --- | --- | --- |
| `generated/` 재생성 | `design-system/`이 main에 들어올 때 | `build.yml` (PR에서는 검사만) |
| Figma 변경 감지 | 매주 월 09:00 KST · 수동 실행 | `figma-check.yml` → `figma-sync` 이슈. **`FIGMA_TOKEN` 시크릿 필요** |
| Figma → 저장소 동기화 | 매주 월 예약 작업 · "디자인시스템 동기화해줘" | Claude가 `CLAUDE.md` 절차대로 PR |
| 저장소 → Claude 디자인 | 동기화 때 main 기준 | Claude가 SetterFit 디자인시스템에 반영 |

### FIGMA_TOKEN 넣기

1. Figma → Settings → Security → Personal access tokens → 새 토큰(File content: Read-only).
2. 이 저장소 → Settings → Secrets and variables → Actions → New repository secret → 이름 `FIGMA_TOKEN`.
3. Actions 탭 → "Figma change check" → Run workflow로 한 번 돌려 확인해요.
