# CardBenefit

매장별로 내 카드가 주는 혜택 한 줄이에요(추천 · 기본).

- Figma: `Search / Card benefit` (318×70) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.CardBenefit`

## 언제 쓰나요

- 가장 큰 혜택 카드에만 '추천' 배지와 파란 혜택 문구. 나머지는 기본.

## 스펙

- 패딩 `spacing-12`, `radius-14`, `surface-base-white`
- 카드명 `en-body-15-bold`, 메타 `caption-13-regular`, 추천 배지 `micro-11-bold` `action-primary-default`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `recommended` | `boolean` |  |
| `name` | `string` |  |
| `meta` | `string` |  |
| `benefit` | `string` |  |
| `card` | `CardName` |  |

## 예시

```jsx
<CardBenefit recommended={true} />
```
