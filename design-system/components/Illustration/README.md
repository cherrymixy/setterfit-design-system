# Illustration

업종 라인 일러스트(11종)와 빈 화면 일러스트(3종)예요.

- Figma: `Illust / Category · Illust / Empty` (101×101 · 72–80) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.Illustration`

## 언제 쓰나요

- 업종 일러스트는 홈 배너(HomeBanner) 오른쪽에, 빈 화면 일러스트는 EmptyState에 써요.
- 선 색은 `graphic-illust-line`, 원 배경은 `surface-primary-subtle`로 그려져 있어요. 색을 바꾸지 않아요.

## 스펙

- 업종 101×101(흰 테두리 원 + 옅은 블루 원 + 4.8px 라인), 빈 화면 80×80
- 원본 SVG: `assets/Illustrations/`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `type` | `'category' \| 'empty'` |  |
| `name` | `Category \| 'Card' \| 'Search' \| 'Store'` |  |
| `size` | `number` |  |

## 예시

```jsx
<Illustration name="카페" />
```
