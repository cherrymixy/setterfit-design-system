# SelectBox

누르면 바텀시트가 열리는 셀렉트 박스예요(생년월일, 금융사, 카드 이름).

- Figma: `Form / Select box` (112×56) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.SelectBox`

## 언제 쓰나요

- 선택지가 5개 이상이거나 길면 셀렉트 + 바텀시트(ListOption)로, 2~3개면 Segmented로 해요.
- 시트가 열려 있는 동안 Focus, 고른 뒤 Selected. 시트는 하나 고르면 바로 닫혀요(확인 버튼 없음).

## 스펙

- 높이 56, `radius-14`, 패딩 좌 `spacing-16` 우 `spacing-12`
- 값 `body-16-regular`, 화살표 20px
- Focus 2px `border-focus`, Error 1.5px `border-danger`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `state` | `'placeholder' \| 'focus' \| 'selected' \| 'error' \| 'disabled'` |  |
| `value` | `string` | 선택값 |
| `placeholder` | `string` |  |

## 예시

```jsx
<SelectBox placeholder="출생연도" />
```
