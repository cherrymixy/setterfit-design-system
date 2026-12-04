# SwipeDelete

카드를 왼쪽으로 밀었을 때 드러나는 빨간 삭제 영역이에요.

- Figma: `Card / Swipe delete` (362×128) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.SwipeDelete`

## 언제 쓰나요

- 누르면 확인 없이 지우지 말고 바텀시트로 한 번 물어봐요.

## 스펙

- `radius-20`, `status-danger`, 삭제 액션 96px 폭, 아이콘 + `caption-14-bold` `text-inverse`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `onDelete` | `() => void` |  |

## 예시

```jsx
<SwipeDelete />
```
