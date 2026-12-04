# ManageCardItem

카드 관리 목록의 카드 한 장(헤드라인 혜택, 실적, 실적 기준일 변경)이에요.

- Figma: `Card / Manage item` (362×176) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.ManageCardItem`

## 언제 쓰나요

- 실적 기준일이 있는 카드는 With date(아래 변경 버튼), 없으면 Default.
- 왼쪽으로 밀면 SwipeDelete가 드러나요. 길게 눌러 순서를 바꿔요.

## 스펙

- `radius-20`, 배경 `art-e9edf3`, 1px `border-subtle`
- 카드사·카드명 `caption-14-medium`, 헤드라인 `heading-21-bold`, 실적 `caption-13-regular` `text-tertiary`
- 기준일 버튼 48px `surface-base-white`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `issuer` | `string` | 카드사 + 카드명 |
| `headline` | `string` | 대표 혜택 |
| `meta` | `string` | 전월실적 |
| `card` | `CardName` |  |
| `baseDate` | `string?` | 예: '매월 1일' |

## 예시

```jsx
<ManageCardItem baseDate="매월 1일" />
```
