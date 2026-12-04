# ClearButton

입력값을 한 번에 지우는 20px 원형 ⓧ 버튼이에요.

- Figma: `Button / Clear` (20×20) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.ClearButton`

## 언제 쓰나요

- 입력칸에 값이 있고 포커스일 때만 입력칸 오른쪽 끝에 보여요.

## 스펙

- 배경 `icon-disabled`, 아이콘 12px `icon-inverse`, `radius-full`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `onClick` | `() => void` |  |

## 예시

```jsx
<ClearButton />
```
