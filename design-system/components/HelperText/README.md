# HelperText

입력칸 아래에 붙는 안내·성공·오류·정보 문구예요.

- Figma: `Form / Helper text` (354×20) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.HelperText`

## 언제 쓰나요

- 입력칸 바로 아래 `spacing-8` 간격으로 둬요.
- 오류 문구는 무엇이 틀렸고 어떻게 고치는지 한 문장으로: '닉네임은 2~8자로 입력해 주세요'.
- 성공 문구는 다음에 할 일이 없을 때만: '사용할 수 있는 닉네임이에요'.

## 스펙

- `caption-13-regular`, 아이콘 14px 원
- Default/Info `text-tertiary`, Success `text-brand-readable`, Error `text-danger`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `type` | `'default' \| 'success' \| 'error' \| 'info'` |  |
| `children` | `string` |  |

## 예시

```jsx
<HelperText type="info">닉네임은 2~8자, 한글/영문/숫자만 쓸 수 있어요</HelperText>
```
