# Icon

Solar 아이콘 세트에서 쓰는 UI 아이콘이에요(선 1.5px, currentColor).

- Figma: `Linear / Bold icons` (24×24) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.Icon`

## 언제 쓰나요

- 기본 Linear, 탭 바와 강조에는 Bold(-bold).
- 색은 부모 글자색을 따라가요. 기본 `icon-primary`, 비활성 `icon-disabled`, 선택 `icon-selected`.

## 스펙

- 24px 그리드, 선 1.5px round

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `name` | `IconName` | arrow-left, arrow-right, arrow-up, arrow-down, check, close, add, add-square, bell, bell-bold, user, user-bold, user-cross, headphones, danger-circle, card, clipboard-bold, sort, trash, logout, dice, home-bold, map-point-bold, search |
| `size` | `number = 24` |  |
| `color` | `token name?` | 예: 'icon-secondary' |

## 예시

```jsx
<Icon name="arrow-left" />
```
