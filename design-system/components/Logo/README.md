# Logo

세터핏 워드마크(블루·화이트)와 시그니처 마크예요.

- Figma: `Setterfit / Logo · Signature mark` (188×44 · 33×33) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.Logo`

## 언제 쓰나요

- 밝은 배경에는 blue, 브랜드 블루·어두운 배경에는 white, 앱 아이콘·작은 자리에는 mark.
- 로고 주변에 로고 높이의 1/2 이상 여백을 둬요. 늘리거나 색을 바꾸지 않아요.

## 스펙

- 워드마크 188×44, 마크 33×33 `radius-8` 상당
- 원본 SVG: `assets/Logos/`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `variant` | `'blue' \| 'white' \| 'mark'` |  |
| `height` | `number` |  |

## 예시

```jsx
<Logo variant="blue" />
```
