# ListOption

바텀시트 선택 목록의 한 줄이에요(출생연도, 월, 금융사).

- Figma: `List / Option` (354×52) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.ListOption`

## 언제 쓰나요

- 누르면 바로 선택되고 시트가 닫혀요. 선택된 줄에는 체크가 붙어요.

## 스펙

- 높이 52, `radius-12`, 라벨 `body-l-17-regular` `text-input`
- 선택: `surface-primary-subtle` + `body-l-17-bold` `text-brand-readable` + 체크

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `label` | `string` |  |
| `selected` | `boolean` |  |

## 예시

```jsx
<ListOption label="1999년" />
```
