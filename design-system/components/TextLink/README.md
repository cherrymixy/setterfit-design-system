# TextLink

오른쪽 화살표가 붙은 작은 텍스트 링크 버튼이에요.

- Figma: `Button / Text link` (85×20) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.TextLink`

## 언제 쓰나요

- 섹션 제목 옆 '카드 관리', '전체 보기'처럼 다른 화면으로 넘어갈 때 써요.
- 본문 안의 링크에는 쓰지 않아요.

## 스펙

- 라벨 `caption-14-medium` · `text-secondary`, 화살표 16px, 간격 `spacing-2`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `children` | `string` |  |
| `onClick` | `() => void` |  |

## 예시

```jsx
<TextLink>닉네임 변경</TextLink>
```
