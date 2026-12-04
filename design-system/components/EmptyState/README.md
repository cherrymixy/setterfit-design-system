# EmptyState

목록이 비었을 때 보여주는 일러스트 + 제목 + 설명이에요.

- Figma: `Illust / Empty + 문구` (—) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.EmptyState`

## 언제 쓰나요

- 카드 없음(Card), 검색 결과 없음(Search), 혜택 매장 없음(Store) 세 가지예요.
- 제목은 상황, 설명은 다음 행동: '등록한 카드가 없어요' / '카드를 등록하면 혜택을 정리해 드려요'.

## 스펙

- 일러스트 80px, 제목 `body-16-bold`, 설명 `caption-14-regular` `text-tertiary`, 세로 패딩 `spacing-40`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `illust` | `'Card' \| 'Search' \| 'Store'` |  |
| `title` | `string` |  |
| `description` | `string?` |  |

## 예시

```jsx
<EmptyState illust="Search" title="검색 결과가 없어요" description="카드 이름을 다시 확인해 주세요" />
```
