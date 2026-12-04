# StatusToast

문자 인증 결과처럼 큰 결과를 알리는 흰 카드형 토스트예요.

- Figma: `Feedback / Status toast` (233×56) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.StatusToast`

## 언제 쓰나요

- 인증·등록처럼 흐름의 결과를 화면 가운데 위쪽에 보여줄 때 써요.

## 스펙

- 패딩 14 / 22 / 14 / 16, `radius-20`, `surface-base-white`, `shadow-s`
- 문구 `body-16-bold`, 아이콘 28px 원

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `type` | `'success' \| 'fail'` |  |
| `message` | `string?` |  |

## 예시

```jsx
<StatusToast type="success" />
```
