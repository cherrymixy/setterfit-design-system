# CardCompanyLogo

카드사·은행 13곳의 정사각 로고예요(금융사 선택, 카드 상세).

- Figma: `Logo / Card company` (36×36) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.CardCompanyLogo`

## 언제 쓰나요

- 금융사 선택 시트의 ListOption 왼쪽, 카드 상세 상단에 써요.
- 13곳: 현대카드, 신한카드, 삼성카드, KB국민카드, 롯데카드, 우리카드, 하나카드, 카카오뱅크, BC카드, NH농협카드, IBK기업은행, 케이뱅크, 토스뱅크.

## 스펙

- 36×36 기본, 모서리는 크기의 약 22%
- 원본: `assets/Card company logos/` (144px PNG)

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `company` | `string` | 카드사 이름 |
| `size` | `number = 36` |  |
| `round` | `boolean = true` |  |

## 예시

```jsx
<CardCompanyLogo company="현대카드" />
```
