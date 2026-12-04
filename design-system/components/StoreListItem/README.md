# StoreListItem

혜택 매장 탭 목록의 매장 한 줄(업종 아이콘, 매장명, 최대 혜택)이에요.

- Figma: `Store / List item` (362×112) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.StoreListItem`

## 언제 쓰나요

- 업종은 표준 11종 중 하나예요. 혜택 배지는 내 카드 중 최대 혜택과 같은 혜택을 주는 다른 카드 수.

## 스펙

- 패딩 `spacing-16`, `radius-16`, `surface-base-white`, 간격 `spacing-16`
- 업종 아이콘 44px 원 `surface-primary-subtle`
- 업종 `caption-13-regular` `text-tertiary`, 매장명 `body-l-17-bold`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `category` | `Category` |  |
| `name` | `string` |  |
| `benefit` | `string` |  |
| `more` | `number` | 외 N장 |

## 예시

```jsx
<StoreListItem />
```
