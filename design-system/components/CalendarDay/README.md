# CalendarDay

날짜 선택 그리드의 하루 칸이에요.

- Figma: `Calendar / Day` (45×46) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.CalendarDay`

## 언제 쓰나요

- 7열 그리드로 써요. 선택한 날만 파란 칸이에요.

## 스펙

- 45×46, `radius-12`, 선택 `action-primary-default` + `text-inverse`, 기본 `text-input`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `label` | `string` | 날짜 숫자 |
| `selected` | `boolean` |  |

## 예시

```jsx
<CalendarDay label="10" />
```
