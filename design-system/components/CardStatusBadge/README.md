# CardStatusBadge

홈 내 카드 아래에 붙는 카드 상태 알약이에요(6가지).

- Figma: `Badge / Card status` (330×34) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.CardStatusBadge`

## 언제 쓰나요

- 상태별 문구는 고정이에요: 실적 미입력 '실적 달성 여부를 알려주세요', 한도 소진 '이번 달 할인 한도를 다 썼어요', 조건 없음 '조건 없이 혜택 받는 중', 실적 달성 '실적 달성! 혜택 받는 중', 실적 미달성 '이번 달 실적을 채우지 못했어요', 혜택 찾는 중 '혜택 정보를 찾고 있어요'.
- 확인되지 않은 혜택은 절대 '받는 중'으로 표시하지 않아요.

## 스펙

- 패딩 8 / 12 / 8 / 10, `radius-full`, `surface-secondary-subtle`
- 문구 `caption-13-medium` `text-secondary`, 아이콘 14px(확인 = `icon-selected` 체크, 그 외 = 느낌표)

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `status` | `'실적 미입력' \| '한도 소진' \| '조건 없음' \| '실적 달성' \| '실적 미달성' \| '혜택 찾는 중'` |  |
| `message` | `string?` | 문구 덮어쓰기(지양) |

## 예시

```jsx
<CardStatusBadge status="실적 달성" />
```
