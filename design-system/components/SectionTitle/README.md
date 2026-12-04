# SectionTitle

섹션 제목 + 개수 + 오른쪽 텍스트 링크예요(내 카드 4 · 카드 관리).

- Figma: `Section / Title` (362×52) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.SectionTitle`

## 언제 쓰나요

- 개수가 의미 없으면 Count hidden(count 생략).

## 스펙

- 패딩 20 / 4 / 4 / 4, 제목·개수 `heading-20-bold`, 개수 `text-brand-readable`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `title` | `string` |  |
| `count` | `number?` |  |
| `link` | `string \| false` |  |

## 예시

```jsx
<SectionTitle title="내 카드" count={4} link="카드 관리" />
```
