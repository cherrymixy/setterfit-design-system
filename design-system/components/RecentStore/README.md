# RecentStore

홈 '최근 확인한 매장' 가로 목록의 카드예요.

- Figma: `Home / Recent store` (150×94) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.RecentStore`

## 언제 쓰나요

- 최근 확인한 매장은 최대 5개까지 보관하고, 넘으면 오래된 것부터 지워요.

## 스펙

- 150×94, 패딩 `spacing-16`, `radius-16`, `surface-base-white`
- 매장명 `body-l-17-bold` + BenefitBadge(withCard)

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `title` | `'chip' \| 'text'` |  |
| `store` | `string` |  |
| `benefit` | `string` |  |
| `card` | `CardName` |  |

## 예시

```jsx
<RecentStore store="스타벅스" />
```
