# Segmented

신용/체크처럼 둘 중 하나를 고르는 세그먼트 컨트롤이에요.

- Figma: `Form / Segmented (신용/체크)` (150×56) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.Segmented`

## 언제 쓰나요

- 카드 등록에서 금융사 옆에 둬요. 처음엔 아무것도 선택되지 않은 상태(None)예요.
- 금융사를 고르기 전에는 Disabled.

## 스펙

- 트랙 `surface-secondary-subtle` · `radius-14` · 패딩 `spacing-4`
- 옵션 48px `radius-10`, 선택 `surface-base-white` + `body-15-bold` `text-primary`, 미선택 `text-tertiary`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `options` | `string[] = ['신용','체크']` |  |
| `selected` | `number \| null` | 선택 인덱스 |
| `disabled` | `boolean` |  |
| `onChange` | `(i) => void` |  |

## 예시

```jsx
<Segmented />
```
