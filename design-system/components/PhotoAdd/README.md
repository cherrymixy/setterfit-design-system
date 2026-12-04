# PhotoAdd

사진을 추가하는 72px 버튼과 첨부 개수 카운터예요.

- Figma: `Form / Photo add` (72×72) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.PhotoAdd`

## 언제 쓰나요

- Photo 목록 맨 앞에 둬요. 3장이 차면 숨겨요.

## 스펙

- 72×72, `radius-12`, 1px `border-default`, 카운터 `caption-13-regular` `text-tertiary`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `count` | `number` |  |
| `max` | `number = 3` |  |

## 예시

```jsx
<PhotoAdd count={1} />
```
