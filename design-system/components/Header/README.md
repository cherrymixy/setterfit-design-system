# Header

화면 맨 위에 뒤로가기, 제목, 닫기를 두는 56px 헤더예요.

- Figma: `Navigation / Header` (402×56) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.Header`

## 언제 쓰나요

- 회원가입·카드 등록처럼 단계가 있는 흐름의 모든 화면에 써요.
- 제목은 화면이 아니라 흐름의 이름이에요(예: 회원가입, 카드 등록). 같은 흐름 안에서는 바뀌지 않아요.
- 첫 화면이라 돌아갈 곳이 없으면 `back={false}`, 닫을 수 없는 단계면 `close={false}`.

## 스펙

- 높이 56, 패딩 좌 `spacing-16` 우 `spacing-20`, 간격 `spacing-8`
- 제목 `body-l-18-medium` · `text-primary`
- 뒤로 28px, 닫기 24px 아이콘 · `icon-strong`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `title` | `string` | 흐름 이름 |
| `back` | `boolean = true` | 뒤로가기 표시 |
| `close` | `boolean = true` | 닫기 표시 |
| `onBack / onClose` | `() => void` |  |

## 예시

```jsx
<Header title="회원가입" />
```
