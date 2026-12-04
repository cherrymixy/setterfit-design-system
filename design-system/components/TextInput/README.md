# TextInput

카드 번호, 휴대폰 번호 같은 한 줄 입력칸이에요(플레이스홀더·포커스·입력됨·비활성).

- Figma: `Form / Text input` (354×56) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.TextInput`

## 언제 쓰나요

- 고정 길이 입력은 오른쪽 카운터(`0/8`)를 보여줘요. 카드 번호 앞 8자리는 4자리마다 공백이 자동으로 들어가요.
- 포커스면 배경이 흰색으로 바뀌고 2px `border-focus` 테두리와 커서가 보여요.
- 오류 문구는 아래에 HelperText(Error)로 붙여요.

## 스펙

- 높이 56, 패딩 좌 `spacing-18` 우 `spacing-16`, `radius-14`, 배경 `surface-secondary-subtle`
- 값 `body-l-17-regular` · 입력됨 `text-primary` / 플레이스홀더 `text-disabled`
- 카운터 `caption-14-medium` · `text-disabled`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `state` | `'placeholder' \| 'focus' \| 'filled' \| 'disabled'` |  |
| `value` | `string` |  |
| `placeholder` | `string` |  |
| `trailing` | `string?` | 카운터 등 |

## 예시

```jsx
<TextInput state="placeholder" placeholder="0000 0000" trailing="0/8" />
```
