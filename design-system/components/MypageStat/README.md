# MypageStat

마이페이지 상단의 요약 수치 카드예요(보유한 카드 4장 등).

- Figma: `Mypage / Stat` (176×90) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.MypageStat`

## 언제 쓰나요

- 두 개를 나란히 `spacing-12` 간격으로 둬요.

## 스펙

- 패딩 18 / 16 / 16, `radius-20`, 라벨 `caption-13-medium` `text-tertiary`, 값 `title-26-bold`, 단위 `body-15-medium`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `label` | `string` |  |
| `value` | `number \| string` |  |
| `unit` | `string` |  |

## 예시

```jsx
<MypageStat label="보유한 카드" value={4} unit="장" />
```
