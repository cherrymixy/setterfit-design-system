# Suggestion

검색어 자동완성 한 줄이에요(카드명 · 직접 입력 · 매장).

- Figma: `Search / Suggestion` (352×48) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.Suggestion`

## 언제 쓰나요

- 카드명: 입력한 부분을 `text-brand-readable` 굵게. 결과가 없으면 맨 아래 '그대로 입력하기'(Direct input).
- 매장: 지도 핀 + 매장명 + 업종.

## 스펙

- 패딩 12 / 16, 간격 `spacing-10`, 라벨 `body-16-regular`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `type` | `'card' \| 'direct' \| 'store'` |  |
| `label` | `string` |  |
| `query` | `string` | 강조할 입력값 |
| `category` | `Category` | store |

## 예시

```jsx
<Suggestion label="삼성 Digital taptap" query="삼성 Dig" />
```
