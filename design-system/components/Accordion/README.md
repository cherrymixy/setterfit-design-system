# Accordion

자주 묻는 질문의 질문/답변 아코디언이에요.

- Figma: `List / Accordion` (354×65) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.Accordion`

## 언제 쓰나요

- 질문은 'Q1.' 번호로 시작해요. 한 번에 하나만 열어도 되고 여러 개 열어도 돼요.

## 스펙

- 질문 행 패딩 20 / 0, `body-16-bold`, 아래 1px `border-subtle`
- 답변 `surface-secondary-subtle` `radius-12`, `caption-14-regular` `text-secondary`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `question` | `string` |  |
| `answer` | `string` |  |
| `open` | `boolean` |  |
| `onToggle` | `() => void` |  |

## 예시

```jsx
<Accordion question="Q1. 세터핏은 어떤 서비스인가요?" />
```
