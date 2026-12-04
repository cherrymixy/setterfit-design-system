# 워크플로우

세터핏 팀이 이 디자인시스템으로 기획 → 디자인 → 개발을 주고받는 방법이에요. 기준은 하나예요: **확정된 것은 md로 git에, 디자인 원본은 Figma에.**

## 한눈에 보기

| 단계 | 누가 | 어디서 | 결과물 |
| --- | --- | --- | --- |
| 1. 정책 확정 | 기획 | Confluence → Claude | 정책·플로우 md (`docs/policy/*.md`) |
| 2. 초안 | 디자인 | Claude 디자인 + 이 디자인시스템 | 화면 초안(디자인시스템 컴포넌트만 사용) |
| 3. 리뷰 | 기획·디자인·개발 | 초안 코멘트 | 정책·UX 수정 반영 |
| 4. 확정 | 디자인 | Figma | 최종 화면 + 화면별 디스크립션 |
| 5. 개발 | 프론트 | Figma 링크 + git의 md | 코드 컴포넌트·화면 |
| 6. 반영 | 디자인 | Figma → 이 디자인시스템 | 새·바뀐 컴포넌트 재동기화, md 갱신 |

## git 저장소

저장소: [cherrymixy/setterfit-design-system](https://github.com/cherrymixy/setterfit-design-system)

```text
design-system/           ← 이 디자인시스템 본체(브랜드북, workflow, tokens.json, components/, assets/, fonts/)
  components/Button/README.md  ← 컴포넌트마다 하나: 언제 쓰나요, 스펙(토큰), props, 예시
generated/               ← 자동 생성: tokens.css, tokens.ts, tokens.md, components.md
docs/policy/             ← 기획이 확정한 정책 md
docs/screens/            ← 화면별 디스크립션 md (_template.md)
CLAUDE.md                ← Claude가 이 저장소에서 일하는 방법
```

Claude에게는 저장소를 연결하거나 `design-system/README.md`와 필요한 컴포넌트 md를 같이 주면 돼요.

## 자동 반영

- **Figma → 저장소.** 매주 월요일 GitHub Actions가 Figma 라이브러리와 저장소를 비교해 다르면 `figma-sync` 이슈를 열어요. 같은 날 Claude 예약 작업이 토큰·컴포넌트 md·에셋을 갱신해 PR을 올려요. 급하면 Claude에게 "세터핏 디자인시스템 동기화해줘".
- **저장소 안.** `design-system/`이 main에 들어오면 `generated/`(CSS 변수, TS 토큰, 토큰 표, 컴포넌트 목록)가 자동으로 다시 만들어져요.
- **저장소 → Claude 디자인.** 동기화 때 main 기준으로 Claude 디자인의 SetterFit 디자인시스템을 갱신해요.

## Claude에게 요청할 때

**화면 초안**

> SetterFit 디자인시스템으로 '카드 등록 – 카드 이름 선택' 화면 초안 만들어줘. 정책은 docs/policy/card-register.md 기준. 디자인시스템에 없는 컴포넌트가 필요하면 '신규'로 표시해줘.

**디스크립션**

> 이 Figma 프레임의 화면 디스크립션을 docs/screens 형식으로 써줘. 쓰인 컴포넌트, 상태 변화, 예외 케이스, 문구를 포함해줘.

## 화면 디스크립션 md 형식

```md
# [02-1-4] 카드 등록 – 입력 완료
- Figma: <프레임 링크>
- 정책: docs/policy/card-register.md

## 컴포넌트
- Header(title="카드 등록"), OnboardingProgress(step=4)
- TextInput(state=filled, trailing="8/8"), SelectBox(selected), Segmented(selected=0), SelectBox(selected)
- Button(primary) "완료"

## 동작
- 카드 번호·금융사·신용/체크·카드 이름이 다 있으면 '완료' 활성
- 완료 → 홈, Toast(success) "카드를 등록했어요"

## 예외
- 카드 번호로 카드를 못 찾으면 → [02-1-5] 직접 입력
```

## 규칙

- 디자인시스템 변경은 Figma가 먼저예요. Figma에서 고치고 **라이브러리 게시(Publish)** 한 다음 동기화해요. 토큰·컴포넌트 값을 md에서만 고치지 않아요(사용 규칙 문장은 md에서 고쳐도 돼요).
- 시안에 "신규"로 표시된 컴포넌트는 디자이너가 Figma 디자인시스템에 넣을지 정해요. 넣으면 다음 동기화 때 md가 생겨요.
- 컴포넌트 이름은 Figma(`Button / Fill`)와 코드(`Button`)를 각 README 맨 위에 함께 적어 둬요. 프론트 컴포넌트 이름도 이걸 따라요.
