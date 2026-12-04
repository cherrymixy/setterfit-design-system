# WheelPicker

실적 기준일처럼 순서 있는 값을 고르는 휠 피커예요.

- Figma: `Form / Wheel picker` (137×220) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.WheelPicker`

## 언제 쓰나요

- 바텀시트 안에서 써요. 가운데 줄이 선택값이에요.

## 스펙

- 행 44px, 선택 띠 `surface-primary-subtle` `radius-12`
- 선택값 `body-l-18-bold` `text-brand-readable`, 나머지 `body-16-regular`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `items` | `string[]` |  |
| `selected` | `number` |  |

## 예시

```jsx
<WheelPicker />
```
