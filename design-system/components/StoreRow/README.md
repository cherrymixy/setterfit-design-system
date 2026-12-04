# StoreRow

검색 결과의 매장 행이에요(펼침 · 접힘 · 혜택 없음).

- Figma: `Search / Store row` (362×94) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.StoreRow`

## 언제 쓰나요

- 접힘: 최대 혜택 카드 한 줄 미리보기. 펼치면 아래에 CardBenefit 목록이 붙어요.
- 혜택 받는 카드가 없으면 No benefit(업종 아이콘 회색, '혜택 받는 카드가 없어요').

## 스펙

- 카드형 패딩 `spacing-16` `radius-16`
- 매장명 `body-16-bold`, 업종 `caption-13-regular` `text-secondary`
- 혜택 `body-15-bold` `text-brand-readable`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `state` | `'expanded' \| 'collapsed' \| 'noBenefit'` |  |
| `category` | `Category` |  |
| `name` | `string` |  |
| `meta` | `string` |  |
| `card` | `CardName` |  |
| `benefit` | `string` |  |

## 예시

```jsx
<StoreRow state="collapsed" name="스타벅스 리저브" />
```
