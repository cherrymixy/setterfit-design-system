# CategoryIcon

업종 11종을 나타내는 원형 업종 아이콘이에요.

- Figma: `Icon / Category` (44×44) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.CategoryIcon`

## 언제 쓰나요

- 표준 업종: 카페, 편의점, 마트, 외식, 배달, 베이커리, 주유, 쇼핑, 뷰티, 영화/문화, 교통.
- 혜택이 없거나 비활성인 매장은 disabled(회색).

## 스펙

- 원 `surface-primary-subtle` + 글리프 `brand-primary` 1.8px 선; disabled는 `surface-secondary-subtle` + `icon-disabled`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `category` | `Category` |  |
| `disabled` | `boolean` |  |
| `size` | `number = 44` |  |

## 예시

```jsx
<CategoryIcon category="카페" />
```
