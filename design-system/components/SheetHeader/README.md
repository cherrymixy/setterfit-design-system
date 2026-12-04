# SheetHeader

바텀시트 맨 위의 제목, 보조 문구, 닫기 버튼이에요.

- Figma: `Sheet / Header` (402×28) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.SheetHeader`

## 언제 쓰나요

- 생년월일·금융사·카드 이름 선택 시트처럼 모든 바텀시트에 써요.
- 보조 문구는 선택 기준이 헷갈릴 때만 넣어요.

## 스펙

- 좌우 `spacing-24`, 제목 `heading-20-bold`, 보조 `caption-14-regular` · `text-tertiary`
- 시트 자체는 `surface-base-white`, 위 모서리 `radius-20`, 뒤 딤 `overlay-dim`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `title` | `string` |  |
| `sub` | `string?` | 보조 문구 |
| `close` | `boolean = true` |  |

## 예시

```jsx
<SheetHeader title="금융사 선택" />
```
