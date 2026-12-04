# StoreRecentItem

'최근 확인한 매장 전체 보기' 화면의 매장 한 줄이에요.

- Figma: `Store / Recent item` (330×75) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.StoreRecentItem`

## 언제 쓰나요

- 오른쪽에 최대 혜택과 그 카드를 보여줘요.

## 스펙

- 패딩 14 / 0, 아래 1px `border-subtle`
- 매장명 `body-16-bold`, 혜택 `body-15-bold` `text-brand-readable`, 카드명 `en-micro-12-medium`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `name` | `string` |  |
| `category` | `Category` |  |
| `benefit` | `string` |  |
| `card` | `CardName` |  |

## 예시

```jsx
<StoreRecentItem />
```
