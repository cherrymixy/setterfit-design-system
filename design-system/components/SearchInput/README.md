# SearchInput

돋보기 아이콘이 있는 검색 입력칸이에요.

- Figma: `Form / Search input` (354×56) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.SearchInput`

## 언제 쓰나요

- 카드명·매장 검색에 써요. 플레이스홀더는 무엇을 검색하는지 구체적으로 써요('정확한 카드명을 검색해 주세요').

## 스펙

- TextInput과 같은 칸, 아이콘 20px `icon-disabled`, 값 `body-16-regular`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `state` | `'placeholder' \| 'typing'` |  |
| `value` | `string` |  |
| `placeholder` | `string` |  |

## 예시

```jsx
<SearchInput />
```
