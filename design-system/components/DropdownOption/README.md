# DropdownOption

SortDropdown 안의 정렬 항목 한 줄이에요.

- Figma: `Dropdown / Option` (204×44) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.DropdownOption`

## 언제 쓰나요

- SortDropdown 안에서만 써요.

## 스펙

- 높이 44, `radius-10`, 라벨 `caption-14-medium` `text-secondary`; 선택 `caption-14-bold` `text-brand-readable` + 16px 체크

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `label` | `string` |  |
| `selected` | `boolean` |  |

## 예시

```jsx
<DropdownOption label="혜택 큰 순" selected={true} />
```
