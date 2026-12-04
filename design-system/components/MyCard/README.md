# MyCard

홈 '내 카드' 목록의 카드 한 장(썸네일, 이름, 실적, 상태)이에요.

- Figma: `Home / My card` (352×142) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.MyCard`

## 언제 쓰나요

- 상태 배지는 CardStatusBadge를 그대로 써요.

## 스펙

- 패딩 `spacing-16`, `radius-24`, `surface-base-white`, 행 간격 `spacing-18`
- 카드명 `en-body-l-17-bold`, 메타 `caption-13-regular` `text-tertiary`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `name` | `string` |  |
| `meta` | `string` | 카드사 · 전월실적 |
| `card` | `CardName` |  |
| `status` | `CardStatus` |  |

## 예시

```jsx
<MyCard />
```
