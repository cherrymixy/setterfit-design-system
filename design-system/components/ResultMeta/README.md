# ResultMeta

검색 결과 수와 정렬 버튼 한 줄이에요.

- Figma: `Search / Result meta` (140×20) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.ResultMeta`

## 언제 쓰나요

- 정렬 버튼은 SortDropdown을 열어요.

## 스펙

- '검색 결과' `caption-14-medium` `text-secondary` + 숫자 `caption-14-bold`, 정렬 `caption-13-medium`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `count` | `number` |  |
| `sort` | `string` |  |

## 예시

```jsx
<ResultMeta count={3} />
```
