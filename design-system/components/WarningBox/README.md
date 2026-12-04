# WarningBox

탈퇴 유의사항처럼 행동 전에 읽어야 할 내용을 담는 회색 박스예요.

- Figma: `Feedback / Warning box` (383×92) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.WarningBox`

## 언제 쓰나요

- 줄바꿈(\n)으로 항목을 나눠요.

## 스펙

- 패딩 `spacing-16`, `radius-12`, `surface-secondary-subtle`, `caption-14-regular` `text-secondary`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `children` | `string` |  |

## 예시

```jsx
<WarningBox>탈퇴하면 카드 혜택 추천 서비스를 더 이상 이용할 수 없어요
등록한 카드와 문의 내역은 모두 삭제돼요</WarningBox>
```
