# Toast

잠깐 떴다 사라지는 어두운 알약 토스트예요(성공·오류).

- Figma: `Feedback / Toast` (200×46) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.Toast`

## 언제 쓰나요

- 화면 하단 버튼 위 `spacing-16`에 떠서 2초 뒤 사라져요.
- 결과만 짧게: '문자 인증에 성공했어요', '카드를 삭제했어요'. 되돌리기가 필요한 작업에는 쓰지 않아요.

## 스펙

- 패딩 12 / 18 / 12 / 14, `radius-full`, `surface-inverse`, 문구 `body-15-medium` `text-inverse`
- 아이콘 22px 원: 성공 `action-primary-default`, 오류 `status-danger`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `type` | `'success' \| 'error'` |  |
| `message` | `string` |  |

## 예시

```jsx
<Toast type="success" message="문자 인증에 성공했어요" />
```
