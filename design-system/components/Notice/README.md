# Notice

화면 하단에 두는 작은 회색 안내 문구예요.

- Figma: `Feedback / Notice` (231×40) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.Notice`

## 언제 쓰나요

- 혜택 정보의 한계처럼 꼭 알려야 하지만 행동은 필요 없는 문구에 써요: '실제 혜택은 카드사 정책과 가맹점 정보에 따라 달라질 수 있어요'.

## 스펙

- 아이콘 16px `icon-disabled`, 문구 `caption-13-regular` `text-tertiary`, 간격 `spacing-6`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `children` | `string` |  |

## 예시

```jsx
<Notice>실제 혜택은 카드사 정책과 가맹점 정보에 따라 달라질 수 있어요</Notice>
```
