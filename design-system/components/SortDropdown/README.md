# SortDropdown

검색 결과 정렬 기준을 고르는 드롭다운이에요.

- Figma: `Dropdown / Sort` (216×148) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.SortDropdown`

## 언제 쓰나요

- ResultMeta의 정렬 버튼을 누르면 그 아래에 떠요. 고르면 바로 닫혀요.

## 스펙

- 너비 216, 패딩 `spacing-6`, `radius-16`, `surface-base-white`, `shadow-s`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `options` | `string[]` |  |
| `selected` | `number` |  |

## 예시

```jsx
<SortDropdown />
```
