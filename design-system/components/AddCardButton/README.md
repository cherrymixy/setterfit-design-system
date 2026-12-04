# AddCardButton

홈 카드 목록 아래에 두는 '카드 추가하기' 버튼이에요.

- Figma: `Button / Add card` (149×56) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.AddCardButton`

## 언제 쓰나요

- 회색 배경(`background-subtle`) 위 흰 버튼이라 카드 목록과 같은 층으로 보여요.
- 카드가 한 장도 없을 때는 이 버튼 대신 Home Banner(Register)를 써요.

## 스펙

- 높이 56, `radius-22`, 배경 `surface-base-white`
- 원형 아이콘 24px `surface-secondary-subtle`, 라벨 `body-15-bold` · `text-secondary`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `label` | `string = '카드 추가하기'` |  |
| `onClick` | `() => void` |  |

## 예시

```jsx
<AddCardButton />
```
