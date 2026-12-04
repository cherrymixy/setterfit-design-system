# AmountSegmented

결제액 기준(3만원 이상/미만)처럼 혜택 조건을 전환하는 탭형 세그먼트예요.

- Figma: `Form / Segmented (금액)` (330×44) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.AmountSegmented`

## 언제 쓰나요

- 카드 상세의 혜택 조건이 결제 금액으로 갈릴 때만 써요.

## 스펙

- 높이 44, 옵션 36px, 라벨 `caption-14-bold`, 선택 `surface-base-white`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `options` | `string[]` |  |
| `selected` | `0 \| 1` |  |
| `onChange` | `(i) => void` |  |

## 예시

```jsx
<AmountSegmented selected={0} />
```
