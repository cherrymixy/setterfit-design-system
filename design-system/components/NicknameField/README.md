# NicknameField

랜덤 닉네임, 주사위(다시 뽑기), 중복확인 버튼이 한 줄에 있는 닉네임 입력칸이에요.

- Figma: `Form / Nickname field` (354×60) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.NicknameField`

## 언제 쓰나요

- 회원가입 정보 입력에서만 써요. 처음엔 랜덤 닉네임이 채워져 있어요(Random).
- 직접 입력하면 Typing, 규칙 위반·중복이면 Error + HelperText(Error), 확인되면 Success(중복확인 버튼 비활성).
- 닉네임은 2~8자, 한글/영문/숫자만.

## 스펙

- 높이 60, `radius-16`, 패딩 좌 `spacing-18` 우 `spacing-10`
- 값 `body-l-17-bold`
- 중복확인 버튼 36px `radius-10`, `surface-primary-subtle` + `text-brand-readable`; 완료 후 `border-subtle` + `text-disabled`
- Error 테두리 `border-danger`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `state` | `'random' \| 'typing' \| 'error' \| 'success'` |  |
| `value` | `string` |  |

## 예시

```jsx
<NicknameField state="random" />
```
