# CheckOption

여러 개를 고를 수 있는 체크 선택 항목이에요(탈퇴 이유 등).

- Figma: `List / Check option` (354×54) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.CheckOption`

## 언제 쓰나요

- 복수 선택에 써요. 하나만 고르는 선택은 ListOption/SelectOption.

## 스펙

- 패딩 14 / 14 / 14 / 16, `radius-12`, 1px `border-default`
- 선택: `surface-primary-subtle` + 1px `border-focus`, 라벨 `text-primary`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `label` | `string` |  |
| `checked` | `boolean` |  |

## 예시

```jsx
<CheckOption label="서비스를 자주 사용하지 않아요" />
```
