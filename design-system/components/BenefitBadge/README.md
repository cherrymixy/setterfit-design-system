# BenefitBadge

매장의 최대 혜택(10% 할인 등)을 보여주는 배지예요.

- Figma: `Badge / Benefit` (75×28) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.BenefitBadge`

## 언제 쓰나요

- Default는 혜택만, WithCount는 같은 혜택을 주는 다른 카드 수('외 1장'), WithCard는 혜택 카드 썸네일과 함께.
- Small은 배경 없이 매장 이름만 굵게 보여주는 제목형이에요(Recent store).

## 스펙

- 높이 28, 패딩 4 / 8, `radius-8`, `surface-primary-subtle`
- 혜택 `caption-14-bold` `text-brand-readable`, 개수 `caption-13-medium` `text-secondary`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `type` | `'small' \| 'default' \| 'withCount' \| 'withCard'` |  |
| `label` | `string` | 혜택 문구 |
| `count` | `number` | withCount |
| `card` | `CardName` | withCard |

## 예시

```jsx
<BenefitBadge type="default" />
```
