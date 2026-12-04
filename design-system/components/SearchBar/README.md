# SearchBar

검색 화면 상단의 뒤로가기 + 검색 입력 바예요.

- Figma: `Navigation / Search bar` (402×72) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.SearchBar`

## 언제 쓰나요

- 카드명 검색, 매장 검색 화면 최상단에 헤더 대신 써요.
- 입력 전에는 플레이스홀더, 입력 중에는 포커스 테두리와 커서가 보여요.

## 스펙

- 패딩 8 / 20 / 8 / 12, 간격 `spacing-8`
- 안쪽 입력은 SearchInput과 같아요.

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `value` | `string` | 입력값. 있으면 Filled 상태 |
| `placeholder` | `string` |  |

## 예시

```jsx
<SearchBar />
```
