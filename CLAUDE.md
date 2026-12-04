# SetterFit 디자인시스템 저장소 — Claude 작업 안내

세터핏(카드 혜택 안내 앱) 디자인시스템의 원본 저장소예요. 사람과 Claude 모두 한국어(해요체)로 써요.

## 구조

| 경로 | 무엇 | 누가 고치나 |
| --- | --- | --- |
| `design-system/` | 디자인시스템 본체. Claude 디자인의 SetterFit 디자인시스템(`project/`)과 1:1 같아요 | Figma 동기화 · 사람 |
| `design-system/README.md` | 브랜드북 + 쓰는 법. **화면을 만들기 전에 항상 먼저 읽어요** | 사람 |
| `design-system/tokens.json` | 색·글자·간격·모서리·그림자 | Figma 동기화 |
| `design-system/components/<Comp>/README.md` | 컴포넌트 문서(언제 쓰나요, 스펙, props, 예시) | Figma 동기화 + 사람 |
| `design-system/components/bundle.js·bundle.css·index.d.ts` | 미리보기·초안용 React 구현 | Figma 동기화 |
| `design-system/assets/` | 로고·일러스트·카드사 로고·목업 | Figma 동기화 |
| `design-system/figma-manifest.json` | Figma 컴포넌트 ↔ 코드 이름 대응표 | Figma 동기화 |
| `generated/` | tokens.css · tokens.ts · tokens.md · components.md | **자동 생성. 직접 고치지 않아요** |
| `docs/policy/` | 기획이 확정한 정책 md | 기획 |
| `docs/screens/` | 화면별 디스크립션 md | 디자인 |

## 화면 초안·디스크립션을 만들 때

- `design-system/README.md` → 필요한 `components/<Comp>/README.md` → 관련 `docs/policy/*.md` 순서로 읽어요.
- 색은 시맨틱 토큰만, 글자는 타입 스타일 클래스만, 간격·모서리는 토큰 값만 써요.
- 디자인시스템에 없는 컴포넌트가 필요하면 기존 것을 조합하고 "신규"라고 표시해요. 새 컴포넌트를 `design-system/`에 직접 만들지 않아요(Figma가 먼저).
- 화면 디스크립션은 `docs/screens/_template.md` 형식을 따라요.

## Figma → 저장소 → Claude 디자인 동기화

"디자인시스템 동기화해줘" 요청이나 예약 작업에서 이 순서로 해요. 기준 파일은 Figma `Setterfit Design System`(file key `4hU3YmWKFZsqI8akLIyTVJ`).

1. **토큰.** Figma MCP `use_figma`로 `scripts/figma/export_tokens.js` 내용을 실행하고 결과를 `scripts/figma/snapshot.tokens.json`에 저장 → `python3 scripts/tokens_from_snapshot.py` (추가·변경·삭제가 출력돼요. 기존 usage 문구는 유지돼요).
2. **컴포넌트.** `scripts/figma/export_components.js`를 실행해 `design-system/figma-manifest.json`과 비교해요.
   - 새 컴포넌트: 그 노드의 구조(크기, 패딩, 반경, 바인딩된 변수, 텍스트 스타일, variant)를 읽고 `components/<Comp>/README.md`(기존 README와 같은 형식), `preview.html`, `bundle.js` 함수 + 헤더 목록, `bundle.css`, `index.d.ts`를 추가해요.
   - variant가 바뀐 컴포넌트: README의 Props·스펙과 bundle 구현을 맞춰요.
   - 사라진 컴포넌트: 지우지 말고 PR 본문에 적어 사람이 정하게 해요.
   - `figma-manifest.json`의 `components`와 `synced`(오늘 날짜)를 갱신해요.
3. **에셋.** `Illust / *`, `Setterfit / *`, `Logo / Card company`가 바뀌었으면 다시 내보내 `design-system/assets/`에 넣어요(벡터는 SVG, 글자 많은 건 PNG 2x).
4. `python3 scripts/build.py --check` 가 통과할 때까지 고쳐요(먼저 `python3 scripts/build.py`).
5. 브랜치 `sync/figma-YYYYMMDD`에 커밋하고 PR을 열어요. 본문에 1번 출력(토큰 변경)과 2번 결과(컴포넌트 변경)를 적어요. main에 직접 push하지 않아요.
6. **Claude 디자인 반영(main 기준).** SetterFit 디자인시스템 https://claude.ai/artifact/3CxMrRmxk9KyRRKcQ5DZGx 에 `design-system/<경로>`를 `project/<경로>`로 올려요.
   - 바뀐 텍스트 파일만 보내요. `assets/`의 이미지는 파일이 아니라 에셋 업로드로 올리고 인덱스(`project/design-system.json`)의 `assetGroups`에 기록해요.
   - 인덱스는 마지막에 한 번, 방금 읽은 것에서 `lastChange`(by, at, via "GitHub · setterfit-design-system@<sha>", note)와 바뀐 에셋 기록만 고쳐 보내요.
   - main에 머지되지 않은 PR 내용은 올리지 않아요.

## 커밋 규칙

- `feat(component): …`, `fix(tokens): …`, `docs: …`, `sync: figma YYYY-MM-DD`
- `generated/`는 GitHub Actions(`build.yml`)가 main에서 자동 커밋해요. PR에서는 `--check`만 돌아요.
