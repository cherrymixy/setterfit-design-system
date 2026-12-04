# InquiryStatusBadge

1:1 문의의 답변 대기/완료 상태 배지예요.

- Figma: `Badge / Inquiry status` (67×26) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.InquiryStatusBadge`

## 언제 쓰나요

- 문의 목록 각 행 제목 위에 둬요.

## 스펙

- 패딩 4 / 8, `radius-6`, `caption-13-bold`
- 대기 `control-unchecked` + `text-secondary`, 완료 `surface-primary-subtle` + `text-brand-readable`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `status` | `'waiting' \| 'done'` |  |

## 예시

```jsx
<InquiryStatusBadge status="waiting" />
```
