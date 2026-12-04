# SelectOption

시트 안에 바로 펼쳐 보이는 선택지예요(실적·한도 상태 입력).

- Figma: `List / Select option` (354×56) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.SelectOption`

## 언제 쓰나요

- 선택지가 3~5개로 짧아서 다 보여줄 수 있을 때 써요.

## 스펙

- 최소 높이 56, `radius-14`, `surface-secondary-subtle`, 라벨 `body-16-regular`
- 선택: `surface-primary-subtle` + 1.5px `border-focus` + 체크, 라벨 `text-brand-readable`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `label` | `string` |  |
| `selected` | `boolean` |  |

## 예시

```jsx
<SelectOption label="실적을 채웠어요" />
```
