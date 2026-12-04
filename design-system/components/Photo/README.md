# Photo

1:1 문의에 첨부한 사진 썸네일이에요(삭제 가능/불가).

- Figma: `Form / Photo` (72×72) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.Photo`

## 언제 쓰나요

- 작성 중에는 Removable, 보낸 문의 상세에서는 삭제 버튼 없이 보여줘요. 최대 3장.

## 스펙

- 72×72, `radius-12`, 빈 자리 `control-unchecked`, 삭제 버튼 20px `background-inverse`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `src` | `string?` | 이미지 URL |
| `removable` | `boolean = true` |  |

## 예시

```jsx
<Photo />
```
