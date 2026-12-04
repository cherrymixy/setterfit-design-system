# FilterChip

혜택 매장 업종 필터와 최근 검색어 칩이에요.

- Figma: `Chip / Filter` (60×38) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.FilterChip`

## 언제 쓰나요

- 가로 스크롤 한 줄로 써요. 업종 필터는 하나만 선택돼요(맨 앞 '전체').
- 업종 이름은 표준 11종(카페, 편의점, 마트, 외식, 배달, 베이커리, 주유, 쇼핑, 뷰티, 영화/문화, 교통).

## 스펙

- 높이 38, 패딩 8 / 16, `radius-full`, 라벨 `body-15-medium`
- 선택 `background-inverse` + `text-inverse`, 기본 `surface-base-white` + `text-secondary`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `label` | `string` |  |
| `selected` | `boolean` |  |
| `onClick` | `() => void` |  |

## 예시

```jsx
<FilterChip label="전체" selected={true} />
```
